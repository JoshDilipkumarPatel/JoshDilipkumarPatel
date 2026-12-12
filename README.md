![Josh Dilipkumar Patel · build. measure. iterate. ship.](assets/whoami.png)

<p align="center">
  <strong>Applied AI/ML Engineer</strong> | Agentic AI, LLMs &amp; RAG Systems<br/>
  Fine-Tuning, Model Evaluation &amp; Backend Engineering | <strong>VIT Vellore ’26</strong>
</p>


<p align="center">
  <a href="https://www.linkedin.com/in/josh-d-patel/"><b>LinkedIn</b></a> &nbsp; · &nbsp;
  <a href="https://www.kaggle.com/joshdilipkumarpatel"><b>Kaggle</b></a> &nbsp; · &nbsp;
  <a href="https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1794504315123"><b>Paper</b></a> &nbsp; · &nbsp;
  <a href="https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/releases/download/round-2/Dark_Fleet_Josh_Patel.pdf"><b>Report</b></a>
</p>

I build ML systems and test where they break. At Nexvia, I worked on recommendations and fraud detection. My recent work looks at how coding agents locate bugs and how well ship classifiers generalize across regions.

## Featured work

[![Gemma 4 · Debugging a 31B coding agent](assets/agent.png)](https://github.com/JoshDilipkumarPatel/Gemma-4-Developer-Agent-Competition-Google)

My local evaluator accepted **52 of 129** known-good patches. The competition container accepted **127**. That gap became the starting point for my Google Gemma 4 Developer Agent paper, *Measuring a Measuring Instrument*.

I built `content-scout` to find code using BM25 and Python syntax trees. It ranked the right file in the **top three for 31 of 35 tasks**. On that same cohort, moving to a three-stage agent that used LoRA only for edits reduced tasks with repeated edit errors **from 14 to 1**.

[**Repository**](https://github.com/JoshDilipkumarPatel/Gemma-4-Developer-Agent-Competition-Google) · [Paper](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1794504315123) · [Kaggle demo](https://www.kaggle.com/code/joshdilipkumarpatel/gemma-4-debugging-a-31b-coding-agent) · [Architecture](https://joshdilipkumarpatel.github.io/Gemma-4-Developer-Agent-Competition-Google/)

[![Dark Fleet · 5th place in ML Challenge Round 2](assets/ship.png)](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2)

**5th place in Round 2** of the [Hack4Hack ML Challenge 2026](https://hack4hack.com/hackathons/ml-challenge-qg4o)

My team classified **15,000 ships across 18 behaviours** in the Bay of Bengal using noisy reports from the Arabian Sea. An early model called 143 of 184 waiting ships anchored. We split the problem into estimating class counts and ranking which ships fit each class best.

We used motion patterns and encounters across 40,000 Bay tracks to adapt those estimates. Our public macro-F1 rose from **0.2964 to 0.4361** with V4. V5 earned our best private macro-F1 of **0.4361**.

[**Repository**](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2) · [Notebook](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/blob/main/Dark_Fleet_v4.ipynb) · [Kaggle](https://www.kaggle.com/code/joshdilipkumarpatel/dark-fleet-5th-place-in-ais-classification) · [Report](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/releases/download/round-2/Dark_Fleet_Josh_Patel.pdf)

## ML engineering at [Nexvia](https://github.com/JoshDilipkumarPatel/Nexvia-Internship)

During my AI/ML engineering internship, I worked on two ranking problems.

**Recommendations**  ·  I built a two-tower retrieval model with TensorFlow Recommenders, indexed candidates in FAISS and reranked them with DCN-v2. The retrieval stage achieved **0.966 validation Recall@100**.

**Fraud detection**  ·  I combined transaction-level XGBoost scores with GraphSAGE signals from shared devices and IP addresses. I used precision-recall AUC to evaluate performance on rare fraud cases.

## Retrieval and evaluation

**How does 4-bit quantization affect faithfulness to retrieved evidence?** I compared FP16 and INT4 Llama 3 on **1,000 paired RAGTruth queries**, keeping retrieval, chunking and decoding fixed. Running generation and evaluation separately kept the experiment within 16 GB of GPU memory.

| Project | What I built |
|:--|:--|
| [Enterprise RAG](https://github.com/JoshDilipkumarPatel/Enterprise-RAG-Intelligence-Challenge) | I filtered documents by role before ranking them. The system passed **100% of access checks** in the project evaluation. |
| [Offline RAG](https://github.com/JoshDilipkumarPatel/Local-Retrieval-Augmented-Text-Generation) | Local question answering with sentence embeddings, FAISS and a transformer. |
| [Story Recall](https://github.com/JoshDilipkumarPatel/Story-Recall-Bot-Using-Narrative-Memory-System) | Narrative memory that prioritizes frequently recalled events as older details fade. |

<details>
<summary><strong>More projects</strong></summary>

- [Forecasting API](https://github.com/JoshDilipkumarPatel/End-to-End-Time-Series-Forecasting-System-with-API) · Compare four model families per state and serve eight-week beverage sales forecasts through FastAPI.
- [Sales forecasting](https://github.com/JoshDilipkumarPatel/Time-Series-Sales-Forecasting) · Model seasonal demand with LightGBM, lag features and time-aware validation.
- [Video super-resolution](https://github.com/JoshDilipkumarPatel/Video-Conversion-from-SD-to-HD-using-Diffusion-Model) · Upscale SD footage with diffusion models and reduce flicker between frames.
- [CI/CD for a Java application](https://github.com/JoshDilipkumarPatel/Cloud-Project) · Automate builds and deployments with Jenkins, Docker and Kubernetes.

</details>

<details>
<summary><strong><code>$ skills --list</code></strong></summary>

| Area | Tools I use |
|:--|:--|
| Agent development and serving | Google ADK, vLLM, QLoRA |
| Retrieval and ranking | BM25, FAISS, TensorFlow Recommenders |
| Model training | PyTorch, XGBoost, LightGBM |
| Backend and deployment | FastAPI, Docker, Jenkins, Kubernetes |

</details>

[![12 public projects by primary language. Python 7, Jupyter Notebook 3, Java 1, Dockerfile 1.](assets/activity.svg)](https://github.com/JoshDilipkumarPatel?tab=repositories)

---

I’m open to **applied AI/ML engineering roles** and research collaborations. [Reach me on LinkedIn](https://www.linkedin.com/in/josh-d-patel/).
