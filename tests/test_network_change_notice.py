import contextlib
import copy
import errno
import io
import unittest
from http.server import BaseHTTPRequestHandler
from unittest.mock import patch

import Clouds_Coder as cc

ADDR_GONE = OSError(errno.EADDRNOTAVAIL, "Can't assign requested address")
LISTENERS = [("web-agent", "http", 8080, ""), ("ide", "http", 8082, ""), ("collaboration", "https", 8090, "")]


class NetworkChangeNoticeTests(unittest.TestCase):
    def setUp(self):
        self.state = copy.deepcopy(cc._NETWORK_CHANGE_STATE)
        self.cache = dict(cc._LOCAL_LAN_IP_CACHE)

    def tearDown(self):
        cc._NETWORK_CHANGE_STATE.clear()
        cc._NETWORK_CHANGE_STATE.update(self.state)
        cc._LOCAL_LAN_IP_CACHE.clear()
        cc._LOCAL_LAN_IP_CACHE.update(self.cache)

    def watch(self, *addresses):
        found = iter(addresses)
        out = io.StringIO()
        with patch.object(cc, "detect_local_lan_ip", lambda: next(found)), contextlib.redirect_stdout(out):
            result = cc._network_change_watch("errno:49", delays=(0.0,) * len(addresses), sleep=lambda _: None)
        return result, out.getvalue()

    def test_network_change_errors_are_benign_and_separate(self):
        self.assertTrue(cc.is_network_change_socket_error(ADDR_GONE))
        self.assertTrue(cc.is_benign_socket_error(ADDR_GONE))
        self.assertTrue(cc.is_network_change_socket_error(OSError(errno.ENETDOWN, "down")))
        self.assertFalse(cc.is_network_change_socket_error(ConnectionResetError(errno.ECONNRESET, "reset")))
        self.assertTrue(cc.is_benign_socket_error(ConnectionResetError(errno.ECONNRESET, "reset")))
        self.assertFalse(cc.is_network_change_socket_error(ValueError("x")))
        self.assertFalse(cc.is_benign_socket_error(OSError(errno.EACCES, "denied")))

        class WinAddrGone(OSError):
            winerror = 10049

        self.assertTrue(cc.is_network_change_socket_error(WinAddrGone("x")))

    def test_handler_drops_the_connection_and_reports_once(self):
        handler = cc.Handler.__new__(cc.Handler)
        calls = []

        def boom(self):
            raise ADDR_GONE

        with patch.object(BaseHTTPRequestHandler, "handle", boom), \
                patch.object(cc, "_report_network_change", lambda exc=None: calls.append(exc) or True):
            handler.handle()
        self.assertEqual(calls, [ADDR_GONE])

    def test_changed_address_prints_each_port(self):
        cc.register_network_change_listeners(LISTENERS, bind_host="0.0.0.0", lan_ip="192.168.1.5")
        result, out = self.watch("192.168.1.5", "192.168.1.8")
        self.assertEqual(result, "changed")
        self.assertIn("[network] LAN IP address changed: 192.168.1.5 -> 192.168.1.8 (errno 49)", out)
        for url in ("http://192.168.1.8:8080", "http://192.168.1.8:8082", "https://192.168.1.8:8090"):
            self.assertIn(url, out)
        self.assertEqual(cc._NETWORK_CHANGE_STATE["last_ip"], "192.168.1.8")
        self.assertEqual(cc._LOCAL_LAN_IP_CACHE["ip"], "192.168.1.8")
        self.assertFalse(cc._NETWORK_CHANGE_STATE["watching"])
        # A second drop right after stays quiet; a later one names the address.
        self.assertEqual(self.watch("192.168.1.8"), ("quiet", ""))
        cc._NETWORK_CHANGE_STATE["notice_ts"] = 0.0
        result, out = self.watch("192.168.1.8")
        self.assertEqual(result, "unchanged")
        self.assertIn("The LAN address is unchanged: http://192.168.1.8:8080", out)

    def test_missing_address_points_to_local_access(self):
        cc.register_network_change_listeners(LISTENERS, bind_host="0.0.0.0", lan_ip="192.168.1.5")
        result, out = self.watch("127.0.0.1", "127.0.0.1")
        self.assertEqual(result, "unchanged")
        self.assertIn("No LAN address is available yet.", out)
        self.assertIn("http://127.0.0.1:8080", out)

    def test_fixed_host_gets_a_restart_hint_and_loopback_stays_quiet(self):
        cc.register_network_change_listeners(LISTENERS, bind_host="192.168.1.5", lan_ip="192.168.1.5")
        result, out = self.watch("192.168.1.9")
        self.assertEqual(result, "changed")
        self.assertIn("restart it with --host 192.168.1.9 or --host 0.0.0.0", out)
        self.assertNotIn("http://192.168.1.9:8080", out)
        cc.register_network_change_listeners(LISTENERS, bind_host="127.0.0.1", lan_ip="127.0.0.1")
        self.assertEqual(self.watch("192.168.1.9"), ("loopback", ""))

    def test_only_one_recheck_runs_at_a_time(self):
        cc._NETWORK_CHANGE_STATE["watching"] = True
        self.assertFalse(cc._report_network_change(ADDR_GONE))


if __name__ == "__main__":
    unittest.main()
