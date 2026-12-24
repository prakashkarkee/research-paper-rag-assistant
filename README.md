# Research Paper RAG Assistant
This project is a multi-agent RAG system that answers questions about three research papers. A Router agent sends each question to a specialist agent, which searches the papers and answers with page references. I compared two frameworks, LangGraph and Swarm, and also a simpler local version with Llama 3.2. I will upload the 3 pdf files which are published article research paper.

# How to execute the scripts (e.g., command line parameters)

These steps are for Windows PowerShell. On macOS or Linux, use `venv/bin/python` instead of `.\venv\Scripts\python`, and `/` instead of `\` in paths.

## 1. Install the tools

- **Python 3**: https://www.python.org/downloads/ (tested with Python 3.13)
- **Git**: https://git-scm.com/downloads (also needed to install the Swarm package)
- **Ollama**: https://ollama.com (only for the local Llama 3.2 version)

## 2. Get the project

```powershell
git clone https://github.com/prakashkarkee/research-paper-rag-assistant.git
cd research-paper-rag-assistant
```

If you have the project as a zip, unpack it and open PowerShell in the folder that contains `README.md`. Run all the commands below from that folder.

## 3. Create an environment and install the packages

```powershell
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
```

This creates a `venv` folder that keeps the packages separate from the rest of your computer. The installation can take several minutes. One `venv` and one `requirements.txt` cover all three versions (LangGraph, Swarm and local Llama), so do this only once.

**Always start the scripts with `.\venv\Scripts\python`, not just `python`.** Plain `python` uses the computer's main Python, which may not have the packages. If your `venv` folder is somewhere else, change the path to match. For example, if it is two folders up, use `..\..\venv\Scripts\python`.

## 4. Prepare the paper index

The chatbots need the `faiss_index` folder. The project zip includes it, but the Git repository does not. If it is missing:

1. Create a folder named `pdf`.
2. Download the three papers into it, using the file names listed under "File names" below.
3. Build the index:

   ```powershell
   .\venv\Scripts\python indexer.py
   ```

Leave the `--chunk_size` (600) and `--chunk_overlap` (100) options at their defaults: the script does not convert typed values to numbers.

## 5. Add an OpenRouter API key

This is only needed for the LangGraph and Swarm versions. Create a key at https://openrouter.ai/keys, then create a file named `.env` in the project folder with this line:

```
OPENROUTER_API_KEY=your-key-here
```

The LangGraph and Swarm versions share this one file. The local version does not use it. Replace `your-key-here` with your key. Never share or commit this file.

## 6. Run a chatbot

| Version | Command | Needs |
|---|---|---|
| LangGraph, GPT-4.1 mini | `.\venv\Scripts\python run_openrouter.py query-langchain.py` | API key in `.env` |
| Swarm, GPT-4.1 mini | `.\venv\Scripts\python run_openrouter.py query-swarm.py` | API key in `.env` |
| Local Llama 3.2 | `.\venv\Scripts\python local-llama\ask_local.py` | Ollama running (see the appendix) |

Wait for `Ready. Ask questions`, then type a question after the `>` and press Enter. Press Ctrl+C to quit. The first run also downloads the embedding model (about 420 MB).

`run_openrouter.py` runs the original scripts unchanged, with two adjustments: it limits each reply to 2,000 tokens, so it works with a small OpenRouter balance, and it lets the LangGraph Router choose only one specialist at a time (see the known bugs below). With enough credit, the scripts can also be run directly, for example `.\venv\Scripts\python query-swarm.py`.

The two OpenRouter scripts also accept `--index_dir` to use a different index folder. `indexer.py` accepts `--pdf_dir` and `--index_dir`.

## Common problems

| Message | What to do |
|---|---|
| `.\venv\Scripts\python` is not recognized | You are in the wrong folder, or step 3 was not done. Go to the folder that contains `README.md`. |
| `ModuleNotFoundError` | Start the script with `.\venv\Scripts\python`, not `python`. |
| `The filename or extension is too long` | Windows cannot load packages from a very long folder path. Move the project to a short path such as `C:\projects\rag`, delete `venv`, and repeat step 3. |
| `OPENROUTER_API_KEY is not set` | Do step 5. |
| Error 402 (more credits) | Use `run_openrouter.py`, or add credit at OpenRouter. |
| Connection error in the local version | Start the Ollama app. |

# File names

1. `2210.03629v3.pdf`: ReAct: Synergizing Reasoning and Acting in Language Models (https://arxiv.org/pdf/2210.03629v3)
2. `2504.08066v1.pdf`: The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search (https://arxiv.org/pdf/2504.08066v1)
3. `2510.08009v1.pdf`: Language Models Do Not Embed Numbers Continuously (https://arxiv.org/pdf/2510.08009v1)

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

Both multi-agent versions answered all nine questions with GPT-4.1 mini, run through `run_openrouter.py`. The answers are copied exactly. The name in brackets is the specialist the Router chose. Each "Check" note compares the answer with the text of the paper. Page numbers start at 0, so p.2 is the third page of the PDF.

## LangGraph version (`query-langchain.py`)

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

## Swarm version (`query-swarm.py`)

1. **[General Synthesizer]**

   > ReAct is a framework designed to combine reasoning and acting in a sequential decision-making process. It augments an agent's action space to include both physical actions and language-based thoughts or reasoning traces. This expanded action space allows the agent to interleave reasoning steps (thoughts) with acting steps in a cohesive manner.
   >
   > Specifically, ReAct treats reasoning as language-based actions that do not alter the external environment but instead generate useful information to support future actions. Each thought updates the agent's context by adding the new reasoning step, helping decompose task goals, create action plans, and track the environment state. This approach enables the agent to alternate between thinking about the problem and taking actions based on those thoughts.
   >
   > ReAct has shown several benefits:
   > - It leads to problem-solving trajectories that are more grounded and fact-driven, improving trustworthiness by leveraging external knowledge sources.
   > - It allows humans to inspect and edit the reasoning steps ("thought edits"), enabling human-aligned and controllable AI behavior that can be corrected on the fly.
   > - It contains mechanisms to handle reasoning errors, such as repetitive loops in thought generation.
   > - It achieves better performance compared to prior purely acting methods by effectively bridging reasoning and action, for example, improving success rates on tasks like Webshop by 10%.
   >
   > However, the structural constraint of interleaving reasoning and acting can reduce flexibility and increase some reasoning errors compared to other methods solely focused on reasoning. Also, successful knowledge retrieval is critical for effective reasoning in ReAct.
   >
   > Overall, ReAct represents a hybrid approach where reasoning (generating language thoughts) and acting (taking environment-affecting actions) are combined in a unified framework to support more grounded, interpretable, and controllable agent behavior (source: 2210.03629v3.pdf pp. 2-5, 7, 13-14).

   **Check:** Correct. The 10% improvement on WebShop is the paper's figure for ReAct against imitation and reinforcement learning methods.

2. **[Methods Analyst]**

   > ReAct is evaluated on the following benchmarks:
   >
   > 1. HotpotQA - A multi-hop question answering benchmark used to test knowledge-intensive reasoning tasks.
   > 2. FEVER - A fact verification benchmark.
   > 3. ALFWorld - An interactive environment benchmark.
   > 4. Webshop - Another interactive environment benchmark involving human-annotated trajectories and imitation + reinforcement learning.
   >
   > In these evaluations, ReAct shows improved performance over baselines like CoT (Chain-of-Thought prompting) and Act (an acting-only prompt). For example, on ALFWorld, ReAct achieves an average success rate of 71%. On Webshop, ReAct outperforms previous methods, with a success rate of 40.0 compared to 30.1 for Act (p.4,7 pdf/2210.03629v3.pdf).
   >
   > Additionally, combinations of ReAct with CoT-SC (Self-consistency Chain-of-Thought) methods are tested on HotpotQA and FEVER, showing that hybrid prompting methods leveraging ReAct lead to better performance than CoT-SC alone (p.4-5 pdf/2210.03629v3.pdf).

   **Check:** Correct. All four benchmarks are named, and the ALFWorld (71%) and WebShop (40.0 vs. 30.1) success rates match the paper.

3. **[General Synthesizer]**

   > ReAct and chain-of-thought (CoT) reasoning differ notably in how they handle hallucination during reasoning tasks.
   >
   > ReAct augments the agent's action space to interleave language thoughts with actions that interact with an external environment or knowledge base. This interaction provides grounding for the reasoning process and enables the agent to update its beliefs based on external feedback, aiming to overcome hallucination and error propagation issues that CoT faces. CoT, in contrast, relies solely on internal reasoning chains without external grounding, making it more vulnerable to hallucinated facts or reasoning.
   >
   > Empirical analysis on the HotpotQA dataset shows that hallucination is a much larger problem for chain-of-thought: hallucinated reasoning traces or facts accounted for 14% false positives in CoT's successes and a major 56% failure mode. By comparison, ReAct had only 6% hallucination-related false positives and no hallucination failure cases. ReAct's failures were more often due to reasoning errors or non-informative search results rather than hallucination. However, ReAct can suffer from repetitive reasoning loops and depends heavily on retrieving informative external knowledge (p.2, p.5).
   >
   > An example in ALFWorld demonstrates how ReAct's hallucinating thought caused failure, which could be corrected by human intervention, illustrating the interpretability advantage and residual hallucination challenge in ReAct (p.14).
   >
   > In summary, ReAct substantially reduces hallucination compared to chain-of-thought reasoning by grounding thoughts in interactive external knowledge access and observations, but it still faces some challenges such as reasoning loops and search quality dependency. Chain-of-thought is more prone to hallucinated facts and error propagation due to lack of external grounding (p.0, p.2, p.5, p.14).
   >
   > Reference: "ReAct: Synergizing Reasoning and Acting in Language Models" (pdf/2210.03629v3.pdf)

   **Check:** Correct. The numbers match the paper, and it also mentions a failed ALFWorld example caused by a hallucinated thought.

4. **[General Synthesizer]**

   > The AI Scientist-v2 is a significantly improved version of The AI Scientist-v1 with several key advancements that enhance its autonomy and scientific discovery capabilities. The major differences and improvements are:
   >
   > 1. Autonomy and Template Dependency:
   > - The AI Scientist-v1 heavily relied on human-authored code templates that required manual effort to create for each new research topic, which limited its autonomy and out-of-the-box deployability.
   > - The AI Scientist-v2 entirely eliminates this dependency on human-provided code templates. This makes it much more autonomous and capable of operating without human intervention for code generation (p.0, 2).
   >
   > 2. Research Idea Generation:
   > - The AI Scientist-v1 proposed research ideas mostly as incremental modifications or extensions based on an existing codebase.
   > - The AI Scientist-v2 adopts a higher-level, more open-ended approach to idea generation, akin to how a human researcher formulates new hypotheses and experimental designs. It integrates literature review tools to assess novelty and relevance while generating ideas, thus grounding its research in the existing scientific context from the start (p.3).
   >
   > 3. Experimentation Approach:
   > - The AI Scientist-v1 followed a strictly linear and shallow experimentation process, preventing deeper exploration of scientific hypotheses.
   > - The AI Scientist-v2 introduced a structured agentic tree search, which allows parallel execution of experiments and a more thorough exploration of the research space (p.0, 3).
   >
   > 4. Use of Visual Language Models (VLM):
   > - The AI Scientist-v2 incorporates enhanced VLM integration to provide experimental feedback and assist manuscript review, a feature absent in the v1 version (p.1).
   >
   > 5. Scientific Manuscript Production and Evaluation:
   > - The AI Scientist-v1 was capable of generating code, running experiments, visualizing outcomes, and producing manuscripts, but results were not submitted for peer review.
   > - The AI Scientist-v2 produces manuscripts evaluated through formal peer review, achieving workshop-level acceptance though it does not yet consistently meet top-tier conference standards (p.12).
   >
   > In summary, The AI Scientist-v2 advances autonomy, idea generation sophistication, experimental depth via agentic tree search, and integration of literature and VLMs compared to the more manually dependent, linear, and less autonomous v1 system (p.0-3,12). It marks a substantial step forward in automated scientific discovery frameworks (p.0).

   **Check:** Correct. It also explains the change in idea generation: v1 mostly proposed small changes to existing code.

5. **[Methods Analyst]**

   > Here is how The AI Scientist-v2 uses agentic tree search in its experiments:
   >
   > Data:
   > - The focus is on scientific experimentation workflows rather than conventional datasets.
   > - Experiments proceed through stages: preliminary investigation, hyperparameter tuning, research agenda execution, and ablation studies.
   >
   > Model:
   > - The system is an agent-based framework leveraging Large Language Models (LLMs) and Vision Language Models (VLMs) for feedback.
   > - It incorporates multiple agents managing different experimental stages with roles in debugging, refinement, and replication.
   >
   > Training:
   > - Not traditional machine learning training but iterative experimental code refinement.
   > - Initial experiments run in parallel from root nodes; error traces, performance metrics, and feedback guide subsequent nodes.
   > - Tree search is parallelized, allowing multiple nodes (representing experiment variations) to be expanded simultaneously, improving exploration flexibility compared to the linear approach in AI Scientist-v1.
   >
   > Evaluation:
   > - Experiments produce multiple outputs including code execution status (buggy/non-buggy), runtime, performance metrics, visualization results, and feedback from LLMs and VLMs.
   > - The system selects nodes to expand based on these results, supporting refinement, debugging, aggregation, and replication.
   > - Statistical measures such as means and standard deviations are reported for figures and results.
   >
   > Overall, The AI Scientist-v2's agentic tree search manages the experimental workflow as a dynamic tree where nodes correspond to different experiments or experiment modifications, enabling parallel exploration and systematic scientific discovery (p.4-6, 22, 27).
   >
   > If you want, I can provide a more detailed breakdown of each stage or the technical architecture.

   **Check:** Correct, and it names the four stages. As with the LangGraph version, the Data/Model/Training/Evaluation headings do not fit this question well.

6. **[General Synthesizer]**

   > When manuscripts generated by The AI Scientist-v2 were submitted to an ICLR 2025 workshop titled "I Can’t Believe It’s Not Better" (ICBINB), a few key outcomes and procedural details emerged:
   >
   > 1. Submission and Review:
   > - Three fully automated manuscripts produced by The AI Scientist-v2 were submitted to the workshop's peer-review process.
   > - Reviewers were informed that some submissions might be AI-generated and given an option to opt out.
   > - One of the three manuscripts received sufficiently high reviewer scores (average 6.33/10) to surpass the workshop’s acceptance threshold.
   > - The other two submissions received lower scores and were not accepted.
   >
   > 2. Post-Review Handling:
   > - Prior to submission, arrangements were made with ICLR leadership and workshop organizers that any accepted AI-generated papers would be withdrawn after the review process. This was to avoid setting an early precedent for purely AI-generated research entering the official scientific record without community consensus.
   > - Consequently, the accepted AI-generated paper was withdrawn post-review.
   >
   > 3. Context and Significance:
   > - Acceptance was at a workshop level rather than the main conference track. Workshop acceptance rates are generally higher (60-80%) compared to main conference rates (20-30%) at venues like ICLR.
   > - The AI Scientist-v2 does not yet consistently meet the rigorous standards of top-tier conference publications or even workshop-level consistently.
   > - The experiment and its full data/code were open-sourced to encourage further exploration of AI's role in scientific research.
   > - The process had full transparency and coordination with ICLR leadership, workshop organizers, and institutional IRB approval.
   >
   > 4. Limitations and Ethical Considerations:
   > - The AI Scientist-v2 still faces limitations such as generating genuinely novel, high-impact scientific inquiries.
   > - Responsible oversight and broader community discussion are emphasized as essential before AI-generated research is formally integrated into scientific records.
   > - One reviewer commented on not understanding central parts of the paper, highlighting challenges in AI-generated scientific communication.
   >
   > In summary, this controlled experiment demonstrated that AI-generated work like that from The AI Scientist-v2 can achieve acceptance at competitive workshop levels within ICLR peer review, albeit with oversight and post-acceptance withdrawal to allow time for community deliberation on the role of fully AI-authored research (source: 2504.08066v1.pdf pp. 1,7-9,12-13).

   **Check:** Mostly correct, and it correctly says reviewers were told beforehand. One point is misread: no reviewer commented on not understanding the paper. The paper quotes a low-confidence rating whose standard wording says the reviewer may not have understood central parts.

7. **[Methods Analyst]**

   > Language models do not embed numbers continuously. The study "Language Models Do Not Embed Numbers Continuously" shows that although language model embeddings can be used to reconstruct the original numeric values with high fidelity (R² ≥ 0.95), the principal components in the embedding space only explain a minor share of the variation. This implies that numeric spaces are not represented continuously but rather with significant noise and non-continuous structure. They also found that while the first principal component correlates meaningfully with numerical ordering (ordinal structure), the overall embedding structure does not form a continuous numeric representation (p.0-1, 5).
   >
   > In summary, language models represent numeric values in a noisy, non-continuous way rather than as continuous embeddings. This challenges the idea of smooth numeric embeddings in these models.

   **Check:** Correct. Short, but it covers both sides: good reconstruction (R² ≥ 0.95), but little of the variation explained by the principal components.

8. **[Methods Analyst]**

   > The documents discuss testing of several embedding models for numerical embeddings, but they do not provide a detailed list of all models tested specifically for numerical embeddings. The analysis highlights general findings about embedding models, particularly large language model (LLM) embeddings, with respect to numerical information:
   >
   > - Embedding models encode numerical information with a trade-off: while the primary component of variation in embeddings correlates with numerical values, much of the embedding space encodes unrelated variation or noise.
   > - Numerical precision and sign of numbers impact embedding quality significantly.
   > - The principal components of embeddings somewhat reflect number magnitude and ordinal structure of numbers.
   > - Current embedding models may struggle with high precision or mixed-sign numerical values, introducing noise and artifacts from pretraining on diverse text corpora.
   >
   > However, explicit names or types of embedding models tested for numerical embeddings are not clearly listed in the excerpts available (pdf/2510.08009v1.pdf pp. 2,5,6).
   >
   > If you want me to look for embedding model names specifically, please let me know.

   **Check:** Wrong: the paper does name them (see answer 8 above).

9. **[General Synthesizer]**

   > The paper "Language Models Do Not Embed Numbers Continuously" (2510.08009v1) provides a detailed analysis of how decimal precision affects numerical embeddings in language models. The key findings relevant to decimal precision are:
   >
   > 1. Numerical Understanding Degrades with Increasing Decimal Precision:
   > The study finds that the quality of numerical embeddings degrades significantly as decimal precision increases. This means that embeddings for numbers with many decimal places tend to be less faithful or accurate in representing the underlying scalar values. The implication is that simply rounding numbers to fewer decimal places may actually improve performance in tasks involving numerical reasoning or similarity computations (p.5).
   >
   > 2. Embeddings Encode More Variation Than Numerical Information:
   > A fundamental trade-off exists where numerical embeddings capture the numerical content (e.g., magnitude and signs) primarily along the first principal components; however, much of the embedding space encodes extraneous variations unrelated to the actual numerical values. Such noise and artifacts arise from the model's linguistic pretraining and obscure precise numerical representation (p.5-6).
   >
   > 3. Mixed Signs and Decimal Values Pose Additional Challenges:
   > Embeddings quality is affected by both the presence of decimal points and the sign of the numbers. Mixed sign decimals and integers are particularly challenging and often degrade the embedding quality, complicating the preservation of ordinal scalar relationships in embeddings (p.1, p.5).
   >
   > 4. Practical Implications:
   > Because of this sensitivity to decimal precision, applications requiring numerical embeddings for precise numerical tasks may benefit from preprocessing steps like rounding or restricting the decimal precision to reduce embedding noise and variability (p.5-6).
   >
   > In summary, decimal precision reduces the fidelity of numerical embeddings in language models, introducing noise and complicating continuous numerical representation within high-dimensional embedding spaces. Reducing decimal precision can help enhance embedding quality and downstream numerical reasoning performance.
   >
   > This synthesis is based mainly on the comprehensive empirical study and analysis presented in the paper "Language Models Do Not Embed Numbers Continuously" (2510.08009v1).

   **Check:** Correct that quality drops as decimal precision increases, that the sign of the number matters, and that the paper suggests rounding. It gives no figures.

# Any additional comments (optional)

- LangGraph version: seven answers are correct, answer 1 contains one wrong claim, and answer 8 is wrong.
- Swarm version: seven answers are correct, answer 6 contains one misread point, and answer 8 is wrong.
- The two versions performed about equally well on these questions. They use the same model, index and specialist instructions.
- Both versions missed the embedding model names in question 8, although the paper lists them. The passages they retrieved did not lead them to the names.
- In the LangGraph version, the Router's choices were not always the best fit. Question 7 asks for a finding but went to the Methods Analyst, and question 8 asks about the setup but went to the Results Extractor.
- Known bugs in `query-langchain.py`:
  - If the Router picks two specialists at once, the API rejects the next request (error 400, "No tool output found for function call"). `run_openrouter.py` avoids this.
  - Line 146 can crash with `KeyError: 'active_agent'`, probably when the Router does not pick a specialist. This was seen with Llama 3.2 3B. Using `result.get('active_agent', 'Router')` should prevent it (not tested).
- Answers can change between runs. In an earlier test with a slightly different question about ReAct's benchmarks and results, the Swarm version named only two of the four benchmarks.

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

   ```powershell
   ollama pull llama3.2:3b
   ```

3. Do steps 1 to 4 of the main guide if you have not done them yet. No API key is needed.

4. Start the chatbot from the project folder:

   ```powershell
   .\venv\Scripts\python local-llama\ask_local.py
   ```

5. Wait for `Ready. Ask questions`, then type a question. An answer can take 30 seconds or more. Press Ctrl+C to quit.

It uses the `faiss_index` folder of this project (see step 4 of the main guide), so keep `local-llama` inside the project folder. The first run also downloads the embedding model.

## How it differs from the original scripts

| | Original scripts | `local-llama/ask_local.py` |
|---|---|---|
| Model | GPT-4.1 mini through OpenRouter | Llama 3.2 3B through Ollama |
| Cost | Uses OpenRouter credit | Free |
| Agents | Router and four specialists | None, one model |
| Searching the papers | The model decides when to search | Always searches first |

The simpler design is needed because Llama 3.2 3B did not work properly in the original scripts: the LangGraph version answered without searching the papers, and the Swarm version crashed.

## Comparison on the nine questions

| # | LangGraph, GPT-4.1 mini | Swarm, GPT-4.1 mini | Local, Llama 3.2 3B |
|---|---|---|---|
| 1 | One wrong claim | Correct | Correct |
| 2 | Correct | Correct | Partly wrong |
| 3 | Correct | Correct | One claim too strong |
| 4 | Correct | Correct | Incomplete |
| 5 | Correct | Correct | Incomplete |
| 6 | Correct | One point misread | Incomplete |
| 7 | Correct | Correct | Correct but very short |
| 8 | Wrong | Wrong | Wrong |
| 9 | Correct | Correct | Mostly correct |

GPT-4.1 mini was more complete and more accurate overall. The local version also differs in design, so this does not compare the models alone.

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
