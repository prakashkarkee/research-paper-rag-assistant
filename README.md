# How to execute the scripts (e.g., command line parameters)

Run all commands from this folder. Install the packages first:

```
pip install langchain langchain-community langchain-huggingface langchain-openai langchain-text-splitters langgraph langgraph-swarm faiss-cpu sentence-transformers pypdf python-dotenv openai
pip install git+https://github.com/openai/swarm.git
```

The second line is only needed for `query-swarm.py`. Do not use `pip install swarm`, which is a different package.

| Script | Command | Needs |
|---|---|---|
| Multi-agent chatbot (LangGraph) | `python run_openrouter.py query-langchain.py [--index_dir faiss_index]` | OpenRouter API key in `.env` |
| Multi-agent chatbot (Swarm) | `python run_openrouter.py query-swarm.py [--index_dir faiss_index]` | OpenRouter API key in `.env` |
| Rebuild the index | `python indexer.py [--pdf_dir pdf] [--index_dir faiss_index]` | PDFs in the `pdf` folder (it is empty in the zip) |

`run_openrouter.py` runs the original scripts unchanged, with two adjustments: it limits each reply to 2,000 tokens, so it works with a small OpenRouter balance, and it lets the Router choose only one specialist at a time (see the known bugs below). With enough credit, the scripts can also be run directly, for example `python query-swarm.py`.

To run without an API key, see the appendix on Llama 3.2.

The chatbots need the `faiss_index` folder. The project zip includes it already built, so `indexer.py` is only needed to change the papers. The Git repository does not include it: after cloning, put the three PDFs listed below in a `pdf` folder and run `indexer.py` first. Leave its `--chunk_size` (600) and `--chunk_overlap` (100) options at their defaults: the script does not convert typed values to numbers.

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

These are the exact answers from `query-langchain.py` with GPT-4.1 mini, run through `run_openrouter.py`. The name in brackets is the specialist the Router chose. Each "Check" note compares the answer with the text of the paper. Page numbers start at 0, so p.2 is the third page of the PDF.

1. **[General Synthesizer]**

   > ReAct is a method that integrates reasoning and acting by augmenting an agent's action space to include both traditional actions and language-based thoughts or reasoning traces. In the ReAct framework, a reasoning trace is a type of action that does not impact the external environment but serves to process information and update the agent's context to support future reasoning or actions. This language-based action space allows the agent to interleave reasoning steps (thoughts) with acting steps, thereby enabling it to break down tasks, plan, and maintain awareness of the environment state more effectively.
   >
   > The core idea is that reasoning traces help compose useful information and create action plans that guide subsequent physical actions, making the problem-solving process more grounded, factual, and interpretable. This interleaving also supports human oversight, as humans can inspect the agent's reasoning and even edit its thoughts on the fly to steer behavior, facilitating collaborative problem solving.
   >
   > ReAct's approach contrasts with pure Chain-of-Thought (CoT) reasoning, which, while often more accurate in reasoning structure, can generate hallucinated facts. ReAct trades off some reasoning flexibility for more grounded and trustworthy problem solving thanks to its integration with external knowledge bases and its acting component.
   >
   > Empirically, ReAct improves over acting-only methods (referred to as Act) by better identifying relevant subgoals and products in task environments, resulting in higher success rates. For instance, ReAct achieved a 14% success compared to 6% from previous methods in some evaluations by effectively interleaving reasoning and acting. However, it can suffer from reasoning errors such as repetitive thoughts and actions.
   >
   > In sum, ReAct combines reasoning and acting by letting the agent alternate between "thought" actions (reasoning to update context) and "physical" actions (interacting with the environment), resulting in a structured, interpretable, and effective decision-making framework (from the paper "ReAct: Synergizing Reasoning and Acting in Language Models" especially pp. 2-5, 7, 27).
   >
   > References:
   > - (pdf/2210.03629v3.pdf pp. 2-5, 7, 27)

   **Check:** The main explanation is correct, but one claim is wrong: ReAct did not have "a 14% success compared to 6%". Those numbers are hallucination rates in successful answers: 14% for chain-of-thought and 6% for ReAct.

2. **[Results Extractor]**

   > ReAct is evaluated on the following benchmarks:
   >
   > - HotpotQA (pdf/2210.03629v3.pdf p.4, p.5, p.13)
   > - FEVER (pdf/2210.03629v3.pdf p.4, p.5)
   > - ALFWorld (pdf/2210.03629v3.pdf p.7)
   > - Webshop (pdf/2210.03629v3.pdf p.7)
   >
   > These four benchmarks cover knowledge-intensive reasoning tasks (HotpotQA, FEVER) as well as interactive decision-making environments (ALFWorld, Webshop).

   **Check:** Correct. All four benchmarks are named.

3. **[General Synthesizer]**

   > The ReAct approach compared to chain-of-thought (CoT) significantly reduces hallucination in reasoning processes. A study that analyzed 50 success and failure examples each from ReAct and CoT trajectories found that hallucination was a major problem in CoT, occurring as a false positive hallucinated reasoning trace or fact 14% of the time in successes and making up 56% of failure modes. In contrast, ReAct only had a 6% hallucination rate in success examples and 0% in failure cases involving hallucinated facts or reasoning traces. This shows ReAct produces more factual and grounded problem-solving behavior than CoT, which while more accurate in reasoning structure, suffers from hallucinated facts or thoughts (p.4-5).
   >
   > ReAct achieves this by augmenting the agent's action space to include language-based "thoughts," which serve as reasoning traces that do not directly manipulate the environment but update the context to guide future reasoning or actions. This allows flexible reasoning that can decompose tasks and incorporate external information interactively, thus reducing hallucination and error propagation seen in static CoT reasoning that relies only on internal model representations (p.2, p.0).
   >
   > Though ReAct still faces reasoning errors such as repetitive or stuck reasoning loops and errors from uninformative search results, its grounding and interaction with external knowledge sources make it more reliable and interpretable. In interactive benchmarks like ALFWorld, ReAct notably outperforms several baselines by large margins, showing its advantage in complex environments where hallucination and reasoning errors can derail task completion (p.14, p.0, p.5).
   >
   > In summary, compared to chain-of-thought, ReAct's hybrid approach of alternating reasoning thoughts and actions grounded in external feedback leads to substantially less hallucination and more factual, grounded task-solving behavior (p.4-5).

   **Check:** Correct. The numbers match the paper (6% vs. 14% in successful answers, 0% vs. 56% in failed ones).

4. **[General Synthesizer]**

   > The AI Scientist-v2 is an advanced automated scientific discovery framework designed to autonomously generate scientific code, run experiments, analyze results, and produce full scientific manuscripts. It builds upon and improves significantly over its predecessor, The AI Scientist-v1.
   >
   > Key differences and improvements of The AI Scientist-v2 over The AI Scientist-v1 are:
   >
   > 1. **Autonomy and Code Generation**: The AI Scientist-v1 heavily relied on human-authored code templates, requiring manual efforts to create new templates for each scientific topic area. This limited its autonomy and out-of-the-box deployability. In contrast, The AI Scientist-v2 eliminates dependency on such human-provided templates. It uses agentic tree search to autonomously generate the entire codebase, greatly enhancing its flexibility and autonomous operation (p.0-2).
   >
   > 2. **Exploration Depth and Parallel Execution**: The AI Scientist-v1 followed a strictly linear hypothesis-testing routine, which limited the depth of scientific exploration. The AI Scientist-v2 enables parallel execution of experiments, allowing more profound and broader scientific exploration and hypothesis validation (p.1).
   >
   > 3. **Integration of Visual Language Model (VLM) Feedback**: The AI Scientist-v2 incorporates VLM feedback during experiments and manuscript review, offering improved evaluation and refinement capabilities, which The AI Scientist-v1 did not possess (p.1).
   >
   > 4. **Formal Peer Review and Evaluation**: The outputs of The AI Scientist-v2 have been evaluated through formal peer review at workshops, marking a progression towards scientific rigor, unlike The AI Scientist-v1 whose results were not submitted (p.1).
   >
   > 5. **Workflow and Experimentation Stages**: The AI Scientist-v2 divides scientific experimentation into multiple agent-coordinated stages such as preliminary investigation, hyperparameter tuning, and further refinements, facilitating a more structured and in-depth scientific discovery process (p.4).
   >
   > In summary, The AI Scientist-v2 represents a more autonomous, flexible, and scientifically capable system compared to The AI Scientist-v1, achieved primarily through autonomous code generation, parallel experiments, use of visual feedback, and formal peer evaluation (p.0-4).

   **Check:** Correct on the main differences: no human-written templates, tree search instead of a linear process, parallel experiments, vision-model feedback and evaluation by peer review.

5. **[Methods Analyst]**

   > Here is how The AI Scientist-v2 uses agentic tree search in its experiments:
   >
   > Data:
   > - While specific dataset details are not highlighted in the excerpts, the system generates and runs code experiments producing statistics like means and standard deviations of results, indicating experimental data are generated or collected through the automated experiments.
   >
   > Model:
   > - The AI Scientist-v2 uses language models (LLMs) and vision-language models (VLMs). Specifically, Claude 3.5 Sonnet (v2) is used for code generation with parameters like 8192 max tokens and temperature 0.5.
   > - Integration of LLM and VLM feedback on script execution and visualizations contributes to the agentic tree search process.
   >
   > Training:
   > - The system coordinates four stages of scientific experimentation through an Experiment Progress Manager (agent):
   >   - Stage 1: Preliminary Investigation - establishing initial feasibility with a minimal prototype.
   >   - Stage 2: Hyperparameter Tuning - refining implementation by optimizing hyperparameters like learning rate, epochs.
   >   - Stage 3: Research Agenda Execution.
   >   - Stage 4: Ablation Studies.
   > - At each iteration, several nodes in the experimental tree are selected and expanded in parallel to explore different experiment directions.
   > - Unlike the linear approach in AI Scientist-v1, AI Scientist-v2 employs a flexible, exploratory tree search (agentic tree search) to autonomously generate and refine experiment code.
   > - The system manages nodes classified as non-buggy, buggy, hyperparameter, ablation, replication, aggregation, best nodes, and performs refinement or debugging accordingly.
   > - The process captures metadata for each experiment run including high-level plan, error traces, runtime, performance, LLM and VLM feedback, figure file paths, and node status.
   >
   > Evaluation:
   > - Experiment nodes are evaluated based on execution success (buggy or non-buggy), performance metrics recorded during runtime, and feedback from LLM and VLM on experiment code and visualizations.
   > - The workflow supports parallel multi-node expansion, allowing the system to explore multiple experiment ideas concurrently.
   > - Statistical reporting on results includes mean and standard deviation metrics.
   >
   > In summary, The AI Scientist-v2 employs agentic tree search by maintaining a structured experimental tree where each node represents an experiment with code generated and refined autonomously using LLMs. The tree search progresses through multiple defined scientific stages, with parallel expansion of nodes to explore and optimize experiment directions. The system integrates automated feedback loops from language and vision models to guide this search. This enables flexible, exploratory and automated scientific discovery beyond traditional linear experiment workflows (pdf/2504.08066v1.pdf pp.4-6, 20).

   **Check:** Correct on the four stages, parallel expansion, and buggy and non-buggy nodes. The Data/Model/Training/Evaluation headings come from the Methods Analyst's instructions and do not fit this question well.

6. **[General Synthesizer]**

   > When AI Scientist-v2 submitted three manuscripts to an ICLR 2025 workshop titled "I Can't Believe It's Not Better" (ICBINB), one of the manuscripts achieved a sufficiently high average reviewer score (6.33 out of 10) to surpass the workshop's acceptance threshold, while the other two did not meet the acceptance criteria. This resulted in one AI-generated manuscript being accepted at the workshop level, which generally has higher acceptance rates (60-80%) compared to main conference tracks (20-30%).
   >
   > However, prior to the workshop, the authors arranged with the workshop organizers and ICLR leadership that any accepted AI-generated manuscripts would be withdrawn after the review process. This was done to avoid prematurely setting a precedent for purely AI-generated research entering the official scientific record without broader community consensus. Reviewers were informed about the experiment only after peer review, and the accepted paper did not appear on the public OpenReview forum.
   >
   > The submission and evaluation happened with full institutional review board (IRB) approval and transparent coordination with ICLR leadership and workshop organizers. This experiment aimed to rigorously evaluate the quality of AI-generated research by subjecting it to the same peer-review processes as human work. The authors also open-sourced the codebase and experiment data for community exploration.
   >
   > The authors note the system's current limitations: AI Scientist-v2 does not yet consistently reach the standards required for top-tier conference publications, nor even consistently for workshops. The accepted manuscript was considered exploratory and preliminary work among top 45% of workshop papers, but the AI system still struggles with genuinely novel, high-impact scientific inquiry aspects (2504.08066v1.pdf, pp.1, 7-8, 12-13).
   >
   > In summary, the AI Scientist-v2's submissions were peer-reviewed in a controlled experiment at the ICLR workshop, leading to one accepted paper that was then voluntarily withdrawn to foster responsible, open discussion on AI-generated science in the community.

   **Check:** Correct. One manuscript scored 6.33 out of 10, above the acceptance threshold, and was withdrawn as agreed. The answer says reviewers were told only after the review. The paper says this too, but it also says they were told beforehand that some submissions might be AI-generated.

7. **[Methods Analyst]**

   > The paper "Language Models Do Not Embed Numbers Continuously" investigates whether language models embed numbers in a continuous manner in their embedding space.
   >
   > Key findings relevant to your question are:
   >
   > - Although language model embeddings can be used to reconstruct the original numeric values with high fidelity (R² ≥ 0.95), indicating that the numeric information is preserved, the embeddings do not represent numbers as continuous values.
   > - Principal component analysis shows that principal components explain only a small portion of the variation in the embeddings.
   > - The first principal component correlates meaningfully with input numerical precision, suggesting the ordinal structure of numbers is somewhat captured.
   > - However, considerable noise and non-continuity are introduced in the embedding space, indicating that models do not create a smooth continuous numeric representation.
   > - The study examined models from three major providers (OpenAI, Google Gemini, Voyage AI) to draw these conclusions.
   >
   > Thus, the evidence indicates language models do not embed numbers continuously, despite preserving some numerical relationships and enabling approximate reconstruction (filename pdf/2510.08009v1.pdf, p.0-1, 5-6).
   >
   > Summary:
   > - Numeric embeddings are not continuous.
   > - Some ordinal and precision-related structure is present.
   > - Noise and non-linearities disrupt continuity.
   >
   > No detailed experimental setup, model architecture, or training protocol is described in the accessible parts for methodology extraction. The focus is on the analysis of pretrained model embeddings.

   **Check:** Correct. It gives both sides: values can be reconstructed well (R² ≥ 0.95), but the principal components explain only a small part of the variation.

8. **[Results Extractor]**

   > The embedding models tested for numerical embeddings include:
   >
   > - [2510.08009v1.pdf] Large Language Models (LLMs) specifically targeted at embedding applications, though the exact model names are not listed in the extracted context (p. 2).
   > - The paper analyzes the quality of embeddings by measuring linear reconstruction and PCA-based metrics, using datasets of scalars with varying decimal precision and sign (mixed sign decimals and integers) (p. 2,5).
   > - Numerical information preservation in the embedding space is studied, showing that the first principal component tends to correlate with magnitude across most models tested, despite noise and extraneous variation (p. 5,6).
   > - Another paper (2504.08066v1.pdf) discusses embedding dimension sizes (16, 32, 64, 128) affecting model accuracy and capacity, but does not specify the exact embedding models by name (p. 36).
   >
   > No explicit list of specific embedding model names (like BERT, GPT, etc.) was found in the retrieved text regarding numerical embeddings. The focus is more on evaluating embedding quality and properties across generic LLM embeddings for numeric data.
   >
   > Thus, the tested embedding models are described as LLM-based embeddings targeted at numeric data scenarios, assessed via newly proposed numerical embedding metrics on controlled numerical datasets (decimals and integers) (2510.08009v1.pdf p.2,5-6). Embedding dimension impact was also tested on performance (2504.08066v1.pdf p.36).

   **Check:** Wrong: the paper does name them. It tests Google's gemini-embedding-001, OpenAI's text-embedding-3 models and text-embedding-ada-002, and the Voyage AI 3.5 series (default, lite and large). The answer also brings in embedding sizes from a different paper, which are not relevant.

9. **[Methods Analyst]**

   > Here is the extracted methodology related to the effect of decimal precision on numerical embeddings of language models from the paper titled "Language Models Do Not Embed Numbers Continuously":
   >
   > ### Data
   > - The experiments consider real scalar numbers \( x \in \mathbb{R} \).
   > - Numerical inputs include different cases such as positive decimals, mixed sign decimals, and mixed sign integers.
   > - The dataset involves scalar numbers \( x \) with specified numbers of integer and decimal places.
   >
   > ### Model
   > - The analysis considers embedding models, i.e., language models that output embeddings \( \hat{x} \in \mathbb{R}^d \) where \( d \) is the embedding dimensionality.
   > - The embedding models are pretrained on diverse text corpora, which introduces numerical noise.
   > - The embeddings include both components correlating with numerical value as well as spurious components unrelated to number content.
   >
   > ### Training
   > - There is no explicit mention of training setup in the extracted sections, likely because the study analyzes pretrained language models without retraining.
   > - The paper discusses the fidelity and degradation of numerical understanding with increasing decimal precision.
   >
   > ### Evaluation
   > - The evaluation involves quantifying how well embeddings capture the ordinal, one-dimensional nature of scalar values.
   > - Metrics such as explained variance and principal component analysis are used to assess numerical embedding quality.
   > - The study finds that increasing decimal precision degrades embedding quality, introducing noise and extraneous variation.
   > - The sign of numbers substantially impacts embedding quality.
   > - Practical implication: rounding numbers to fewer decimal places may improve performance in downstream numerical reasoning or similarity tasks.
   >
   > ### Summary of Effects
   > - Numerical understanding degrades significantly as decimal precision increases.
   > - Embedding spaces include both numerical information and noise/artifacts.
   > - There is a fundamental trade-off between preserving numerical information and introducing extraneous variation in embeddings.
   >
   > These insights indicate decimal precision negatively affects numerical embeddings by increasing noise and reducing the faithful representation of numerical magnitude in the embedding space (2510.08009v1.pdf pp. 0-6).
   >
   > If you want, I can provide more detailed excerpts on the exact experimental setup or model architectures if needed.

   **Check:** Correct that quality drops as decimal precision increases, that the sign of the number matters, and that the paper suggests rounding. It gives no figures.

# Any additional comments (optional)

- Of the nine answers, seven are correct, answer 1 contains one wrong claim, and answer 8 is wrong.
- The Router's choices were not always the best fit. Question 7 asks for a finding but went to the Methods Analyst, and question 8 asks about the setup but went to the Results Extractor.
- Known bugs in `query-langchain.py`:
  - If the Router picks two specialists at once, the API rejects the next request (error 400, "No tool output found for function call"). `run_openrouter.py` avoids this.
  - Line 146 can crash with `KeyError: 'active_agent'`, probably when the Router does not pick a specialist. This was seen with Llama 3.2 3B. Using `result.get('active_agent', 'Router')` should prevent it (not tested).
- `query-swarm.py` was tested with two questions and runs, but its answers were weaker. It named only two of ReAct's four benchmarks, and it also missed the embedding model names (question 8).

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

# Appendix: Running locally with Llama 3.2

The `local-llama` folder has a version that runs on your own computer with Ollama. It is free, needs no API key, and does not send your questions to an online AI service.

## How to run it

1. Install Ollama from https://ollama.com and start it.
2. Download the model once (about 2 GB):

   ```
   ollama pull llama3.2:3b
   ```

3. Install the packages and start the chatbot:

   ```
   pip install -r local-llama/requirements.txt
   python local-llama/ask_local.py
   ```

4. Wait for `Ready. Ask questions`, then type a question. An answer can take 30 seconds or more. Press Ctrl+C to quit.

It uses the `faiss_index` folder of this project, so keep `local-llama` inside the project folder. The first run also downloads the embedding model.

## How it differs from the original scripts

| | Original scripts | `local-llama/ask_local.py` |
|---|---|---|
| Model | GPT-4.1 mini through OpenRouter | Llama 3.2 3B through Ollama |
| Cost | Uses OpenRouter credit | Free |
| Agents | Router and four specialists | None, one model |
| Searching the papers | The model decides when to search | Always searches first |

The simpler design is needed because Llama 3.2 3B did not work properly in the original scripts: the LangGraph version answered without searching the papers, and the Swarm version crashed.

## Comparison on the nine questions

| # | GPT-4.1 mini | Llama 3.2 3B |
|---|---|---|
| 1 | One wrong claim | Correct |
| 2 | Correct | Partly wrong |
| 3 | Correct | One claim too strong |
| 4 | Correct | Incomplete |
| 5 | Correct | Incomplete |
| 6 | Correct | Incomplete |
| 7 | Correct | Correct but very short |
| 8 | Wrong | Wrong |
| 9 | Correct | Mostly correct |

GPT-4.1 mini was more complete and more accurate overall. The two versions also differ in design, so this does not compare the models alone.

## Answers from Llama 3.2 3B

These are the exact answers from the local chatbot to the same nine questions.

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

   **Check:** Incomplete. It misses a main difference: v2 no longer relies on human-written code templates, which v1 needed for each new topic. The 15-hour figure is the paper's own maximum run time, but the paper does not say this is faster than v1.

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

   **Check:** Mostly correct: the details about mixed-sign decimals and OpenAI models match the paper. It plays down the main point, which is that performance gets worse for all models as decimal precision increases.
