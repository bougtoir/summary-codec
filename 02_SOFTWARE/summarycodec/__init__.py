"""Summary Codec — recoverable and verifiable scientific objects."""

__version__ = "0.1.0"
CODEC_VERSION = __version__

from .core import Level, Status, ValidationReport  # noqa: F401
from .api import plot, attach, verify, sign, reproduce, reanalyze  # noqa: F401
