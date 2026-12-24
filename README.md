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

## 4. Build the paper index

The chatbots search the `faiss_index` folder, which is built from the PDFs in the `pdf` folder. The Git repository does not include `faiss_index`, so build it once before the first run:

1. Make sure the `pdf` folder contains the three papers listed under "File names" below. If they are missing, download them from the links there and save them with the same file names.
2. Build the index:

   ```powershell
   .\venv\Scripts\python indexer.py
   ```

This took about 2.5 minutes for the three papers (47 pages, 419 text pieces).

To use other papers, replace the PDFs in the `pdf` folder and run `indexer.py` again. It replaces the old index.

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

1. `Characterizing_Coding_Agent_Workloads_for_LLM _Serving.pdf`: TraceLab: Characterizing Coding Agent Workloads for LLM Serving (https://arxiv.org/pdf/2606.30560v2)
2. `Quantization_and_training_of NN_for_efficient_int_arth_only_ref.pdf`: Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference (https://arxiv.org/pdf/1712.05877v1)
3. `Towards_Understanding_and_Analyzing_Agentic_AI.pdf`: Towards Understanding and Analyzing Agentic AI Execution: A CPU-Centric Perspective (https://arxiv.org/pdf/2511.00739v4)

# Questions

1. What data does TraceLab collect, and from which coding agents?
2. How do tool calls behave in coding agent workloads, in terms of popularity and latency?
3. What is the prefix cache hit rate in coding agent sessions, and when do most cache misses occur?
4. What quantization scheme is proposed for integer-arithmetic-only inference?
5. How does training with simulated quantization work?
6. How do quantized MobileNets compare with floating-point MobileNets on ImageNet?
7. Which workloads and hardware systems are used to characterize agentic AI execution?
8. How much can CPU-based tools contribute to the latency of agentic AI systems?
9. How many CPU cores per GPU are enough to keep good throughput in agentic AI serving?

# Answers

Both multi-agent versions answered all nine questions with GPT-4.1 mini, run through `run_openrouter.py`. The answers are copied exactly. The name in brackets is the specialist the Router chose. Each "Check" note compares the answer with the text of the paper. Page numbers start at 0, so p.2 is the third page of the PDF.

## LangGraph version (`query-langchain.py`)

1. **[General Synthesizer]**

   > TraceLab collects detailed data on real coding-agent usage, focusing on session/request/step structure essential for serving decisions in LLM-based coding agents. It records long-horizon, multi-step interactions that include tool-triggered model invocations, tool latency, and user pacing between requests. The traces include metadata (e.g., model, session info), user messages (raw input text), and agent logs from coding agents like Claude Code and Codex, which persist full interaction logs for each session.
   >
   > TraceLab captures traffic patterns that other datasets do not, particularly around tool usage within coding agents. For example, the traces reveal counts and latency of tool calls; Claude employs 54 different tools and Codex 31, with command execution as the most common tool, followed by file operations. This allows TraceLab to characterize the complexities of coding-agent workloads such as context growth, tool invocation behavior, and human-agent interaction timing (Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf pp.2, 3–4, 9, 14–15).
   >
   > In summary, TraceLab collects real coding-agent traffic data from large language model coding agents Claude Code and Codex, including detailed session logs of user inputs, agent responses, tool calls, and system metadata, enabling a thorough analysis of coding-agent workloads and facilitating research on efficient LLM serving systems for coding agents.

   **Check:** Correct, but it leaves out the size of the data: about 4,300 sessions, 350,000 LLM steps and 430,000 tool calls from 43 developers.

2. **[Results Extractor]**

   > - [Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.0] reports that a large-scale cross-provider trace of real coding-agent usage includes about 4,300 sessions, roughly 350,000 LLM steps, and 430,000 tool calls collected over eight months, indicating heavy use of tools in coding agent workloads.
   > - [Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.9-10] notes that tool call latency is significant enough to impact overall session latency, and that developing low-latency auto-approval and reducing tool-call framework overhead could reduce this latency.
   > - [Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.9] suggests that scheduling policies, cache behavior, and backend routing impact latency, and improvements here could reduce end-to-end latency for multi-step coding-agent workflows.
   > - [Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.15] finds that coding-agent workloads exhibit strongly long-tailed tool call distributions, indicating a small number of tools are very popular, and the rest are used much less frequently.
   > - The same source (p.15) highlights the existence of long autonomous loops and human-paced gaps between requests, which shape the characteristics of tool call latency and session behavior.
   > - Tool call counts show that command execution is the most common tool followed by file operations (p.9).
   >
   > In summary, tool calls in coding agent workloads are very popular, with hundreds of thousands performed, dominated by a few common tools like command execution. Latency in tool calls is a non-negligible contributor to overall session latency, with opportunities to improve serving efficiency by optimizing caching, scheduling, and reducing overhead in the tool-call framework (p.9-10, 15).

   **Check:** Incomplete. It says a few tools dominate, but gives no latency figures. The paper reports an average of 16.8 seconds, and that calls longer than 1 minute are only 4% of all calls but take 85% of the total tool-call time.

3. **[Results Extractor]**

   > - The overall prefix cache hit rate in coding agent sessions is about 95.7%. Specifically, Claude achieves a hit rate of 95.8%, Codex 95.7% (token-weighted) (p.11).
   > - For user-initiated steps, the prefix hit rate is lower due to longer idle times leading to cache misses: Claude has 86.9% and Codex 78.2% hit rates here, totaling 84.4% combined. For tool-result steps, the hit rate is higher, 97.9% for Claude, 97.2% for Codex, or 97.5% total (p.11).
   > - Most cache misses occur in user-initiated steps due to human thinking time causing long gaps (idle time) between steps. Long gaps over 5 minutes start to cause low cache hit rates, and after 1 hour of inactivity, almost all steps experience a cache miss (p.11, p.13).
   > - Tool-result steps usually have very short gaps between steps and thus near-perfect cache hits because they resume shortly (p.11).
   > - An example session showed a cache miss occurring after 10 minutes of human inactivity (p.11).
   > - The prefix cache eviction is sensitive to the idle time between steps, where long idle times, especially in user-initiated steps, cause eviction and cache misses (p.11, p.13).
   >
   > Therefore, the prefix cache hit rate is high (~96%) in coding agent sessions, with most misses happening in user-initiated steps after prolonged idle times, typically beyond 5 minutes and especially after 1 hour of inactivity. Tool-result steps maintain almost perfect cache hits given their short idle intervals. (Characterizing_Coding_Agent_Workloads_for_LLM _Serving.pdf pp.11-13)

   **Check:** Correct. The hit rates and the 5-minute and 1-hour limits match the paper.

4. **[Methods Analyst]**

   > The proposed quantization scheme for integer-arithmetic-only inference is an affine mapping between quantized integers \( q \) and real numbers \( r \), defined as:
   >
   > \[
   > r = S(q - Z)
   > \]
   >
   > where \( S \) (scale) and \( Z \) (zero-point) are constants. This scheme quantizes both weights and activations as 8-bit integers, and a few parameters such as bias vectors as 32-bit integers.
   >
   > Key details of this quantization scheme include:
   > - It permits efficient implementation of all arithmetic using only integer arithmetic operations on quantized values.
   > - It avoids implementations requiring lookup tables, as integer arithmetic performs better on SIMD hardware.
   > - The quantization scheme is mathematically rigorous and is used both for integer-only inference and floating-point training to maintain high correspondence.
   > - The framework is designed for efficient implementation on integer-arithmetic-only hardware like Qualcomm Hexagon and ARM NEON.
   >
   > This approach leads to faster yet accurate inference particularly suitable for mobile CPUs, improving the tradeoff between accuracy and on-device latency (e.g., demonstrated on MobileNets).
   >
   > Reference:
   > - The mathematical form \( r = S(q - Z) \) and explanation (p.2)
   > - Implementation involving 8-bit quantized weights and activations, 32-bit biases (p.1)
   > - Overview of the scheme and its efficiency on integer-only hardware (p.0-2)
   >
   > All information comes from the paper "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference" (pdf\Quantization_and_training_of NN_for_efficient_int_arth_only_ref.pdf).

   **Check:** Correct. It gives the formula, the 8-bit weights and activations, and the 32-bit biases.

5. **[Methods Analyst]**

   > Training with simulated quantization works by incorporating the effects of quantization directly into the forward pass during training, while backpropagation is done as usual using floating-point precision. Specifically:
   >
   > - The neural network computations are represented as a graph (e.g., in TensorFlow).
   > - Fake quantization operations are inserted in the training graph to simulate the quantization of weights and activations during the forward pass.
   > - Quantization parameters such as scale and zero-point are learned and mapped accordingly.
   > - The weights and biases themselves remain stored in floating-point, allowing small updates via gradient descent.
   > - This approach differs from training fully in floating point and then applying post-training quantization, which can cause significant accuracy drops especially in smaller models.
   > - Instead, simulated quantization during training helps the network adapt to quantization effects, thereby preserving accuracy close to the unquantized model.
   > - The quantization scheme used treats weights and activations differently for their quantization ranges, e.g., weights use their min/max range, while activations can have fixed ranges like [0,6] for ReLU6.
   > - The training is co-designed with quantized inference to minimize accuracy loss from quantization on real models.
   >
   > In summary, simulated quantization training involves embedding quantization simulation within the forward pass, training the network with this quantization effect considered, and keeping parameters float for updates, leading to better accuracy retention compared to naive post-training quantization (p.1-6, 8).
   >
   > If you'd like, I can also provide more detailed explanation of the algorithm or training protocol used.

   **Check:** Correct.

6. **[Results Extractor]**

   > - Integer-only quantized MobileNets achieve higher accuracies than floating-point MobileNets given the same runtime budget on Qualcomm Snapdragon cores (835 LITTLE, 835 big, 821 big) (Quantization_and_training_of_NN_for_efficient_int_arth_only_ref.pdf p.6).
   > - The accuracy gap is substantial (~10%) for Snapdragon 835 LITTLE cores at 33ms latency needed for real-time (30 fps) operation, favoring integer quantized MobileNets (Quantization_and_training_of_NN_for_efficient_int_arth_only_ref.pdf p.6).
   > - Latency-vs-accuracy tradeoff plots on Snapdragon 835 big core and Snapdragon 821 big core show integer-only MobileNets outperform floating-point MobileNets in this tradeoff (Quantization_and_training_of_NN_for_efficient_int_arth_only_ref.pdf p.6).
   > - The integer quantization scheme benefits from fast integer-arithmetic circuits in CPUs to deliver improved latency-vs-accuracy tradeoff compared to floating-point MobileNets on ImageNet (Quantization_and_training_of_NN_for_efficient_int_arth_only_ref.pdf p.1).
   >
   > In summary, quantized MobileNets provide a significantly better latency-accuracy tradeoff on ImageNet relative to floating-point MobileNets, especially evident on mobile processors like Qualcomm Snapdragon cores.

   **Check:** Correct. The 10% accuracy gap at 33 ms is in favor of the quantized models.

7. **[Methods Analyst]**

   > Here is the methodology related to workloads and hardware systems used to characterize agentic AI execution extracted from the paper "Towards Understanding and Analyzing Agentic AI":
   >
   > ### Data (Workloads)
   > - Five representative agentic AI workloads are selected to study how workflow structure and tool execution shape CPU demand. These workloads target challenging applications in:
   >   - Information seeking
   >   - Formal mathematics
   >   - Command-line task execution
   >   - Algorithmic optimization
   > - The workloads exhibit diverse computational patterns.
   > - Two of the workloads are host-orchestrated with differences in agentic flow and repetitiveness:
   >   - Web-Augmented Agent: follows a serial, single-step pipeline for retrieval-augmented question answering.
   > - The characterization is organized by agentic flow (serial/parallel), repetitiveness (single/multi-step), and orchestrator (LLM/Host).
   >
   > ### Model / Hardware Systems
   > - Two different CPU-GPU systems are used for characterization and evaluation:
   >   - **Sys 1:**
   >     - CPU: Intel EMR (2 × 32 cores)
   >     - CPU Memory: DDR5 512 GB
   >     - GPU: NVIDIA H200
   >     - GPU Memory: HBM3e 141 GB
   >   - **Sys 2:**
   >     - CPU: 72-core NVIDIA Grace CPU (8 cores per GPU)
   >     - CPU Memory: LPDDR5X 480 GB
   >     - GPU: NVIDIA GH200
   >     - GPU Memory: HBM3 96 GB
   >
   > ### Training
   > - Not explicitly detailed in the extracted text. The focus is on profiling and characterizing serving and execution rather than training.
   >
   > ### Evaluation
   > - They analyze CPU demand shaped by workflow structure and tool execution.
   > - They profile latency, CPU usage, and energy consumption.
   > - They study concurrency effects on CPU capacity needed to sustain throughput and energy consumed per task.
   > - Cross-vendor and cross-CPU scaling are part of measurement scope in prior works.
   > - The effects of CPU contention on throughput and GPU energy per task are considered, especially at high concurrency.
   >
   > ### Summary
   > - The study uses five diverse workloads in agentic AI focusing on their execution structure.
   > - Two sophisticated CPU-GPU hardware setups represent different architectures for profiling.
   > - Evaluation focuses on CPU usage, latency, energy, and concurrency effects in serving agentic AI.
   >
   > If you need more details on other aspects like training protocols or specific metrics used for evaluation, those are not described in these excerpts (file: Towards_Understanding_and_Analyzing_Agentic_AI.pdf).

   **Check:** Incomplete, with one mistake. It says there are five workloads but names only the Web-Augmented Agent. The others are the Deep Search, Theorem-Proving, Terminal-Based and Algorithmic Optimization Agents. The "8 cores per GPU" belongs to Sys 1, not Sys 2.

8. **[Methods Analyst]**

   > Here is the extracted methodology and findings relevant to the contribution of CPU-based tools to the latency in agentic AI systems:
   >
   > ### Data
   > - The study profiles five representative agentic AI workloads with varying degrees of parallelism, feedback, and orchestration.
   > - Experiments are conducted on two CPU–GPU systems:
   >   - Sys 1: Intel Emerald Rapids x86 CPU (2 × 32 cores), NVIDIA H200 GPU
   >   - Sys 2: NVIDIA Grace Arm CPU (72-core), NVIDIA GH200 GPU
   >
   > ### Model
   > - The focus is on agentic AI systems where GPUs perform LLM inference and CPUs execute local tools and support inference serving.
   > - Agentic workflows are classified by agentic flow (serial/parallel), repetitiveness (single/multi-step), and orchestration (LLM/host).
   >
   > ### Training
   > - Not explicitly detailed as the paper is about system performance characterization, not model training.
   >
   > ### Evaluation
   > - End-to-end (E2E) latency is analyzed, focusing separately on LLM inference on the GPU and tool execution on the CPU.
   > - CPU time usage for tools can account for more than half of the agentic AI system's E2E latency.
   > - The CPU contention caused by tools competing with inference can leave the GPU waiting, reducing throughput and increasing GPU energy consumption per task.
   > - Even in scenarios where LLM inference dominates latency, tools can consume most of the host CPU time.
   > - High concurrency exacerbates contention, suggesting a need for CPU-GPU co-optimization.
   > - The study measures how tool execution and inference serving overlap and how parallelism in tools influences CPU demands.
   >
   > ### Key Takeaways
   > - CPU-based tool processing can account for a significant fraction—more than half—of total latency in agentic AI workloads.
   > - The system architecture and agentic workflow structure heavily influence CPU contribution to latency.
   > - There is a trade-off between reserving CPU cores for inference serving and tool execution, affecting throughput and energy usage.
   >
   > This analysis justifies emphasizing CPU-GPU co-optimization strategies to reduce latency in agentic AI systems, as the CPU-based tools are a major bottleneck (pdf\Towards_Understanding_and_Analyzing_Agentic_AI.pdf pp. 0-1, 3, 8).

   **Check:** Correct: more than half of the end-to-end latency. It does not give the figures per workload. The highest is 59%, for summarization in the Web-Augmented Agent on Sys 1.

9. **[Methods Analyst]**

   > The paper "Towards Understanding and Analyzing Agentic AI" provides detailed characterization regarding the CPU core allocation per GPU needed to maintain good throughput in agentic AI serving.
   >
   > ### Summary of Findings:
   > - On a system with 72-core NVIDIA Grace CPU (Sys 2), the studied agentic AI workloads reach at least 95% of their maximum throughput with CPU core allocations ranging roughly from 8 to 32 cores per GPU, depending on the concurrency and workload.
   > - For example, with 64 tasks in flight on Sys 2, between 8 to 32 CPU cores per GPU are sufficient to sustain at least 95% of the throughput delivered by all 72 cores.
   > - Doubling CPU cores can significantly improve throughput in some cases, such as from 8 to 16 cores improving the throughput for the Theorem-Proving Agent.
   > - GPU utilization alone is not a reliable indicator of whether CPU allocation is sufficient; even at high GPU utilization, insufficient CPU cores limit throughput.
   > - The amount of CPU cores needed depends on workload parallelism and concurrency. Some agents benefit more than others from higher CPU core allocation.
   > - The CPU-GPU provisioning and workflow scheduling should be jointly optimized considering task concurrency and energy efficiency.
   >
   > ### Relevant Data from the Paper:
   > - System specifications included a 72-core NVIDIA Grace CPU paired with NVIDIA H200 or GH200 GPUs.
   > - Experimental results showed usage patterns for five different agentic AI workloads.
   > - Example throughput target meeting with eight cores at low concurrency but requiring 16 cores at higher concurrency.
   > - The paper suggests a range of 8 to 32 CPU cores per GPU for good throughput in common agentic scenarios (reaching ≥95% throughput).
   >
   > ### Conclusion:
   > For agentic AI serving on the evaluated system (72-core CPUs per GPU), allocating roughly 8 to 32 CPU cores per GPU is generally sufficient to maintain good throughput depending on the workload and concurrency level. Lower allocations may lead to the GPU waiting on CPU results, reducing throughput and increasing GPU energy per task. The specific number depends on the concurrency and workload details.
   >
   > This characterization advocates treating CPU-GPU provisioning and scheduling jointly to optimize throughput and energy efficiency.
   >
   > Reference: "Towards_Understanding_and_Analyzing_Agentic_AI.pdf" pages 0-8 (especially pp.6-7)

   **Check:** Correct on the main point: 8 to 32 cores per GPU keep at least 95% of the 72-core throughput. One detail is wrong: the Grace CPU is paired only with the GH200. The H200 belongs to the Intel system.

## Swarm version (`query-swarm.py`)

1. **[Methods Analyst]**

   > TraceLab collects comprehensive workload data from real coding agents to characterize their traffic and usage patterns. Specifically, it measures real coding-agent traffic with the level of system detail necessary for LLM serving research.
   >
   > The coding agents from which TraceLab collects data include:
   > - Claude Code
   > - Codex
   >
   > These agents provide raw logs for each session capturing the full interaction between the user and the agent. The logs include event types such as:
   > - Metadata: session-level information like model, permission mode, and title
   > - User messages: user inputs comprising the raw input text
   >
   > This data captures the session/request/step structure of coding agents, including long accumulated context, frequent tool-triggered model invocations, tool latency, and human-paced gaps between requests. This detailed trace data fills gaps left by existing public traces and benchmarks, which do not expose the multi-step, tool-calling structure and detailed workload behaviors of coding agents (pdf\Characterizing_Coding_Agent_Workloads_for_LLM _Serving.pdf p.2, 3, 14–15).

   **Check:** Correct, but it leaves out the size of the data: about 4,300 sessions, 350,000 LLM steps and 430,000 tool calls from 43 developers.

2. **[General Synthesizer]**

   > In coding agent workloads, tool calls show distinct patterns in terms of popularity and latency based on a large-scale trace analysis of about 430,000 tool calls over 4,300 sessions involving both Claude Code and Codex models.
   >
   > **Popularity:**
   > - A relatively small subset of tools dominates usage. For Claude, 54 different tools were observed, while Codex used 31.
   > - The most frequently used tool is command execution, which is predominant for both models.
   > - File operations such as reading and editing files follow command execution in popularity.
   > - For Claude, the top three tools constitute over 80% of calls; for Codex, the top three tools make up 95% of calls.
   > Thus, a few key tools drive the majority of tool call volume (p.9-10).
   >
   > **Latency:**
   > - The overall average tool-call latency is about 16.8 seconds, but this varies heavily by tool type.
   > - File operations tend to have low latency, often in milliseconds to seconds.
   > - Other tool types, like Agent or AskUserQuestion, may take minutes.
   > - Latency within the same tool type varies significantly; e.g., Claude’s Bash tool ranges from milliseconds to minutes, with a median below one second.
   > - Tool-call latency distribution has a strong long tail:
   >   - For Claude, calls under 1 second account for 70% of calls but less than 1% of total tool-call time.
   >   - Calls longer than 1 minute represent only 4.9% of calls but contribute 92% of total tool-call time.
   > - Codex shows substantial overhead beyond internal execution time, indicating system-level latency causes (p.9-11).
   >
   > **Implications:**
   > - Most tool calls are fast in number but longer calls dominate total latency.
   > - Tool type alone is insufficient for predicting latency; semantic understanding and recent latency history are needed.
   > - Reducing the overhead of tool calling frameworks and developing low-latency auto-approval might reduce latency impact.
   > - Optimizations in scheduling, routing, and prefix cache management are suggested for performance improvements (p.10-11, 15).
   >
   > In summary, tool calls in coding agent workloads are skewed towards a small number of tools with command execution dominating usage. They exhibit long-tailed latency distributions where most calls are quick, but a small proportion of long-running calls heavily influence overall latency. Managing this latency profile is critical to improving coding agent responsiveness and efficiency (p.0-15).
   >
   > This detailed characterization is from the paper "Characterizing Coding Agent Workloads for LLM Serving" (pdf\Characterizing_Coding_Agent_Workloads_for_LLM _Serving.pdf, pages 0, 9-11, 15).

   **Check:** Correct and detailed. The 70%, 4.9% and 92% figures are for Claude only, as the answer says.

3. **[Results Extractor]**

   > - The prefix cache hit rate in coding agent sessions is about 95.7% overall for Claude and Codex combined, with Claude at 95.8% and Codex at 95.7% (token-weighted) (Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.11).
   >
   > - The prefix cache hit rate is lower for user-initiated steps compared to tool-result steps: around 84.4% overall (Claude 86.9%, Codex 78.2%) for user-initiated steps versus about 97.5% (Claude 97.9%, Codex 97.2%) for tool-result steps (Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.11).
   >
   > - Most cache misses occur between the last request's final output and the next user input, primarily due to delays caused by human reading, thinking, and typing. These delays often exceed the prefix cache eviction time, leading to cache eviction and miss (Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.1, p.11).
   >
   > - An example session illustrated a cache miss at step 28 caused by 10 minutes of human inactivity, which led to a large fresh prefill instead of a cache hit (Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.11).
   >
   > - User-initiated steps are more likely to miss the cache due to longer idle times (e.g., user thinking time), whereas tool-result steps tend to resume quickly and thus maintain a near-perfect cache hit rate (Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf p.11, p.13).
   >
   > In summary: The prefix cache hit rate in coding agents is approximately 95.7%, with most misses occurring due to human delays between user requests that cause idle times long enough to evict cached prefixes. User-initiated steps have a notably lower hit rate than tool-result steps because of these longer idle periods.

   **Check:** Correct. The hit rates match the paper, and it explains that most misses come from the user's reading, thinking and typing time.

4. **[Methods Analyst]**

   > The proposed quantization scheme for integer-arithmetic-only inference is based on an affine mapping of integers \( q \) to real numbers \( r \), described mathematically as:
   >
   > $$ r = S(q - Z) $$
   >
   > where \( S \) (scale) and \( Z \) (zero-point) are constants. This scheme enables efficient implementation of all arithmetic using only integer operations on quantized values, avoiding more costly operations like lookup tables. It quantizes weights and activations as 8-bit integers and bias vectors as 32-bit integers.
   >
   > The key points of this scheme include:
   > - The affine mapping relation \( r = S(q - Z) \) is fundamental.
   > - The quantization and inference are carried out using integer-only arithmetic on hardware such as mobile CPUs.
   > - Both quantized inference and floating-point training are designed to maintain a high degree of correspondence.
   > - The scheme avoids lookup tables for efficiency.
   > - The authors provide a quantized inference framework optimized for hardware such as Qualcomm Hexagon and an efficient implementation on ARM NEON.
   > - The training procedure is co-designed with quantized inference to minimize accuracy loss from quantization.
   >
   > This scheme focuses on improving the inference speed versus accuracy tradeoff on mobile devices by enabling efficient integer-only computations during inference (paper "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference" p.1-2).

   **Check:** Correct. It gives the formula, the 8-bit weights and activations, and the 32-bit biases.

5. **[Methods Analyst]**

   > Training with simulated quantization works as follows:
   >
   > ### Data
   > The method can be applied to neural networks trained on datasets like ImageNet (used for ResNets and InceptionV3 in the paper).
   >
   > ### Model
   > The technique involves neural networks where weights and activations are quantized, typically to 8-bit integers, while some parameters like biases remain as 32-bit integers.
   >
   > ### Training
   > - Instead of simply training in floating point and then applying quantization post-training (which can lead to accuracy drops especially in smaller models), simulated quantization integrates the quantization process during training.
   > - During forward passes, quantization effects are simulated by inserting "fake quantization" operations in the computational graph (e.g., TensorFlow). This means that the network behaves as if it is quantized during forward propagation.
   > - Backpropagation still operates with floating point weights and biases, which are stored in floating point and updated normally by gradient descent.
   > - The quantization itself involves rounding/clamping weights and activations to discrete levels: the equation \( q(r; a, b, n) := \left\lfloor \frac{\text{clamp}(r; a,b) - a}{s(a,b,n)} \right\rceil s(a,b,n) + a \), where \(s(a,b,n) = \frac{b - a}{n - 1} \), gives the quantization step for real number \(r\), in range \([a,b]\) with \(n\) levels.
   > - For weights, ranges \(a\) and \(b\) are typically set to the minimum and maximum weight values per layer or channel, with some tweaks.
   > - Activation quantization also involves learned ranges, sometimes with chosen nonlinearities like ReLU6 that limit activation range (to [0,6]) aiding quantization.
   > - This approach simulates quantization during training, leading to minimal accuracy degradation compared to post-training quantization.
   >
   > ### Evaluation
   > - This method has been tested on large models like ResNets and InceptionV3 on ImageNet.
   > - Results show that training with simulated quantization yields better accurate performance than simple post-training quantization.
   > - 7-bit quantization during training yielded comparable results to 8-bit quantization.
   > - Using ReLU6 as activation helps reduce accuracy degradation in quantized models.
   >
   > In summary, simulated quantization training involves inserting fake quantization in the forward pass during training, allowing gradients to flow through floating-point weights, which are adjusted to minimize quantization error and accuracy loss. This improves accuracy especially in small models, compared to naive post-training quantization (p.1,4-6,8 of the source document).

   **Check:** Correct. It also gives the quantization formula from the paper.

6. **[Results Extractor]**

   > - Quantized MobileNets using integer-only arithmetic can achieve higher accuracy compared to floating-point MobileNets given the same runtime budget on some Qualcomm cores (e.g., Snapdragon 835 big cores, Snapdragon 821) (Quantization_and_training_of_NN_for_efficient_int_arth_only_ref.pdf p.6).
   > - On Snapdragon 835 LITTLE cores (used in Google Pixel 2), there's about a 10% accuracy gap in favor of floating-point MobileNets at the latency budget needed for real-time (33ms for 30 fps). This indicates floating-point MobileNets may be more accurate at low latency on this core (same source).
   > - The study advocates that latency-vs-accuracy tradeoff is a better measure than accuracy alone, as quantized (integer-only) MobileNets improve latency significantly while providing competitive or better accuracy on various hardware micro-architectures (same source).
   > - Figures 4.1 and 4.2 in the paper show latency vs accuracy tradeoffs on Snapdragon 835 big and Snapdragon 821 cores respectively, demonstrating that integer-only quantized MobileNets provide better or comparable accuracy with lower latency than floating-point MobileNets on these cores (same source).
   >
   > In summary, integer-only quantized MobileNets provide a favorable latency-accuracy tradeoff, outperforming or matching floating-point MobileNets in accuracy at the same runtime on some hardware, though the benefit depends on the specific processor micro-architecture (Quantization_and_training_of_NN_for_efficient_int_arth_only_ref.pdf pp.5-6).

   **Check:** Wrong on a key point. It says the 10% gap on the Snapdragon 835 LITTLE cores favors the floating-point models. The paper says the opposite: the quantized models are more accurate there.

7. **[Methods Analyst]**

   > The characterization of agentic AI execution uses the following workloads and hardware systems:
   >
   > ### Workloads (Agentic AI Workloads)
   > Five representative workloads were selected for study, targeting challenging applications:
   > - Information seeking
   > - Formal mathematics
   > - Command-line task execution
   > - Algorithmic optimization
   > They differ in agentic flow structure and repetitiveness. For example:
   > - The "Web-Augmented Agent" workload follows a serial, single-step pipeline for retrieval-augmented question answering.
   > - Other workloads exhibit diverse computational patterns with either single or multi-step agentic flows and different orchestration types (LLM or host orchestrated).
   >
   > ### Hardware Systems
   > Two CPU-GPU systems were used for characterization and evaluation, with detailed specifications given as:
   >
   > | Component    | System 1                          | System 2                         |
   > |--------------|---------------------------------|---------------------------------|
   > | CPU          | Intel EMR (2 × 32 cores)         | 72-core NVIDIA Grace CPU         |
   > | CPU Cores for GPU | 8 cores per GPU               | Not explicitly stated            |
   > | CPU Memory   | DDR5 512 GB                     | LPDDR5X 480 GB                  |
   > | GPU          | NVIDIA H200                    | NVIDIA GH200                    |
   > | GPU Memory   | HBM3e 141 GB                   | HBM3 96 GB                     |
   >
   > The setups featured different CPU architectures: an Intel x86 CPU system (Sys 1) and a NVIDIA Grace CPU system (Sys 2) paired with high-end NVIDIA GPUs.
   >
   > ### Measurement Scope and Focus
   > - The study focused on CPU-centric characterization of agentic AI workflows.
   > - They classified agentic workflows by parallelism degree, use of feedback, and orchestration.
   > - Measurements included latency profiling, CPU scaling, cross-vendor CPU assessments, and energy profiling, analyzing impacts on CPU demand, throughput, and energy use under concurrency (multiple tasks processed simultaneously).
   >
   > ### Summary
   > The characterization used five representative agentic AI workloads reflecting varied computational patterns and flow structures, executed on two advanced CPU-GPU systems with distinct CPU architectures and high-memory GPUs. This allowed understanding of CPU and GPU resource interplay during agentic AI task execution and how workload concurrency affects throughput and energy efficiency (pdf\Towards_Understanding_and_Analyzing_Agentic_AI.pdf pp.1-2,8,10).
   >
   > If detailed workload names beyond the Web-Augmented Agent or precise descriptions of the other four workloads are required, these are not specified in the extracted content.

   **Check:** Incomplete. The hardware is correct, but it names only the Web-Augmented Agent and says the other names are not given. They are the Deep Search, Theorem-Proving, Terminal-Based and Algorithmic Optimization Agents.

8. **[General Synthesizer]**

   > CPU-based tools can significantly contribute to the latency of agentic AI systems. A detailed study characterizing agentic AI workloads found that even when large language model (LLM) inference dominates the end-to-end (E2E) latency—accounting for up to 87% in some cases—CPU-based tool processing can still consume over 70% of the host CPU time. This means tools can be a major bottleneck for CPU resources despite LLM inference dominating overall latency (Towards_Understanding_and_Analyzing_Agentic_AI.pdf p.1, p.3).
   >
   > The researchers highlight that CPU tool execution and inference serving both demand CPU cycles. As concurrency scales up, contention for CPU cores can arise because tools and inference share those resources. This contention not only reduces throughput but also increases GPU energy consumption per task, since the GPU may spend time waiting idle for CPU tasks to complete (p.0, p.8). They emphasize the importance of co-optimizing CPU and GPU resources, as CPU contention can limit overall performance and increase latency.
   >
   > In summary, CPU-based tool execution can contribute to more than half of the total latency in agentic AI systems, especially under high concurrency where CPU and GPU resources compete. This motivates approaches for CPU-GPU co-optimization to reduce latency and improve throughput in agentic AI systems (p.3, p.8).
   >
   > Thus, while GPUs handle the bulk of LLM inference computation, efficient CPU management and tool execution remain critical for minimizing latency and maximizing overall system performance in agentic AI workflows.

   **Check:** Mostly correct. The figures match the paper, but it links the "more than half" result to high concurrency. The paper measured it with one task running at a time.

9. **[General Synthesizer]**

   > A detailed study from "Towards Understanding and Analyzing Agentic AI Execution: A CPU-Centric Perspective" (Raj et al.) investigates the CPU-to-GPU ratio needed to maintain good throughput in agentic AI serving. The key findings include:
   >
   > - On a system with 72 CPU cores per GPU (NVIDIA Grace CPU, GH200 GPU), maintaining at least 95% of the peak throughput achievable with all 72 cores requires between 8 and 32 CPU cores per GPU, depending on workload characteristics and concurrency level.
   >
   > - For single-turn LLM inference, 8 CPU cores per GPU sustain the throughput target across different concurrency levels.
   >
   > - In workloads involving more complex multitasking and tool use, throughput sensitivity to CPU allocation increases, with 16 cores often meeting targets where 8 cores do not.
   >
   > - The study highlights that GPU utilization alone is not a sufficient indicator of CPU allocation adequacy. For example, with 8 cores and high concurrency, GPU utilization can be above 90%, but throughput may still fall short of the target unless CPU cores are increased.
   >
   > - Reserving CPU cores specifically for inference serving helps reduce contention but can shift bottlenecks to tool execution and increase GPU energy per task.
   >
   > In summary, a practical CPU allocation range is roughly 8 to 32 cores per GPU to keep good throughput (around 95% of max) for agentic AI serving, depending on workload concurrency and tool integration complexity. This balance also helps optimize energy consumption. This conclusion is drawn primarily from experiments on two representative systems with different CPU–GPU architectures, including an Intel x86 system with 8 cores per GPU and a Grace ARM system with 72 cores per GPU, covering five diverse agentic AI workloads (Raj et al. p.0,1,5,6,7,8).
   >
   > This work advocates considering CPU and GPU resource provisioning together as a joint design problem in agentic AI serving.

   **Check:** Correct on the main point: 8 to 32 cores per GPU keep about 95% of the 72-core throughput. It says this comes from both systems, but the 8 to 32 range was measured only on Sys 2 (Grace).

# Any additional comments (optional)

- LangGraph version: the main point is correct in seven answers (1, 3, 4, 5, 6, 8 and 9), although answer 9 has one wrong detail. Answers 2 and 7 are incomplete, and answer 7 also has a mistake.
- Swarm version: the main point is correct in seven answers (1, 2, 3, 4, 5, 8 and 9), with small mistakes in 8 and 9. Answer 7 is incomplete, and answer 6 reverses an important result.
- The two versions performed about equally well. They use the same model, index and specialist instructions. Swarm was better on question 2, and LangGraph was better on question 6.
- Neither version named all five workloads in question 7, although the paper lists them.
- Known bugs in `query-langchain.py`:
  - If the Router picks two specialists at once, the API rejects the next request (error 400, "No tool output found for function call"). `run_openrouter.py` avoids this.
  - Line 146 can crash with `KeyError: 'active_agent'`, probably when the Router does not pick a specialist. This was seen with Llama 3.2 3B. Using `result.get('active_agent', 'Router')` should prevent it (not tested).
- Answers can change between runs, so running the same questions again may give different results.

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
| 1 | Correct | Correct | Correct but short |
| 2 | Incomplete | Correct | Mostly correct |
| 3 | Correct | Correct | Correct |
| 4 | Correct | Correct | Incomplete |
| 5 | Correct | Correct | Correct |
| 6 | Correct | Wrong on a key point | Correct |
| 7 | Incomplete, one mistake | Incomplete | Partly wrong |
| 8 | Correct | Mostly correct | Does not answer the question |
| 9 | Correct, one wrong detail | Correct, one wrong detail | Partly wrong |

GPT-4.1 mini gave more complete answers overall. Llama 3.2 did well on simple questions, and was right on question 6 where the Swarm version was wrong. It was weakest on the third paper (questions 7 to 9). The local version also differs in design, so this does not compare the models alone.

## Answers from Llama 3.2 3B

These are the exact answers from the local chatbot to the same nine questions.

1.

   > TraceLab collects data from Claude Code and Codex, two coding agents. The collected data includes token counts, model usage, session information, user messages, and metadata.

   **Check:** Correct but short. It leaves out the size of the data.

2.

   > According to the passage, tool calls in coding agent workloads have the following characteristics:
   >
   > * Popularity: The most common tool is command execution for both models, followed by file operations such as Read and Edit. For Claude, the top three tools account for over 80% of calls, while for Codex they account for 95%.
   > * Latency: Tool call latency varies significantly, with a strong long tail. For example, file operations are mostly short, on the order of milliseconds to seconds, while Agent and AskUserQuestion can take minutes to finish. The average tool-call latency is 16.8s, but latency depends heavily on tool type.
   > * Latency variation: There is significant variation within each tool type, and tool type alone is insufficient for predicting tool-call latency. The large variation within each tool type suggests using semantic information about the requested operation, together with recent latency history.

   **Check:** Mostly correct. The popularity figures and the average latency match the paper. It does not say that the few calls longer than 1 minute take most of the total time.

3.

   > According to the passage (pdf\Characterizing_Coding_Agent_Workloads_for_LLM _Serving.pdf p.11), the prefix cache hit rate is consistently high overall, with both Claude and Codex serving about 96% of prompt tokens from the prefix cache.
   >
   > Most cache misses occur due to long gaps in human inactivity, causing a large fresh prefill. Specifically, at step 28, a cache miss occurs due to 10 minutes of human inactivity, causing a large fresh prefill.

   **Check:** Correct. It rounds 95.7% to 96%.

4.

   > The quantization scheme proposed for integer-arithmetic-only inference is described in Equation (1) as: r = S(q − Z), where r is the real value, q is the quantized value, S and Z are constants, and r is the real value.

   **Check:** Incomplete. The formula is correct, but it does not mention the 8-bit weights and activations or the 32-bit biases.

5.

   > Training with simulated quantization works by simulating the effects of quantization in the forward pass of training, while still performing backpropagation as usual. This is done by inserting fake quantization TensorFlow operations into the training graph, and by storing all weights and biases in floating-point arithmetic, allowing them to be easily nudged by small amounts. The goal is to mimic the behavior of quantized inference, without actually quantizing the weights during training.

   **Check:** Correct.

6.

   > According to the passage (pdf\Quantization_and_training_of NN_for_efficient_int_arth_only_ref_ref.pdf p.6), integer-only quantized MobileNets achieve higher accuracies than floating-point MobileNets given the same run-time, with a substantial accuracy gap (∼ 10%) for Snapdragon 835 LITTLE cores at a latency of 33ms.

   **Check:** Correct. The file name in the citation is slightly wrong.

7.

   > According to the passages, the following workloads and hardware systems are used to characterize agentic AI execution:
   >
   > * Five representative agentic AI workloads:
   >   1. Information seeking
   >   2. Formal mathematics
   >   3. Command-line task execution
   >   4. Algorithmic optimization
   >   5. The Web-Augmented Agent (a serial, single-step pipeline for retrieval-augmented question answer components)
   > * Two hardware systems:
   >   1. Sys 1: Intel x86 with DDR5 512 GB memory and NVIDIA H200 GPU
   >   2. Sys 2: 72-core NVIDIA Grace with LPDDR5X 480 GB memory and NVIDIA GH200 GPU

   **Check:** Partly wrong. The hardware is correct, but the list mixes four application areas with one workload name. It does not name the other four agents.

8.

   > According to the passage (pdf\Towards_Understanding_and_Analyzing_Agentic_AI.pdf p.0), even when LLM inference accounts for 87% of Deep Search latency, tools can consume over 70% of host CPU time, compared with just 27% for vLLM serving.

   **Check:** Does not answer the question. The figures are about CPU time, not latency. The paper says tools can take more than half of the end-to-end latency.

9.

   > According to the passage (pdf\Towards_Understanding_and_Analyzing_Agentic_AI.pdf p.6), at least 8 CPU cores per GPU are enough to keep good throughput in agentic AI serving, as shown in Figure 6(d,e), where the Theorem-Proving Agent meets the throughput target at just 62% GPU utilization with 8 cores.

   **Check:** Partly wrong. 8 cores are enough only for some workloads. Across all five workloads the paper gives 8 to 32 cores per GPU.
