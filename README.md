# gitara: an SLM converting your requests to git commands

![gitara](gitara.png)

This project demonstrates how to use a fine-tuned Small Language Model to convert natural language into git commands.

**It will not execute any git commands!** Instead, it will just print them out for you:

```bash
> gitara "how do I stage README.md for commit"
git add README.md
```

## Installation

1. First, make sure you have prerequisites installed:
  - Ollama [https://ollama.com/download](https://ollama.com/download)
  - `uv` [https://docs.astral.sh/uv/getting-started/installation/](https://docs.astral.sh/uv/getting-started/installation/)
2. Pull [the fine-tuned model](https://huggingface.co/maciejgryka-dl/gitara_gguf) from 🤗 Hugging Face:
   ```bash
   ollama pull hf.co/maciejgryka-dl/gitara_gguf
   ```
3. Check out this project and install it locally
   ```bash
   git clone git@github.com:distil-labs/gitara.git
   cd gitara
   uv pip install -e .
   ```
4. Finally, run:
   ```bash
   > uv run gitara "create and check out a new branch feat-1"
   git switch -c feat-1
   ```

## Details
...
