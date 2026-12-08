# file-explorer-agent

[![CI](https://github.com/ozkurtomer/file-explorer-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ozkurtomer/file-explorer-agent/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-qwen3%3A4b-000000)
![Runs locally](https://img.shields.io/badge/runs-100%25%20local-2ea44f)

**A small, fully local AI agent that answers questions about the files in one folder, and cannot read anything outside it.**

It uses [Ollama](https://ollama.com) tool calling with a 4B model, so it runs on a laptop with no API key and no data leaving the machine.

```text
Sorun: Projenin bütçesi ne kadar ve ekipte kimler var?

--- Round 1 ---
Tool requested: list_files
--- Round 2 ---
Tool requested: read_file   {'filename': 'project-budget.txt'}
Tool requested: read_file   {'filename': 'project-team.txt'}
--- Round 3 ---
Answer: ... (kaynak: project-budget.txt, project-team.txt)
```

## What it shows

| Idea | Where |
|---|---|
| Three tools: `list_files`, `read_file`, `count_files` | `main.py` |
| **Sandbox in code, not in the prompt**: paths are resolved and must stay inside `sample_files/`; symlinks are skipped | `read_file`, `list_files` |
| Strict argument validation per tool | `execute_tool` |
| **Retry once** on a temporary read failure (`SIMULATE_READ_FAILURE = True` to try it) | `execute_tool` |
| **No answer without evidence**: if the model answers before reading a file, the answer is rejected and it is told to use the tools | `main` loop |
| File contents are treated as data, not instructions (prompt-injection hygiene) | system prompt |
| Round limit so the loop always ends | `MAX_ROUNDS` |

`path_check.py` shows the path traversal check on its own, `model_check.py` checks that the local model is ready.

## Run it

```bash
ollama pull qwen3:4b-instruct
pip install -r requirements.txt
python main.py
```

Put your own `.txt` files in `sample_files/` to ask about them. The prompt and answers are in Turkish; change the system prompt in `main.py` for another language.

## Tests

The tools are tested without a model, including path traversal attempts:

```bash
pip install pytest && python -m pytest -q tests
```

## License

MIT
