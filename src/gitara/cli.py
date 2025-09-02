import argparse
import json
import sys

from gitara.model_client import DistilLabsLLM
from gitara.renderer import render_git_command

MODEL = "hf.co/maciejgryka-dl/gitara_gguf"
PORT = 11434


def parse_tool_call(response: str) -> dict | None:
    try:
        tool_call = json.loads(response)
        if not isinstance(tool_call, dict):
            return None

        if "name" not in tool_call:
            return None

        if "arguments" in tool_call and isinstance(tool_call["arguments"], str):
            try:
                tool_call["arguments"] = json.loads(tool_call["arguments"])
            except json.JSONDecodeError:
                pass
        return tool_call

    except json.JSONDecodeError:
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Git Assistant - Convert natural language to git commands"
    )
    parser.add_argument(
        "query", type=str, help="Natural language query about git operation"
    )
    parser.add_argument(
        "--show-json", action="store_true", help="Also show tool call JSON"
    )

    args = parser.parse_args()

    try:
        client = DistilLabsLLM(model_name=MODEL, port=PORT)
        response = client.invoke(args.query)
        tool_call = parse_tool_call(response)

        if tool_call:
            if args.show_json:
                print(f"# Tool call: {response}")
            print(f"{render_git_command(tool_call)}")
            return
        print(f"Error: Could not parse tool call from '{response}'", file=sys.stderr)
        sys.exit(1)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
