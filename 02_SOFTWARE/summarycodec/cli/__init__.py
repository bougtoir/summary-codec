"""Command-line interface for Summary Codec and STUP.

Core workflow:
  plot/encode -> sign -> inspect -> verify -> decode -> reproduce -> reanalyze
"""

from __future__ import annotations

import argparse
import json
import sys

from .. import crypto
from ..core import Level, canonical_json
from ..core.codec import encode as encode_object
from ..attaching import attach as attach_object
from ..decoders import decode, detect_and_extract
from ..objects import REGISTRY
from ..plotting import object_from_csv
from ..rendering import normalize_render_spec
from ..reproduction import reproduce
from ..signing import resign
from ..validators import validate


def _obj(args):
    with open(args.inputs, encoding="utf-8") as fh:
        inputs = json.load(fh)
    cls = REGISTRY[args.object]
    return cls(inputs, title=args.title or "",
               rounding=getattr(args, "rounding", "2"))


def _private_key(path):
    return crypto.load_private_key_file(path) if path else None


def _add_render_args(parser):
    parser.add_argument("--dpi", type=int, default=100)
    parser.add_argument("--width-px", type=int)
    parser.add_argument("--height-px", type=int)
    parser.add_argument("--width-mm", type=float)
    parser.add_argument("--height-mm", type=float)
    parser.add_argument("--png-compress-level", type=int, default=6)
    parser.add_argument("--tiff-compression")
    parser.add_argument("--signature-badge", action="store_true")
    parser.add_argument("--max-size",
                        help="Hard file-size ceiling such as 10MB; never "
                             "silently lowers the STUP level")
    parser.add_argument("--private-key",
                        help="Ed25519 private PEM; otherwise an ephemeral "
                             "demonstration key is generated")


def _render_spec(args):
    return normalize_render_spec(
        dpi=args.dpi,
        width_px=args.width_px,
        height_px=args.height_px,
        width_mm=args.width_mm,
        height_mm=args.height_mm,
        png_compress_level=args.png_compress_level,
        tiff_compression=args.tiff_compression,
        signature_badge=args.signature_badge,
    )


def _encode_args(parser):
    parser.add_argument("--format", required=True,
                        choices=["svg", "png", "tiff"])
    parser.add_argument("--level", required=True,
                        choices=[l.value for l in Level])
    parser.add_argument("--out", required=True)
    parser.add_argument("--title", default="")
    parser.add_argument("--rounding", default="2")
    parser.add_argument("--actor", default="author")
    _add_render_args(parser)


def _print_verify_human(rep):
    print(f"STUP verification: {rep.status.value}")
    print(f"object: {rep.object_id or '-'}  level: {rep.declared_level or '-'}")
    for c in rep.checks:
        mark = "PASS" if c["ok"] else "FAIL"
        detail = f" — {c['detail']}" if c.get("detail") else ""
        print(f"{mark:4}  {c['check']}{detail}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="summarycodec")
    sub = p.add_subparsers(dest="cmd", required=True)

    # Low-level JSON-object encoder.
    e = sub.add_parser("encode", help="encode a JSON scientific object")
    e.add_argument("--object", required=True, choices=sorted(REGISTRY))
    e.add_argument("--inputs", required=True)
    _encode_args(e)

    # External figure + data payload. This is intentionally weaker than plot.
    at = sub.add_parser("attach", help="bind data to an externally generated figure")
    at.add_argument("figure")
    at.add_argument("--object", required=True, choices=sorted(REGISTRY))
    at.add_argument("--inputs", required=True)
    at.add_argument("--level", required=True, choices=[l.value for l in Level])
    at.add_argument("--out", required=True)
    at.add_argument("--title", default="")
    at.add_argument("--rounding", default="2")
    at.add_argument("--actor", default="author")
    at.add_argument("--private-key")

    # Researcher-facing CSV -> analysis -> figure -> STUP object path.
    pl = sub.add_parser("plot", help="create a signed recoverable figure from CSV")
    pl.add_argument("data")
    pl.add_argument("--kind", required=True, choices=sorted(REGISTRY))
    pl.add_argument("--x")
    pl.add_argument("--value")
    pl.add_argument("--group")
    pl.add_argument("--time")
    pl.add_argument("--event")
    pl.add_argument("--row")
    pl.add_argument("--col")
    pl.add_argument("--variables",
                    help="comma-separated Table 1 variables")
    pl.add_argument("--bins", type=int, default=10)
    _encode_args(pl)

    kg = sub.add_parser("keygen", help="create an Ed25519 signing keypair")
    kg.add_argument("--private", default="summarycodec_ed25519.pem")
    kg.add_argument("--public", default="summarycodec_ed25519.pub.pem")

    sg = sub.add_parser("sign", help="re-sign an existing Summary Codec object")
    sg.add_argument("file")
    sg.add_argument("--key", required=True)
    sg.add_argument("--out", required=True)
    sg.add_argument("--actor", default="author")

    i = sub.add_parser("inspect")
    i.add_argument("file")

    v = sub.add_parser("verify")
    v.add_argument("file")
    v.add_argument("--explain", action="store_true")

    d = sub.add_parser("decode")
    d.add_argument("file")
    d.add_argument("--out")

    rp = sub.add_parser("reproduce")
    rp.add_argument("file")
    rp.add_argument("--out",
                    help="write the reproduced visible figure")

    ra = sub.add_parser("reanalyze")
    ra.add_argument("file")
    ra.add_argument("--query", required=True)
    ra.add_argument("--args", default="[]")

    args = p.parse_args(argv)

    if args.cmd == "keygen":
        priv, pub = crypto.generate_keypair()
        crypto.save_private_key(priv, args.private)
        crypto.save_public_key(pub, args.public)
        print(json.dumps({
            "private_key": args.private,
            "public_key": args.public,
            "fingerprint": crypto.key_fingerprint(pub),
            "warning": "private key is unencrypted; protect it as a secret",
        }, indent=2))
        return 0

    if args.cmd == "encode":
        manifest = encode_object(
            _obj(args), args.format, Level(args.level), args.out,
            private_key=_private_key(args.private_key),
            actor=args.actor, render_spec=_render_spec(args),
            max_size=args.max_size,
        )
        print(json.dumps({
            "object_id": manifest["object_id"],
            "object_hash": manifest["object_hash"],
            "level": manifest["declared_level"],
            "format": args.format,
            "signature_fingerprint": manifest["signature_fingerprint"],
            "out": args.out,
        }, indent=2))
        return 0

    if args.cmd == "attach":
        manifest = attach_object(
            args.figure, _obj(args), Level(args.level), args.out,
            private_key=_private_key(args.private_key), actor=args.actor,
        )
        print(json.dumps({
            "object_id": manifest["object_id"],
            "level": manifest["declared_level"],
            "format": manifest["format"],
            "generation_mode": "external",
            "signature_fingerprint": manifest["signature_fingerprint"],
            "verification_note": (
                "external figure binding is PARTIALLY_VERIFIABLE because "
                "D→A→S→I derivation was not performed by Summary Codec"
            ),
            "out": args.out,
        }, indent=2))
        return 0

    if args.cmd == "plot":
        variables = ([v.strip() for v in args.variables.split(",") if v.strip()]
                     if args.variables else None)
        obj = object_from_csv(
            args.kind, args.data, title=args.title,
            x=args.x, value=args.value, group=args.group,
            time=args.time, event=args.event, row=args.row, col=args.col,
            variables=variables, bins=args.bins, rounding=args.rounding,
        )
        manifest = encode_object(
            obj, args.format, Level(args.level), args.out,
            private_key=_private_key(args.private_key),
            actor=args.actor, render_spec=_render_spec(args),
            max_size=args.max_size, generation_mode="summarycodec",
        )
        print(json.dumps({
            "object_id": manifest["object_id"],
            "level": manifest["declared_level"],
            "format": args.format,
            "render_spec": manifest["render_spec"],
            "signature_fingerprint": manifest["signature_fingerprint"],
            "out": args.out,
        }, indent=2))
        return 0

    if args.cmd == "sign":
        result = resign(
            args.file, args.out, crypto.load_private_key_file(args.key),
            actor=args.actor,
        )
        print(json.dumps(result, indent=2))
        return 0

    if args.cmd == "inspect":
        adapter, env = detect_and_extract(args.file)
        if adapter is None:
            print("FORMAT_UNSUPPORTED")
            return 1
        if env is None:
            print(f"format={adapter.name} envelope=ABSENT")
            return 1
        if env.get("__corrupt__"):
            print("CORRUPT")
            return 1
        m, payload = env["manifest"], env["payload"]
        print(json.dumps({
            "format": adapter.name,
            "object_id": m["object_id"],
            "object_class": m["object_class"],
            "declared_level": m["declared_level"],
            "object_hash": m["object_hash"],
            "generation_mode": m.get("generation_mode", "legacy"),
            "render_spec": m.get("render_spec"),
            "signature": {
                "scheme": m.get("signature_scheme"),
                "fingerprint": m.get("signature_fingerprint"),
                "visible_badge": bool(payload.get("signature_badge_text")),
            },
            "secondary_queries": payload.get("secondary_queries", []),
            "provenance_events": len(m.get("provenance", {}).get("chain", [])),
        }, indent=2))
        return 0

    if args.cmd == "verify":
        rep = validate(args.file)
        if args.explain:
            _print_verify_human(rep)
        else:
            print(json.dumps(rep.to_dict(), indent=2))
        return 0 if rep.ok else 1

    if args.cmd == "decode":
        payload = decode(args.file)
        text = canonical_json(payload).decode("utf-8")
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write(text)
        else:
            print(text)
        return 0

    if args.cmd == "reproduce":
        result = reproduce(args.file, out_path=args.out)
        print(json.dumps(result, indent=2, default=str))
        return 0 if all(result[k] for k in (
            "analysis_reproduction", "displayed_reproduction",
            "semantic_scene", "render_reproduction")) else 1

    if args.cmd == "reanalyze":
        payload = decode(args.file)
        obj = REGISTRY[payload["object_class"]](
            payload["inputs"], title=payload.get("title", ""),
            rounding=payload.get("rounding_rule", "2"))
        fn = obj.secondary_queries().get(args.query)
        if fn is None:
            available = sorted(obj.secondary_queries())
            print(f"query not declared: {args.query}; available={available}",
                  file=sys.stderr)
            return 2
        out = fn(*json.loads(args.args))
        print(json.dumps(out, indent=2, default=str))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
