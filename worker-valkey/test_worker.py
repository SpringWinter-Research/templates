import unittest
from worker import process_message

class WorkerTest(unittest.TestCase):
    def test_acknowledges_only_after_result_is_stored(self):
        class Cache:
            def __init__(self): self.calls = []
            def set(self, *args, **kwargs): self.calls.append("set")
            def xack(self, *args): self.calls.append("ack")
        cache = Cache()
        process_message(cache, "1-0", {"text": "hello"})
        self.assertEqual(cache.calls, ["set", "ack"])

    def test_failed_processing_does_not_acknowledge(self):
        class Cache:
            def set(self, *args, **kwargs): raise RuntimeError("store failed")
            def xack(self, *args): self.fail("must not acknowledge")
        with self.assertRaises(RuntimeError): process_message(Cache(), "1-0", {"text": "hello"})

if __name__ == "__main__": unittest.main()
