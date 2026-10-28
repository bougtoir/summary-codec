"""survival object: Kaplan-Meier curve with censor marks and risk table."""

from __future__ import annotations

import numpy as np

from ..base import ScientificObject, _esc


class Survival(ScientificObject):
    """inputs: {"time": [...], "event": [...], "groups"?: [...]}.

    event=1 observed event, 0 censored. Optional per-subject group label;
    when present, curves are fit per group.
    """

    object_class = "survival"
    equivalence_rule = "KM step coordinates exact; risk table counts exact; summaries under rounding rule"

    # -- KM machinery ------------------------------------------------------
    @staticmethod
    def km(time: np.ndarray, event: np.ndarray) -> dict:
        order = np.argsort(time)
        t, e = time[order], event[order]
        ut = np.unique(t)
        n = len(t)
        surv, times, at_risk, n_events, n_cens = [], [], [], [], []
        s = 1.0
        surv.append(1.0); times.append(0.0)
        for u in ut:
            mask = t == u
            d = int(e[mask].sum())
            c = int(mask.sum() - d)
            nr = int((t >= u).sum())
            at_risk.append(nr); n_events.append(d); n_cens.append(c)
            if d:
                s *= (1 - d / nr)
            surv.append(s); times.append(float(u))
        return {"times": times, "surv": surv, "at_risk": at_risk,
                "event_times": ut.tolist(), "n_events": n_events,
                "n_censored": n_cens}

    def _groups(self):
        t = np.asarray(self.inputs["time"], dtype=float)
        e = np.asarray(self.inputs["event"], dtype=int)
        g = self.inputs.get("groups")
        if g is None:
            return {"all": (t, e)}
        g = np.asarray(g)
        return {lab: (t[g == lab], e[g == lab]) for lab in sorted(set(g.tolist()))}

    def analyze(self) -> dict:
        out = {"groups": {}}
        for name, (t, e) in self._groups().items():
            km = self.km(t, e)
            med = next((tt for tt, s in zip(km["times"], km["surv"])
                        if s <= 0.5), None)
            out["groups"][name] = {**km, "median": med,
                                   "n": int(t.size),
                                   "n_events_total": int(e.sum())}
        return out

    def displayed(self, results: dict) -> dict:
        d = {}
        for name, g in results["groups"].items():
            d[f"{name}|n"] = str(g["n"])
            d[f"{name}|events"] = str(g["n_events_total"])
            d[f"{name}|median"] = "NA" if g["median"] is None else self.fmt(g["median"])
            for i, (tt, nr) in enumerate(zip(g["event_times"], g["at_risk"])):
                d[f"{name}|risk@{self.fmt(tt)}"] = str(nr)
        return d

    def secondary_queries(self) -> dict:
        def survival_at(tq: float):
            res = self.analyze()
            out = {}
            for name, g in res["groups"].items():
                s = 1.0
                for tt, ss in zip(g["times"], g["surv"]):
                    if tt <= tq:
                        s = ss
                out[name] = {"t": tq, "S": s}
            return out

        def km_median():
            res = self.analyze()
            return {n: g["median"] for n, g in res["groups"].items()}

        def rmst(tau: float):
            """Restricted mean survival time by group up to tau."""
            tau = float(tau)
            out = {}
            for name, (t, e) in self._groups().items():
                km = self.km(t, e)
                area = 0.0
                prev_t, prev_s = 0.0, 1.0
                for tt, ss in zip(km["times"][1:], km["surv"][1:]):
                    stop = min(float(tt), tau)
                    if stop > prev_t:
                        area += (stop - prev_t) * prev_s
                    if float(tt) >= tau:
                        break
                    prev_t, prev_s = float(tt), float(ss)
                if prev_t < tau:
                    area += (tau - prev_t) * prev_s
                out[name] = {"tau": tau, "rmst": float(area)}
            return out

        def logrank():
            """Two-group log-rank test using the standard observed-minus-expected statistic."""
            from scipy import stats
            groups = list(self._groups().items())
            if len(groups) != 2:
                raise ValueError("logrank requires exactly two groups")
            (_, (t1, e1)), (_, (t2, e2)) = groups
            event_times = np.unique(np.concatenate([
                t1[e1 == 1], t2[e2 == 1]
            ]))
            oe = 0.0
            var = 0.0
            for tt in event_times:
                n1 = int((t1 >= tt).sum())
                n2 = int((t2 >= tt).sum())
                d1 = int(((t1 == tt) & (e1 == 1)).sum())
                d2 = int(((t2 == tt) & (e2 == 1)).sum())
                n = n1 + n2
                d = d1 + d2
                if n <= 1 or d == 0:
                    continue
                exp1 = d * n1 / n
                oe += d1 - exp1
                var += (n1 * n2 * d * (n - d)) / (n * n * (n - 1))
            chi2 = (oe * oe / var) if var > 0 else 0.0
            return {"chi2": float(chi2),
                    "p": float(stats.chi2.sf(chi2, 1))}

        queries = {
            "survival_at": survival_at,
            "km_median": km_median,
            "rmst": rmst,
        }
        if len(self._groups()) == 2:
            queries["logrank"] = logrank
        return queries

    # -- rendering ---------------------------------------------------------
    COLORS = ["#4C72B0", "#C44E52", "#55A868", "#8172B2"]

    def draw_figure(self, ax, displayed):
        for i, (name, (t, e)) in enumerate(self._groups().items()):
            km = self.km(t, e)
            xs = np.array(km["times"]); ys = np.array(km["surv"])
            ax.step(xs, ys, where="post", color=self.COLORS[i % 4],
                    label=name)
            cens = t[e == 0]
            for ct in cens:
                s = ys[xs <= ct][-1] if (xs <= ct).any() else 1.0
                ax.plot([ct], [s], marker="+", color=self.COLORS[i % 4])
        ax.set_ylim(0, 1.05)
        ax.set_xlabel("time"); ax.set_ylabel("S(t)")
        ax.set_title(self.title); ax.legend()

    def svg_body(self, displayed):
        res = self.analyze()
        tmax = max((max(g["times"]) for g in res["groups"].values()), default=1)
        left, base, plot_w, plot_h = 70, 340, 500, 280
        out = [f'<text x="320" y="25" font-size="15" text-anchor="middle">{_esc(self.title)}</text>',
               f'<line x1="{left}" y1="{base}" x2="{left+plot_w}" y2="{base}" stroke="black"/>',
               f'<line x1="{left}" y1="{base}" x2="{left}" y2="{base-plot_h}" stroke="black"/>']
        for i, (name, g) in enumerate(res["groups"].items()):
            col = self.COLORS[i % 4]
            pts = []
            for tt, ss in zip(g["times"], g["surv"]):
                pts.append((left + tt / tmax * plot_w, base - ss * plot_h))
            path = f'M {pts[0][0]:.1f} {pts[0][1]:.1f} '
            for j in range(1, len(pts)):
                x0, y0 = pts[j - 1]; x1, y1 = pts[j]
                path += f"L {x1:.1f} {y0:.1f} L {x1:.1f} {y1:.1f} "
            out.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="2"/>')
            out.append(f'<text x="{left+plot_w+5}" y="{base- i*15 -5}" '
                       f'font-size="11" fill="{col}">{_esc(name)}</text>')
        return "".join(out)
