import unittest
from importlib.metadata import version


class PackageTests(unittest.TestCase):
    def test_public_imports(self):
        from tiingodata import TiingoError, TiingoRESTClient

        self.assertTrue(issubclass(TiingoError, Exception))
        self.assertTrue(callable(TiingoRESTClient.get_stock_historical))
        self.assertTrue(version("tiingodata"))
