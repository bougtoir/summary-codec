"""Cryptographic integrity: SHA-256 hash chain + Ed25519 signatures.

Uses the cryptography library only; no invented algorithms.
"""

from __future__ import annotations

import base64
import hashlib
import os

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)


def generate_keypair() -> tuple[Ed25519PrivateKey, Ed25519PublicKey]:
    priv = Ed25519PrivateKey.generate()
    return priv, priv.public_key()


def public_key_pem(pub: Ed25519PublicKey) -> str:
    return pub.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode("ascii")


def private_key_pem(priv: Ed25519PrivateKey,
                    password: bytes | None = None) -> bytes:
    enc = (serialization.BestAvailableEncryption(password)
           if password else serialization.NoEncryption())
    return priv.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        enc,
    )


def save_private_key(priv: Ed25519PrivateKey, path: str,
                     password: bytes | None = None) -> None:
    with open(path, "wb") as fh:
        fh.write(private_key_pem(priv, password=password))
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


def save_public_key(pub: Ed25519PublicKey, path: str) -> None:
    with open(path, "w", encoding="ascii") as fh:
        fh.write(public_key_pem(pub))


def load_private_key_file(path: str,
                          password: bytes | None = None) -> Ed25519PrivateKey:
    with open(path, "rb") as fh:
        key = serialization.load_pem_private_key(fh.read(), password=password)
    if not isinstance(key, Ed25519PrivateKey):
        raise TypeError("not an Ed25519 private key")
    return key


def load_public_key(pem: str) -> Ed25519PublicKey:
    key = serialization.load_pem_public_key(pem.encode("ascii"))
    if not isinstance(key, Ed25519PublicKey):
        raise TypeError("not an Ed25519 public key")
    return key


def key_fingerprint(pub: Ed25519PublicKey) -> str:
    raw = pub.public_bytes(
        serialization.Encoding.Raw,
        serialization.PublicFormat.Raw,
    )
    return hashlib.sha256(raw).hexdigest()[:16]


def signed_digest(manifest_hash: str, payload_hash: str) -> bytes:
    raw = (manifest_hash + payload_hash).encode("ascii")
    return hashlib.sha256(raw).digest()


def sign(priv: Ed25519PrivateKey, manifest_hash: str, payload_hash: str) -> str:
    sig = priv.sign(signed_digest(manifest_hash, payload_hash))
    return base64.b64encode(sig).decode("ascii")


def verify(pub: Ed25519PublicKey, manifest_hash: str, payload_hash: str,
           sig_b64: str) -> bool:
    try:
        pub.verify(base64.b64decode(sig_b64),
                   signed_digest(manifest_hash, payload_hash))
        return True
    except Exception:
        return False
