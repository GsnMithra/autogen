<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/hero-dark.svg">
  <img alt="AutoGen: Multi-agent experiments with AutoGen and a local Llama 3 on Ollama." src=".github/readme/hero-light.svg">
</picture>

Experiments with [AutoGen](https://github.com/microsoft/autogen) multi-agent conversations running against a local Llama 3 model served by [Ollama](https://ollama.com).

- `twoway/main.py`: a two-agent chat between an assistant and a user proxy. It asks for a chart of META and Tesla stock price changes. The proxy runs the generated code locally (no Docker) and asks for human input at every turn.
- `groupchat/main.py`: a group chat of role-played agents (a human Admin, an Engineer, a Scientist and others) that plan a task, get the plan approved by the Admin, and write code to disk.

## Run

```bash
ollama pull llama3            # Ollama serves an OpenAI-compatible API on localhost:11434
pip install pyautogen
python twoway/main.py
python groupchat/main.py
```

Both scripts point AutoGen at `http://localhost:11434/v1` with model `llama3`. Change `config_list` to use another model or endpoint.
