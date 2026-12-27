"""Offline tests. Use temporary files and scripted replies through the real Groq SDK."""

import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import httpx
from groq import Groq

if __package__:
    from . import coding_agent
    from .file_tools import read_file, replace_line, search_files
else:
    import coding_agent
    from file_tools import read_file, replace_line, search_files


def call(name, **arguments):
    return {"tool_calls": [{"type": "function", "id": "abc123", "function": {
        "name": name, "arguments": json.dumps(arguments),
    }}]}


@patch.dict("os.environ", GROQ_API_KEY="offline")
class TerminalTests(unittest.TestCase):
    def test_prompt_waits_for_description_then_runs_once(self):
        problem = "When I add 7 and 3 I get 4."
        output = io.StringIO()
        with (patch("sys.stdin", io.StringIO(f"   \n{problem}\n")),
              redirect_stdout(output), patch.object(coding_agent, "Groq") as groq,
              patch.object(coding_agent, "run_agent") as run):
            self.assertEqual(coding_agent.main([]), 0)
            self.assertEqual(output.getvalue().count("What problem should I fix?"), 2)
            run.assert_called_once_with(groq.return_value.__enter__.return_value, problem, dry_run=False)

    def test_cancel_before_connecting(self):
        for signal in (EOFError, KeyboardInterrupt):
            with (self.subTest(signal=signal), patch("builtins.input", side_effect=signal),
                  redirect_stdout(io.StringIO()), patch.object(coding_agent, "Groq") as groq):
                self.assertEqual(coding_agent.main([]), 0)
                groq.assert_not_called()

    def test_preview_with_and_without_command_line_task(self):
        for args in (["--dry-run"], ["--dry-run", "Check", "division"]):
            with (self.subTest(args=args), patch("builtins.input", return_value="Check division") as prompt,
                  redirect_stdout(io.StringIO()), patch.object(coding_agent, "Groq"),
                  patch.object(coding_agent, "run_agent") as run):
                self.assertEqual(coding_agent.main(args), 0)
                self.assertEqual(prompt.call_count, int(len(args) == 1))
                self.assertEqual(run.call_args.args[1], "Check division")
                self.assertTrue(run.call_args.kwargs["dry_run"])


class CodingAgentTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.path = self.root / "math.cpp"
        self.original = b"\xef\xbb\xbfint add(int a, int b) {\r\n    return a - b;\r\n}"
        self.path.write_bytes(self.original)
        (self.root / "other.cpp").write_text("int other() { return 1; }")
        (self.root / ".env").write_text("PRIVATE")
        self.replies = [
            call("search_files", query="add"),
            call("read_file", filename="math.cpp"),
            {"content": '{"line_number": 2, "diagnosis": "add subtracts."}'},
            call("replace_line", line_number=2, old_line="return a - b;", new_line="return a + b;"),
        ]
        self.requests = []
        self.trace = io.StringIO()

    def respond(self, request):
        self.requests.append(json.loads(request.content))
        reply = self.replies.pop(0)
        return httpx.Response(200, json={
            "id": "test", "created": 0, "object": "chat.completion", "model": "test",
            "choices": [{"index": 0, "message": {"role": "assistant", **reply},
                         "finish_reason": "tool_calls" if "tool_calls" in reply else "stop"}],
            "usage": {"prompt_tokens": 12, "completion_tokens": 3, "total_tokens": 15},
        })

    def run_task(self, dry_run=False):
        http = httpx.Client(transport=httpx.MockTransport(self.respond))
        with Groq(api_key="offline", http_client=http) as client, redirect_stdout(self.trace):
            return coding_agent.run_agent(client, "Fix add", workspace=self.root, dry_run=dry_run)

    def test_handoffs_and_exact_edit(self):
        self.assertIn("math.cpp:2", self.run_task())
        self.assertEqual(self.path.read_bytes(), self.original.replace(b"a - b", b"a + b"))
        self.assertEqual(len(self.requests), 4)
        contexts = [json.loads(r["messages"][1]["content"]) for r in self.requests]
        self.assertIn("other.cpp", contexts[1]["candidates"])
        self.assertNotIn(".env", contexts[1]["candidates"])
        self.assertIn("add", contexts[1]["candidates"]["math.cpp"][0])
        self.assertIn("2 |     return a - b;", contexts[2]["source"])
        self.assertEqual(contexts[3]["finding"]["line_number"], 2)
        for marker in ("search_files", "read_file", "Diagnosis", "replace_line", "15 tokens"):
            self.assertIn(marker, self.trace.getvalue())

    def test_preview(self):
        self.assertIn("Preview", self.run_task(dry_run=True))
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_no_bug_skips_fixer(self):
        self.replies[2] = {"content": '{"line_number": null, "diagnosis": "No clear bug."}'}
        self.assertIn("No file changed", self.run_task())
        self.assertEqual(len(self.requests), 3)
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_fixer_can_decline(self):
        self.replies[3] = {"content": "Insufficient evidence."}
        self.assertIn("No file changed", self.run_task())
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_unlisted_file_is_rejected(self):
        self.replies[1] = call("read_file", filename="../other.cpp")
        with self.assertRaisesRegex(ValueError, "search results"):
            self.run_task()

    def test_empty_workspace_skips_reader(self):
        self.root = self.root / "empty"
        self.root.mkdir()
        self.assertIn("No eligible", self.run_task())
        self.assertEqual(len(self.requests), 1)

    def test_locator_cannot_edit(self):
        self.replies[0] = self.replies[3]
        with self.assertRaisesRegex(ValueError, "search_files"):
            self.run_task()
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_incomplete_diagnosis_stops_before_edit(self):
        self.replies[2] = {"content": '{"diagnosis": "Unclear."}'}
        with self.assertRaisesRegex(ValueError, "line number"):
            self.run_task()
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_fixer_cannot_switch_lines(self):
        self.replies[3] = call("replace_line", line_number=3, old_line="}", new_line="};")
        with self.assertRaisesRegex(ValueError, "different line"):
            self.run_task()
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_invalid_edits_are_rejected(self):
        source = read_file(self.root, search_files(self.root, ""), self.path.name)
        for number, old, new in [
            (0, "}", "};"),
            (2, "wrong", "return a + b;"),
            (2, "return a - b;", "return a + b;\n}"),
            (2, "return a - b;", "return a - b;"),
        ]:
            with self.subTest(new=new), self.assertRaises(ValueError):
                replace_line(source, number, old, new)
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_user_edit_is_preserved(self):
        source = read_file(self.root, search_files(self.root, ""), self.path.name)
        changed = self.original + b"\r\n// my change"
        self.path.write_bytes(changed)
        with self.assertRaisesRegex(ValueError, "changed"):
            replace_line(source, 2, "return a - b;", "return a + b;")
        self.assertEqual(self.path.read_bytes(), changed)


if __name__ == "__main__":
    unittest.main()
