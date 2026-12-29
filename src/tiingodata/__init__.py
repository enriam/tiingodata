"""Public interface for the Tiingo data client."""

from .tiingo_rest_client import TiingoError, TiingoRESTClient

__all__ = ["TiingoError", "TiingoRESTClient"]
