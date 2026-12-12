# Josh Dilipkumar Patel

**Machine learning engineer** · Coding agents, retrieval systems and applied ML

[LinkedIn](https://www.linkedin.com/in/josh-d-patel/) &nbsp; / &nbsp; [Kaggle](https://www.kaggle.com/joshdilipkumarpatel) &nbsp; / &nbsp; [Gemma 4 paper](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1794504315123) &nbsp; / &nbsp; [Dark Fleet report](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/releases/download/round-2/Dark_Fleet_Josh_Patel.pdf)

I build ML systems and the tests that tell me when they’re wrong. Lately, I’ve been investigating why a coding agent’s evaluator rejected correct patches and how to recognise ship behaviour when tracking data is incomplete.

## Featured work

### [Gemma 4 · Debugging a 31B coding agent](https://github.com/JoshDilipkumarPatel/Gemma-4-Developer-Agent-Competition-Google)

My local evaluator accepted **52 of 129** known-good patches. The competition container accepted **127**. That gap became the starting point for my Google Gemma 4 Developer Agent paper, *Measuring a Measuring Instrument*.

I built `content-scout`, a Python code locator that combines BM25 search with syntax trees. It found the reference file in the **top three for 31 of 35 tasks**. I then tested a three-stage agent that used a LoRA adapter only for editing. On the same development cohort, tasks with repeated edit errors fell from 14 to 1 compared with the global adapter.

[Read the paper](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1794504315123) · [Run the locator on Kaggle](https://www.kaggle.com/code/joshdilipkumarpatel/gemma-4-debugging-a-31b-coding-agent) · [Explore the architecture](https://joshdilipkumarpatel.github.io/Gemma-4-Developer-Agent-Competition-Google/)

### [Dark Fleet · 5th place in ML Challenge Round 2](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2)

My team classified **15,000 ships across 18 behaviours** in the Bay of Bengal using noisy training reports from the Arabian Sea. An early model called 143 of 184 waiting ships anchored. We split the problem into estimating how many ships belonged to each class and ranking which ships fit it best.

We used motion patterns and encounters across 40,000 Bay tracks to adapt those estimates. Our public macro-F1 rose from **0.2964 to 0.4361**. Our final leaderboard score was **0.4352**.

[Verified notebook](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/blob/main/Dark_Fleet_v4.ipynb) · [Kaggle walkthrough](https://www.kaggle.com/code/joshdilipkumarpatel/dark-fleet-5th-place-in-ais-classification) · [Five-page report](https://github.com/JoshDilipkumarPatel/Dark-Fleet-Round-2/releases/download/round-2/Dark_Fleet_Josh_Patel.pdf)

## ML engineering at [Nexvia](https://github.com/JoshDilipkumarPatel/Nexvia-Internship)

During my AI/ML engineering internship, I worked on two systems for ranking products and flagging suspicious transactions.

- **Recommendations.** I built a two-tower retrieval model with TensorFlow Recommenders, indexed candidate embeddings in FAISS and reranked them with DCN-v2. The retrieval stage achieved **0.966 validation Recall@100**.
- **Fraud detection.** I combined transaction-level XGBoost scores with GraphSAGE signals from shared devices and IP addresses. I used precision-recall AUC to evaluate performance on rare fraud cases.

## Retrieval and evaluation

I studied whether 4-bit quantization changes how faithfully a language model uses retrieved evidence. I compared FP16 and INT4 Llama 3 on **1,000 paired RAGTruth queries**, keeping retrieval, chunking and decoding fixed. I ran generation and evaluation in separate stages to fit within 16 GB of GPU memory.

| Project | What I built |
|:--|:--|
| [Enterprise RAG](https://github.com/JoshDilipkumarPatel/Enterprise-RAG-Intelligence-Challenge) | A search pipeline that checks document permissions before retrieval and tests both ranking quality and access control. |
| [Offline RAG](https://github.com/JoshDilipkumarPatel/Local-Retrieval-Augmented-Text-Generation) | Local question answering with sentence embeddings, FAISS and a transformer running without an external API. |
| [Story Recall](https://github.com/JoshDilipkumarPatel/Story-Recall-Bot-Using-Narrative-Memory-System) | A narrative memory system where older details fade and frequently recalled events gain priority. |

## More projects

- [Forecasting API](https://github.com/JoshDilipkumarPatel/End-to-End-Time-Series-Forecasting-System-with-API) · Compare four model families per state and serve eight-week beverage sales forecasts through FastAPI.
- [Sales forecasting](https://github.com/JoshDilipkumarPatel/Time-Series-Sales-Forecasting) · Model seasonal demand with LightGBM, lag features and time-aware validation.
- [Video super-resolution](https://github.com/JoshDilipkumarPatel/Video-Conversion-from-SD-to-HD-using-Diffusion-Model) · Upscale SD footage with diffusion models and reduce flicker between frames.
- [CI/CD for a Java application](https://github.com/JoshDilipkumarPatel/Cloud-Project) · Automate builds and deployments with Jenkins, Docker and Kubernetes.

---

If you’re working on agent evaluation, retrieval or applied ML, [I’d love to hear from you](https://www.linkedin.com/in/josh-d-patel/).
