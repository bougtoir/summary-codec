"""Format adapter interface: transport/embedding only."""

from __future__ import annotations


class Adapter:
    name: str = ""

    def detect(self, data: bytes) -> bool:
        raise NotImplementedError

    def embed(self, visible_bytes: bytes, envelope: bytes) -> bytes:
        raise NotImplementedError

    def extract(self, container: bytes) -> bytes | None:
        raise NotImplementedError

    def strip_envelope(self, container: bytes) -> bytes:
        """Return a valid container with the Summary Codec envelope removed."""
        raise NotImplementedError

    def visible_bytes(self, container: bytes) -> bytes:
        """Bytes hashed as the visible representation V."""
        raise NotImplementedError
