# gitara: use a fine-tuned Small Language Model to convert natural language to git commands

![gitara](gitara.jpg)

This project demonstrates how to use a fine-tuned Small Language Model to convert natural language into git commands. It won't actually run any git commands for you, but it will show you the command to run, which should do what you want:

```bash
> gitara "how do I stage README.md for commit"
git add README.md
```

To use this, you need to make our [fine-tuned model](https://huggingface.co/maciejgryka-dl/gitara_gguf) available locally using [Ollama](https://ollama.readthedocs.io/en/quickstart/):

```bash
ollama pull hf.co/maciejgryka-dl/gitara_gguf
```

Then, install this project locally `uv pip install -e .` and run like

```bash
> gitara "create and check out a new branch feat-1"                                                                                               (main)
git switch -c feat-1
```
