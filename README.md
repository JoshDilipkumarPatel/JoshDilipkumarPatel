![Josh Dilipkumar Patel · Applied AI/ML Engineer · Building measurable, hardware-efficient AI systems](assets/neural.svg)

<p align="center">
  <strong>Agentic AI, LLMs &amp; RAG Systems</strong> · Fine-Tuning &amp; Model Evaluation<br/>
  Backend Engineering · <strong>VIT Vellore ’26</strong>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/josh-d-patel/"><b>LinkedIn</b></a> &nbsp; · &nbsp;
  <a href="https://www.kaggle.com/joshdilipkumarpatel"><b>Kaggle</b></a> &nbsp; · &nbsp;
  <a href="https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1794504315123"><b>Research</b></a> &nbsp; · &nbsp;
  <a href="https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/releases/download/round-2/Dark_Fleet_Josh_Patel.pdf"><b>Report</b></a>
</p>

![5th place in Hack4Hack ML Challenge Round 2 · Google Gemma 4 31B agent research · AI/ML intern at Nexvia](assets/highlights.svg)

I build ML systems and test where they break. At [Nexvia](https://github.com/JoshDilipkumarPatel/Nexvia-Internship), I built a two-tower recommender that reached **0.966 validation Recall@100** and combined XGBoost with GraphSAGE to detect fraud across shared devices and IP addresses.

## Selected work

[![Gemma 4 · Coding agents](assets/gemma.svg)](https://github.com/JoshDilipkumarPatel/Gemma-4-Developer-Agent-Competition-Google)

My local evaluator accepted **52 of 129** known-good patches. The competition container accepted **127**. That gap led to my Google Gemma 4 paper, *Measuring a Measuring Instrument*.

I served the 31B model across four L4 GPUs with vLLM. My BM25 and syntax-tree retrieval tool ranked the right file in the **top three on 31 of 35 tasks**. Using LoRA only for edits in a three-stage agent cut the number of tasks with repeated edit errors from **14 to 1**.

[**Repository**](https://github.com/JoshDilipkumarPatel/Gemma-4-Developer-Agent-Competition-Google) · [Paper](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1794504315123) · [Kaggle demo](https://www.kaggle.com/code/joshdilipkumarpatel/gemma-4-debugging-a-31b-coding-agent) · [Architecture](https://joshdilipkumarpatel.github.io/Gemma-4-Developer-Agent-Competition-Google/)

[![Dark Fleet · Hack4Hack ML Challenge 2026 · 5th place in Round 2](assets/fleet.svg)](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2)

Our team placed **5th in Round 2** of the Hack4Hack ML Challenge. We trained on noisy Arabian Sea reports to classify **15,000 ships across 18 behaviours** in the Bay of Bengal.

When our model mistook 143 of 184 waiting ships for anchored ones, we separated class-count estimation from ship ranking. Public macro-F1 rose from **0.2964 to 0.4361** with V4. V5 earned our best private macro-F1 of **0.4361**.

[**Repository**](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2) · [Competition](https://hack4hack.com/hackathons/ml-challenge-qg4o) · [Notebook](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/blob/main/Dark_Fleet_v4.ipynb) · [Kaggle](https://www.kaggle.com/code/joshdilipkumarpatel/dark-fleet-5th-place-in-ais-classification) · [Report](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/releases/download/round-2/Dark_Fleet_Josh_Patel.pdf)

[![Enterprise RAG · Access control](assets/access.svg)](https://github.com/JoshDilipkumarPatel/Enterprise-RAG-Intelligence-Challenge)

I built a search service that checks document permissions **before retrieval**. It combines BM25 and TF-IDF ranking with a FastAPI backend. The system passed **100% of role-based access checks** in the project evaluation.

[**Repository and demo instructions**](https://github.com/JoshDilipkumarPatel/Enterprise-RAG-Intelligence-Challenge) · [Test suite](https://github.com/JoshDilipkumarPatel/Enterprise-RAG-Intelligence-Challenge#tests)

![Quantization research · FP16 and INT4](assets/precision.svg)

**Does 4-bit quantization change how faithfully a model uses retrieved evidence?** I compared FP16 and INT4 Llama 3 on 1,000 RAGTruth queries, producing **2,000 responses**. I held retrieval, chunking and decoding fixed and ran generation and evaluation separately to fit a single 16 GB GPU.

<details>
<summary><strong>More projects</strong></summary>

- [Forecasting API](https://github.com/JoshDilipkumarPatel/End-to-End-Time-Series-Forecasting-System-with-API) · Compare four model families per state and serve eight-week beverage sales forecasts through FastAPI.
- [Sales forecasting](https://github.com/JoshDilipkumarPatel/Time-Series-Sales-Forecasting) · Model seasonal demand with LightGBM, lag features and time-aware validation.
- [Video super-resolution](https://github.com/JoshDilipkumarPatel/Video-Conversion-from-SD-to-HD-using-Diffusion-Model) · Upscale SD footage with diffusion models and reduce flicker between frames.
- [CI/CD for a Java application](https://github.com/JoshDilipkumarPatel/Cloud-Project) · Automate builds and deployments with Jenkins, Docker and Kubernetes.
- [Offline RAG](https://github.com/JoshDilipkumarPatel/Local-Retrieval-Augmented-Text-Generation) · Local question answering with sentence embeddings, FAISS and a transformer.
- [Story Recall](https://github.com/JoshDilipkumarPatel/Story-Recall-Bot-Using-Narrative-Memory-System) · Narrative memory that prioritizes frequently recalled events as older details fade.

</details>

## Engineering toolkit

| Area | Tools I use |
|:--|:--|
| <img alt="" width="22" src="assets/ai.svg"> **AI &amp; agents** | PyTorch, Hugging Face, Google ADK, vLLM, QLoRA |
| <img alt="" width="22" src="assets/search.svg"> **Retrieval &amp; ML** | FAISS, BM25, TensorFlow Recommenders, XGBoost, LightGBM |
| <img alt="" width="22" src="assets/api.svg"> **Backend** | Python, FastAPI, REST APIs |
| <img alt="" width="22" src="assets/infra.svg"> **Infrastructure** | Docker, Kubernetes, Jenkins, Git |

## GitHub activity

[![Primary languages, recent pushes and my commits in public projects](assets/projects.svg)](https://github.com/JoshDilipkumarPatel?tab=repositories)

<sub>Updated daily · Excludes forks and this profile · Commit counts cover my contributions to each default branch.</sub>

---

<p align="center"><code>build. measure. iterate. ship.</code></p>

<p align="center">Open to <strong>applied AI/ML engineering roles</strong> and research collaborations.<br/>
<a href="https://www.linkedin.com/in/josh-d-patel/"><strong>Get in touch on LinkedIn</strong></a></p>
