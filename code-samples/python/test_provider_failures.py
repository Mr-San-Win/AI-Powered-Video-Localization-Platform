# SPDX-License-Identifier: MIT
import ssl
import unittest
from unittest.mock import Mock
from provider_failures import (HttpFailure, ProviderRequestFailed, RemoteInterruption,
                               RequestConstructionError, classify, retry_call)


class ProviderFailureTests(unittest.TestCase):
    def test_transient_statuses_are_explicit(self):
        for status in (408, 429, 500, 503, 599):
            with self.subTest(status=status):
                self.assertTrue(classify(HttpFailure(status)).retryable)

    def test_auth_and_request_statuses_are_not_retried(self):
        for status in (400, 401, 403, 404, 422):
            with self.subTest(status=status):
                self.assertFalse(classify(HttpFailure(status)).retryable)

    def test_timeout_then_success(self):
        call = Mock(side_effect=[TimeoutError("example detail"), "ready"])
        pauses = []
        self.assertEqual(retry_call(call, max_attempts=3, sleep=pauses.append), "ready")
        self.assertEqual(call.call_count, 2)
        self.assertEqual(pauses, [1.0])

    def test_exhaustion_is_bounded_and_chained(self):
        failure = HttpFailure(503)
        call = Mock(side_effect=failure)
        pauses = []
        with self.assertRaises(ProviderRequestFailed) as result:
            retry_call(call, max_attempts=3, sleep=pauses.append)
        self.assertIs(result.exception.__cause__, failure)
        self.assertEqual(call.call_count, 3)
        self.assertEqual(pauses, [1.0, 2.0])

    def test_permanent_error_runs_once(self):
        call = Mock(side_effect=ValueError("example provider response"))
        sleep = Mock()
        with self.assertRaises(ProviderRequestFailed) as result:
            retry_call(call, max_attempts=4, sleep=sleep)
        self.assertEqual(str(result.exception), "Provider request failed.")
        self.assertNotIn("example provider response", str(result.exception))
        self.assertEqual(call.call_count, 1)
        sleep.assert_not_called()

    def test_explicit_transport_categories(self):
        self.assertTrue(classify(ConnectionError()).retryable)
        self.assertTrue(classify(RemoteInterruption()).retryable)
        self.assertFalse(classify(OSError("unknown filesystem/request failure")).retryable)
        self.assertFalse(classify(RequestConstructionError()).retryable)

    def test_tls_cause_overrides_connection_retry(self):
        outer = ConnectionError("example detail")
        outer.__cause__ = ssl.SSLError("example trust failure")
        self.assertEqual(classify(outer).category, "tls_configuration")
        self.assertFalse(classify(outer).retryable)

    def test_diagnostics_do_not_contain_messages(self):
        detail = "example response content excluded from diagnostics"
        self.assertNotIn(detail, str(classify(TimeoutError(detail)).diagnostic()))
        self.assertEqual(set(classify(HttpFailure(503)).diagnostic()),
                         {"category", "retryable", "status"})

    def test_exception_cause_cycle_terminates(self):
        first, second = RuntimeError(), RuntimeError()
        first.__cause__, second.__cause__ = second, first
        self.assertFalse(classify(first).retryable)

    def test_invalid_attempt_limit_does_not_call_operation(self):
        call = Mock()
        for limit in (0, -1, 1.5, True):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                retry_call(call, max_attempts=limit, sleep=Mock())
        call.assert_not_called()


if __name__ == "__main__":
    unittest.main()
