# How to execute the scripts (e.g., command line parameters)

Run all commands from this folder. Install the packages first:

```
pip install langchain langchain-community langchain-huggingface langchain-openai langchain-text-splitters langgraph langgraph-swarm faiss-cpu sentence-transformers pypdf python-dotenv openai
pip install git+https://github.com/openai/swarm.git
```

The second line is only needed for `query-swarm.py`. Do not use `pip install swarm`, which is a different package.

| Script | Command | Needs |
|---|---|---|
| Local chatbot | `python ask_local.py` | Ollama running, with `ollama pull llama3.2:3b` done once |
| Multi-agent chatbot (LangGraph) | `python run_openrouter.py query-langchain.py [--index_dir faiss_index]` | OpenRouter API key in `.env` |
| Multi-agent chatbot (Swarm) | `python run_openrouter.py query-swarm.py [--index_dir faiss_index]` | OpenRouter API key in `.env` |
| Rebuild the index | `python indexer.py [--pdf_dir pdf] [--index_dir faiss_index]` | PDFs in the `pdf` folder (it is empty in the zip) |

`run_openrouter.py` runs the original scripts unchanged, with two adjustments: it limits each reply to 2,000 tokens, so it works with a small OpenRouter balance, and it lets the Router choose only one specialist at a time (see the known bugs below). With enough credit, the scripts can also be run directly, for example `python query-swarm.py`.

The index in `faiss_index` is already built, so `indexer.py` is only needed to change the papers. Leave its `--chunk_size` (600) and `--chunk_overlap` (100) options at their defaults: the script does not convert typed values to numbers.

# File names

1. `2210.03629v3.pdf`: ReAct: Synergizing Reasoning and Acting in Language Models
2. `2504.08066v1.pdf`: The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search
3. `2510.08009v1.pdf`: Language Models Do Not Embed Numbers Continuously

# Questions

1. What is ReAct and how does it combine reasoning and acting?
2. Which benchmarks is ReAct evaluated on?
3. How does ReAct compare with chain-of-thought on hallucination?
4. What is The AI Scientist-v2 and how does it differ from The AI Scientist-v1?
5. How does The AI Scientist-v2 use agentic tree search in its experiments?
6. What happened when AI Scientist-v2 manuscripts were submitted to an ICLR workshop?
7. Do language models embed numbers continuously?
8. Which embedding models are tested for numerical embeddings?
9. How does decimal precision affect the numerical embeddings of language models?

# Answers

These are the exact answers from `ask_local.py` (Llama 3.2 3B, top 8 passages). Each "Check" note compares the answer with the text of the paper. Page numbers start at 0, so p.2 is the third page of the PDF.

1.

   > According to the passage (pdf/2210.03629v3.pdf p.2), ReAct is an idea that augments an agent's action space to include the space of language, allowing it to perform "thoughts" or "reasoning traces" that do not affect the external environment. These thoughts aim to compose useful information by reasoning over the current context and update the context to support future reasoning or acting. In other words, ReAct combines reasoning and acting by allowing the agent to generate verbal reasoning traces and actions in an interleaved manner, enabling dynamic reasoning to create, maintain, and adjust high-level plans for acting, while also interacting with the external environment to incorporate additional information into reasoning.

   **Check:** Correct.

2.

   > According to the passage, ReAct is evaluated on the following benchmarks:
   >
   > 1. ALFWorld (Table 3)
   > 2. Webshop (Table 4)
   >
   > Additionally, ReAct is also compared to other methods on HotpotQA and FEVER, but the passage does not explicitly state that these are separate benchmarks.

   **Check:** Partly wrong. The paper names four benchmarks: HotpotQA, FEVER, ALFWorld and WebShop.

3.

   > According to the passage (pdf/2210.03629v3.pdf p.5), ReAct has a lower false positive rate for hallucination compared to chain-of-thought (CoT), with 6% vs. 14% respectively. Additionally, hallucination is a major failure mode for CoT, making up 56% of its failures, whereas ReAct does not suffer from hallucination (0%).

   **Check:** The numbers are correct, but "does not suffer from hallucination" is too strong. The 0% covers only ReAct's failed answers; 6% of its successful answers still had hallucinated reasoning or facts. The figures come from a hand-labelled sample of 200 HotpotQA examples.

4.

   > The AI Scientist-v2 is an improved version of The AI Scientist-v1, which was a system that generated a complete scientific manuscript. The main differences between The AI Scientist-v1 and The AI Scientist-v2 are:
   >
   > * The AI Scientist-v2 adopts a more open-ended approach to research idea generation, allowing it to engage in more open-ended thinking about potential research directions, hypotheses, and experimental designs.
   > * The AI Scientist-v2 incorporates VLMs (Vision-Language Models) at two phases of the research workflow, providing immediate feedback on generated figures and ensuring the quality of visualizations.
   > * The AI Scientist-v2 introduces a structured agentic tree search and enhanced autonomy, allowing it to generate a single paper in a shorter time frame (usually several hours to 15 hours).
   > * The AI Scientist-v2 can perform the entire process autonomously, including hypothesis refinement, code generation, execution, analysis, visualization, and writing, without human editing.
   >
   > Overall, The AI Scientist-v2 is an improved version of The AI Scientist-v1, with enhanced autonomy, open-ended research idea generation, and improved visualization capabilities.

   **Check:** Incomplete. It misses a main difference: v2 no longer relies on human-written code templates, which v1 needed for each new topic. The 15-hour figure was not checked.

5.

   > According to the passage (pdf/2504.08066v1.pdf p.4), The AI Scientist-v2 uses agentic tree search in its experiments through an Experiment Progress Manager agent that coordinates four clearly defined stages of scientific experimentation:
   >
   > 1. Stage 1: Preliminary Investigation
   > 2. Stage 2: Hyperparameter Tuning
   > 3. Stage 3: Research Agenda Execution
   > 4. Stage 4: Ablation Studies
   >
   > At each iteration, the system selects several nodes from the existing tree to expand in parallel.

   **Check:** The four stages are correct, but the search itself is barely explained. Each node is an experiment script with its results. Nodes that fail to run, or whose plots fail the vision-model review, are marked buggy and can be debugged; working nodes are refined further.

6.

   > According to passage [pdf/2504.08066v1.pdf p.8], when AI Scientist-v2 manuscripts were submitted to an ICLR workshop, the organizers and ICLR leadership arranged that any accepted AI-generated manuscripts would be withdrawn after the review process.

   **Check:** Incomplete. Three manuscripts were submitted. One scored 6.33 out of 10 on average, above the workshop's acceptance threshold; the other two were not accepted. The withdrawal was agreed before submission.

7.

   > No, according to the passage (pdf/2510.08009v1.pdf p.0), language models do not embed numbers continuously.

   **Check:** Correct but very short. The paper finds that numbers can be reconstructed well from the embeddings (R² ≥ 0.95), but the principal components explain only a small share of the variation, so the space is noisy and not continuous.

8.

   > The passage does not explicitly state which embedding models are tested for numerical embeddings. However, it does mention that the study considers "many areas where embedding models are used, in-particular where high numerical precision, large magnitudes or mixed-sign values are common." (Introduction p.5)

   **Check:** Wrong: the paper does say. It tests Google's gemini-embedding-001, OpenAI's text-embedding-3 models and text-embedding-ada-002, and the Voyage AI 3.5 series (default, lite and large). The search did not give the model a clear enough passage.

9.

   > According to the passage (pdf/2510.08009v1.pdf p.4), as the precision (b) increases, most models maintain a correlation (corr(X, X′)≥0.95) indicating that the original samples can be well-constructed from the embedding space even at very high precisions. However, introducing mixed-sign decimals degrades performance for all models, most notably for condensed models. OpenAI models, in particular, degrade in performance far more with decimal precision when negative decimals are included.

   **Check:** Partly checked. The abstract confirms that both linear reconstruction and explained variance get worse as decimal precision increases, which the answer plays down. The details about mixed-sign decimals and OpenAI models were not checked.

# Any additional comments (optional)

- The answers come from `ask_local.py`, a simplified version that always searches the papers and then answers. It does not use the Router or the four specialist agents.
- Known bugs in `query-langchain.py`:
  - If the Router picks two specialists at once, the API rejects the next request (error 400, "No tool output found for function call"). `run_openrouter.py` avoids this.
  - Line 146 can crash with `KeyError: 'active_agent'`, probably when the Router does not pick a specialist. This was seen with Llama 3.2 3B. Using `result.get('active_agent', 'Router')` should prevent it (not tested).
- With Llama 3.2 3B in place of GPT-4.1 mini, the multi-agent scripts did not work properly: the LangGraph version answered without searching the papers and the Swarm version crashed.
- The search usually found the right paper. Most mistakes in the nine answers came from the small model leaving out or misreading details.

## Tracking changes with Git

Git keeps a history of changes to your code. This project has Git initialized, and its code and README are staged for the first commit.

Check which files are staged or changed:

```
git status
```

Save the current staged files as the first version:

```
git commit -m "Initial project version"
```

After editing files, stage and save a new version:

```
git add README.md indexer.py
git commit -m "Describe your change"
```

`.env` is intentionally excluded because it can contain API keys. The generated `faiss_index` folder and Python cache/virtual-environment files are also excluded.

## Multi-agent scripts with GPT-4.1 mini

Both scripts were tested through `run_openrouter.py` with two questions each. The nine answers above were not repeated with this model.

| Script | Question | Specialist chosen | Result |
|---|---|---|---|
| LangGraph | Which benchmarks is ReAct evaluated on, and what were the main results? | Results Extractor | Named all four benchmarks. The WebShop scores (66.6, success rate 40.0) and the ALFWorld success rate (71%) match the paper. It gave no HotpotQA or FEVER scores. |
| LangGraph | What are the main limitations of The AI Scientist-v2? | Skeptical Reviewer | Detailed, but two of its five points are mostly about the older v1. It missed the inaccurate citations that the paper reports. |
| Swarm | Which benchmarks is ReAct evaluated on, and what were the main results? | Results Extractor | Named only HotpotQA and FEVER, and missed ALFWorld and WebShop. |
| Swarm | Which embedding models are tested for numerical embeddings? | Methods Analyst | Said the names were not in the retrieved text, although the paper lists them. |

GPT-4.1 mini searched the papers and gave fuller answers than Llama 3.2 3B, but it still missed details.
