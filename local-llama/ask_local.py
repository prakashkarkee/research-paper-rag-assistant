"""Free local version: always searches the papers, then answers with Llama 3.2.
No API key is needed. Ollama must be running.
Usage: python local-llama/ask_local.py   (works from any folder)
"""
import sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from openai import OpenAI

# Uses the same index as the original scripts, in the folder above this one.
INDEX_DIR = Path(__file__).resolve().parent.parent / "faiss_index"

print("Loading index...")
emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
vs = FAISS.load_local(str(INDEX_DIR), emb, allow_dangerous_deserialization=True)
llm = OpenAI(api_key="ollama", base_url="http://localhost:11434/v1")
print("Ready. Ask questions (Ctrl+C to exit).")
while True:
    try:
        q = input("\n> ").strip()
    except (EOFError, KeyboardInterrupt):
        break
    if not q:
        continue
    print("Thinking... (can take 30 seconds or more, please wait)", flush=True)
    docs = vs.similarity_search(q, k=8)
    ctx = "\n\n".join(f"[{d.metadata['source']} p.{d.metadata['page']}] {d.page_content}" for d in docs)
    r = llm.chat.completions.create(model="llama3.2:3b", temperature=0, messages=[
        {"role": "system", "content": "Answer briefly using ONLY the passages given. If they do not contain "
         "the answer, say so. Cite claims as (filename p.X)."},
        {"role": "user", "content": f"Passages:\n{ctx}\n\nQuestion: {q}"}])
    print(r.choices[0].message.content)
    print("\nPassages used:", ", ".join(f"{d.metadata['source']} p.{d.metadata['page']}" for d in docs))
