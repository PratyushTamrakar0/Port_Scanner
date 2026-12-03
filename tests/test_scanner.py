import socket
import unittest

from portscanner.scanner import scan_port
from portscanner.utils import validate_ip, parse_port_list


class ScannerTests(unittest.TestCase):
    def test_validate_ip(self):
        self.assertTrue(validate_ip("192.168.1.1"))
        self.assertFalse(validate_ip("not-an-ip"))

    def test_parse_port_list(self):
        self.assertEqual(parse_port_list("21, 22,80"), [21, 22, 80])

    def test_parse_port_list_errors(self):
        for bad in ("abc", "0", "70000"):
            with self.assertRaises(ValueError):
                parse_port_list(bad)

    def test_open_and_closed(self):
        srv = socket.socket()
        srv.bind(("127.0.0.1", 0))   # port 0 = OS picks a free port
        srv.listen()
        port = srv.getsockname()[1]
        self.assertEqual(scan_port("127.0.0.1", port)[1], "OPEN")
        srv.close()
        self.assertEqual(scan_port("127.0.0.1", port)[1], "CLOSED")


if __name__ == "__main__":
    unittest.main()