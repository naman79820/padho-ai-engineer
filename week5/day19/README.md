# Day 19 · A sequential coding agent

Describe a bug in plain English. Three agents share one Groq model and work in order to locate a C++ file, diagnose a problem and propose a single-line repair. Python runs the tools and decides which stage comes next. There is no LangGraph or supervisor.

## Try it yourself

[calculator.cpp](workspace/calculator.cpp) starts with working `add`, `subtract`, `multiply` and `divide` functions. Change an operator in one function, leave the assertions in `main` alone and save the file. You can also run the agent on the unchanged file to check whether it leaves correct code alone.

From the **project root** in PowerShell, start the agent.

```powershell
.\week5\.venv\Scripts\python.exe .\week5\day19\coding_agent.py
```

When you see **What problem should I fix?**, describe the issue in your own words and press Enter. You can describe a symptom without knowing the filename or line number. The agent waits for a nonempty answer before calling Groq, handles one request and exits. Press Ctrl+C at the prompt to cancel.

Use `--dry-run` for the same prompt with a preview instead of a write.

```powershell
.\week5\.venv\Scripts\python.exe .\week5\day19\coding_agent.py --dry-run
```

**Each invocation starts a fresh model run.** The apply command asks the model again, so it may differ from the preview. Review the printed before/after lines and the saved file. If you have a C++ compiler, build and run the program with assertions enabled to check all four operations. Success is silent.

## System architecture

```mermaid
flowchart TD
    CLI["CLI · task and preview flag"] --> P["Python orchestrator · run_agent"]
    P --> L["1 · Locator chooses search text"]
    L --> S["search_files · local filenames and matching lines"]
    S -->|Candidates| R["2 · Reader chooses one file"]
    S -->|No files| N["Stop without writing"]
    R --> T["read_file · local snapshot and numbered source"]
    T --> D["Reader diagnoses the source"]
    D -->|No clear one-line bug| N
    D -->|Line number and diagnosis| F["3 · Fixer reviews and proposes an edit"]
    F -->|Declines| N
    F -->|Tool call| V["replace_line · validate line and snapshot"]
    V -->|Preview| A["Print proposed change only"]
    V -->|Apply| W["Replace file atomically and verify saved bytes"]
    V -->|Mismatch| E["Stop and report the error"]
```

### What makes these separate agents?

The agents have different instructions, context and tool permissions. They run in a single Python process with one Groq client. A full repair takes four model requests because the Reader needs to select the file before it can inspect its contents.

| Request | What the model receives | What Python does with the result |
| --- | --- | --- |
| 1 · Locator | Task and the `search_files` schema | Searches for the requested literal text, ignoring case. An empty query lists files. |
| 2 · Reader | Task, filenames, up to four matching lines per file and the `read_file` schema | Reads the selected candidate, keeps its original bytes locally and numbers its lines from 1. |
| 3 · Reader | Task, filename and numbered source | Validates JSON containing `line_number` and `diagnosis`. A null line ends the run. |
| 4 · Fixer | Task, filename, source, diagnosis and the `replace_line` schema | Accepts a refusal or validates a single proposed edit against the Reader's target. |

The **model requests** a tool by returning its name and arguments. **Python executes** the corresponding function. The Fixer has no filename argument, so it cannot redirect a write to another file. The terminal shows the model and stage, token counts, tool arguments, results, diagnosis, proposed change and final status. The diagnosis summarizes the evidence for the edit.

I prefer **sequential orchestration** here because each stage needs the previous stage's output. A supervisor becomes useful if the next action depends on new evidence, such as choosing between reading another file, running a test or retrying a failed repair.

### Boundaries

- The agent considers UTF-8 files directly inside [workspace/](workspace/) with extensions `.cpp`, `.cc`, `.cxx`, `.h` or `.hpp`, up to 32 KiB each. It skips dotfiles and symbolic links. Search keeps filenames even when there is no text match.
- Each run inspects one selected file and edits at most one line. The tool rejects mismatched old text, empty or multiline replacements, a different target line and changes detected since the file was read. It preserves indentation, line endings and any UTF-8 byte order mark.
- The save check verifies the written bytes. The agent does not compile or execute model-generated code. The calculator assertions provide an independent check of behavior.
- The task, candidate filenames, matching snippets and selected source go to Groq, including in preview mode. Only put code you want to share with Groq in the workspace.

## Environment and tests

Week 5 has an isolated Python 3.11 environment in `week5/.venv`. It reads `GROQ_API_KEY` from the environment or the project root `.env`, like Day 18. The default [Groq model](https://console.groq.com/docs/model/openai/gpt-oss-120b) is `openai/gpt-oss-120b`. If you set `GROQ_MODEL`, choose a model that supports tool calls and JSON object mode.

Recreate the environment from the lockfile if needed.

```powershell
uv sync --project week5 --locked
```

Run the offline tests from the project root. They use temporary files and simulated HTTP replies through the Groq SDK. They require no API key and leave your calculator untouched.

```powershell
.\week5\.venv\Scripts\python.exe -m unittest discover -s week5/day19 -v
```

To follow the implementation, start with [run_agent in coding_agent.py](coding_agent.py), then read the three functions in [file_tools.py](file_tools.py). The [tests](test_coding_agent.py) show how the handoffs and write checks behave when a model responds incorrectly.
