"""Run an original script unchanged with OpenRouter, limiting each reply to
2,000 tokens so it fits a small credit balance.
Usage (from the RAG-example folder): python run_openrouter.py query-langchain.py
"""
import runpy, sys, warnings
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from openai.resources.chat.completions import Completions

_create = Completions.create
def create(self, *args, **kwargs):
    kwargs.setdefault("max_tokens", 2000)
    # query-langchain.py breaks if the Router picks two specialists at once,
    # so allow only one tool call when the tools are handoffs.
    tools = kwargs.get("tools") or []
    if tools and all(t["function"]["name"].startswith("transfer_to_") for t in tools):
        kwargs["parallel_tool_calls"] = False
    return _create(self, *args, **kwargs)
Completions.create = create

sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
