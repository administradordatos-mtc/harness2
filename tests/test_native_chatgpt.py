import unittest

from harness2.substrate import codex


class NativeTests(unittest.TestCase):
    def test_native_environment(self):
        env = codex.chatgpt_env(dict(HOME="/user", PATH="/bin", OPENAI_API_KEY="x",
                                     CODEX_HOME="/custom", VERTEX_PROXY_KEY="x"))
        self.assertEqual(env, {"HOME": "/user", "PATH": "/bin"})

    def test_fail_closed(self):
        with self.assertRaises(RuntimeError):
            codex.CodexSubstrate(native=True).preflight(require_bridge=True)

    def test_selection(self):
        self.assertEqual(codex.parse_choice("a\n", ["a", "b"]), "a")
        with self.assertRaises(ValueError):
            codex.parse_choice("wrong", ["a", "b"])

    def test_jobbench_opt_in(self):
        from unittest.mock import patch
        from harness2.cli._common import make_adapter
        with patch.dict("os.environ", HARNESS2_JB_CHATGPT="1"):
            self.assertTrue(make_adapter("jb", None, "cx").substrate.native)
            self.assertFalse(make_adapter("lab", None, "cx").substrate.native)

    def test_requires_chatgpt(self):
        for status in ("Not logged in", "Logged in using an API key"):
            with self.assertRaises(RuntimeError):
                codex.check_login(status)
        codex.check_login("Logged in using ChatGPT\n")
