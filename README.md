<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Akgitgo/Akgitgo/main/assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Akgitgo/Akgitgo/main/assets/hero-light.svg" />
  <img src="https://raw.githubusercontent.com/Akgitgo/Akgitgo/main/assets/hero-light.svg" width="100%" alt="Arya Kulkarni — AI Engineer, Generative AI, Agentic Systems, and Software Engineering" />
</picture>

<br/>

I am **Arya Kulkarni**, a 2026 B.Tech Electronics & Telecommunication Engineering graduate from VIIT Pune, focused on **AI Engineering, Generative AI, Agentic Systems, and Full-Stack Software Engineering**.

I build practical, verifiable AI systems—from multi-agent orchestration loops and deterministic evaluation harnesses to low-latency voice/RAG pipelines and production web interfaces.

[GitHub](https://github.com/Akgitgo) · [LinkedIn](https://www.linkedin.com/in/arya-kulkarni-4321) · [Repositories](https://github.com/Akgitgo?tab=repositories)

---

### `01` · Current Focus

- **Agentic & Multi-Step Systems** — Designing stateful `LangGraph` workflows with self-healing retry loops, structured tool use, and observable execution traces.
- **Grounded RAG & Multimodal AI** — Engineering retrieval pipelines (`Qdrant`, `FAISS`, `ChromaDB`), real-time voice interfaces, and vision-based document/handwriting analysis (`Gemini 2.5 Flash`).
- **Deterministic AI Evaluation** — Building local audit tooling and regression gates so agent behavior is tested against concrete evidence before shipping.
- **Full-Stack Product Engineering** — Packaging AI pipelines behind clean `FastAPI`, `Next.js`, `TypeScript`, `Redis`, and `Docker` services.

---

### `02` · Selected Projects

> Drawn directly from my six pinned repositories.

#### 1. [Agentic Video Generation Pipeline](https://github.com/Akgitgo/Agentic-video-generation-pipeline)
**Problem:** Turning raw event photography and a creative brief into a finished video reel usually requires manual storyboarding, scripting, and repeated compilation debugging.  
**What I built:** A `LangGraph` multi-agent pipeline (`intent_parser` → `image_analyser` → `storyboard_writer` → `script_generator` → `compiler_fixer` → `renderer`) that inspects imagery, retrieves style context via a local RAG vector store, self-heals compilation errors in a bounded retry loop, and renders a video reel with `Remotion`. Includes an offline mock mode and `pytest` suite.  
`Python` · `LangGraph` · `Remotion` · `RAG` · `pytest`

<details>
<summary>Architecture &amp; pipeline flow</summary>

```text
intent_parser -> image_analyser -> storyboard_writer -> script_generator
                                                              |
                                                              v
                                                       compiler_fixer ---(success)--> renderer -> END
                                                         ^        |
                                          (retries left) |        v (retries exhausted)
                                                         +--- failure_report -> END
```

</details>

---

#### 2. [SentinelAI](https://github.com/Akgitgo/SentinelAI)
**Problem:** AI agent repositories often lack reproducible, evidence-backed quality gates and rely on opaque or manual spot-checks.  
**What I built:** An evidence-first Python CLI (`sentinel-ai`) that scans local AI projects, loads an explicit `sentinel.toml` contract alongside JSONL test cases, runs configured targets deterministically across correctness, grounding, tool use, security, cost, and latency, and produces regression baselines plus JSON/Markdown evidence reports (`DETECTED`, `INFERRED`, `UNVERIFIED`).  
`Python 3.11+` · `CLI` · `Deterministic Evals` · `Tracing` · `GitHub Actions`

<details>
<summary>CLI workflow &amp; modules</summary>

- Commands: `init`, `audit`, `test`, `baseline`, `report`, `trace`, `compare`
- Core engine: `scanner.py` (signal detection), `evaluators.py` (deterministic checks), `policy.py` (regression gates), `tracing.py` (trace capture & redaction)
- Ships with `examples/sentinel_demo_agent` and `examples/reliable_demo_agent`

</details>

---

#### 3. [AIPersona](https://github.com/Akgitgo/AIPersona)
**Problem:** Early screening conversations are repetitive, and generic LLM wrappers frequently hallucinate credentials or disconnect conversation from interview scheduling.  
**What I built:** A RAG-grounded voice and chat representative backed by `FastAPI` and `Next.js`. Indexes resume and repository evidence in `Qdrant` (MMR retrieval with `Claude Haiku` query reformulation and `OpenAI` embeddings), integrates `Vapi`, `Deepgram` STT, and `ElevenLabs` TTS for sub-700ms first-response latency, books slots via `Cal.com`, and validates responses with a 25-question hallucination evaluation set.  
`Python` · `FastAPI` · `Next.js` · `Qdrant` · `Vapi` · `Docker`

<details>
<summary>System flow &amp; reliability controls</summary>

```text
Phone Call (Vapi / Deepgram / ElevenLabs) or Next.js SSE Chat
        │
        ▼
FastAPI Backend
  ├──► RAG Pipeline (Claude Haiku -> OpenAI Embeddings -> Qdrant MMR + confidence gating)
  └──► Cal.com API (Real-time slot lookup & booking confirmation)
```

</details>

---

#### 4. [Veda AI](https://github.com/Akgitgo/Veda_AI) · [Live App ↗](https://veda-ai-zeta-six.vercel.app)
**Problem:** Reviewing handwritten answer sheets is time-consuming, especially when students answer questions out of sequence or across multiple pages.  
**What I built:** A stateless `Next.js` assessment workspace powered by `Gemini 2.5 Flash` and client-side PDF rasterization (`pdfjs-dist`). Runs a three-stage `/api/process` pipeline—question extraction, normalized `box_2d` handwritten answer-region detection with transcription, and content-based mapping/grading—paired with a zoomable viewer that highlights exact answer blocks on click.  
`TypeScript` · `Next.js 15` · `Gemini 2.5 Flash` · `pdfjs-dist` · `Tailwind CSS`

<details>
<summary>Three-stage processing pipeline</summary>

1. **Client-side rasterization:** Converts uploaded question papers and answer sheets to page images in-browser via `pdfjs-dist` with zero server database state.
2. **Vision extraction &amp; detection:** Preserves printed question structure (`11(a)`, `11(b)`) and locates handwritten answer regions using normalized `box_2d` coordinates.
3. **Content-based mapping &amp; grading:** Links out-of-order or multi-page answers to questions by content and renders score badges with interactive region highlights.

</details>

---

#### 5. [JARVIS Assistant](https://github.com/Akgitgo/Jarvis_Assistant)
**Problem:** Navigating large personal knowledge graphs and delegating tasks to coding agents requires constant switching across browsers, editors, and terminals.  
**What I built:** A multi-surface AR and voice-controlled AI workspace combining a `React` + `Three.js` + `MediaPipe` hand-tracking HUD, `Web Speech API` / `Whisper` voice command routing, a `FastAPI` + `Socket.IO` + `Redis` orchestrator, an `Obsidian` plugin that highlights graph nodes and writes agent outputs back to `.md` notes, and a unified `JARVIS` CLI (`doctor`, `init`, `start`).  
`TypeScript` · `Python` · `React` · `Three.js` · `MediaPipe` · `FastAPI` · `Redis`

<details>
<summary>Multi-surface workspace components</summary>

- **Browser HUD (`React` + `Vite`):** `MediaPipe` hand tracking, `Three.js` 3D fingertip trail canvas, voice transcript & agent status overlay
- **Orchestrator (`FastAPI` + `Socket.IO` + `Redis`):** `/voice/parse` intent extraction, `/jarvis` real-time event bus, task replay & Paperclip agent delegation
- **Obsidian Plugin:** `graph-injector.ts` node selection on `POINT`/`OPEN_PALM` gestures and `note-writer.ts` markdown sync via REST API

</details>

---

#### 6. [DentAssist Pro](https://github.com/Akgitgo/dentist-assistant)
**Problem:** Independent dental clinics need a straightforward portal for patient self-booking, online payments, and staff scheduling without enterprise SaaS complexity.  
**What I built:** A full-stack clinic SaaS built with `Next.js 14`, `Firebase Auth` (Google OAuth), `Firestore`, and `Stripe Elements` with webhook payment sync—supporting a 3-step appointment booking flow, patient profile/medical-note management, and an admin panel for schedules and review moderation.  
`JavaScript` · `Next.js 14` · `Firebase` · `Stripe` · `Tailwind CSS`

---

### `03` · Technical Toolkit

- **Languages:** `Python` · `TypeScript` · `JavaScript` · `C++` · `SQL`
- **AI, GenAI &amp; Agents:** `Gemini API` · `LangChain` · `LangGraph` · `Qdrant` · `FAISS` · `ChromaDB` · `Ollama` · `Faster-Whisper` · `MediaPipe` · `Vapi` · `Deepgram` · `ElevenLabs`
- **Backend &amp; Data:** `FastAPI` · `Flask` · `Node.js` · `Socket.IO` · `Redis` · `PostgreSQL` · `Firebase / Firestore` · `Supabase`
- **Frontend &amp; Media:** `Next.js` · `React` · `Tailwind CSS` · `Three.js` · `Remotion` · `PDF.js`
- **Engineering &amp; Tooling:** `Docker` · `GitHub Actions` · `pytest` · `Stripe` · `Git`

---

### `04` · Experience

- **Web Development Intern — Webfudge** *(2025)*  
  Built a web-based CRM platform to structure lead tracking and replace manual spreadsheet-based workflows.

- **Data Analyst Intern — Raam Group (Mercedes-Benz)** *(2025)*  
  Analyzed dealership operational datasets to generate business insights and support internal reporting.

---

### `05` · GitHub Activity

> Automated via GitHub Actions directly inside this repository (`output` branch) using native GitHub API data—no external stats servers.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Akgitgo/Akgitgo/output/telemetry-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Akgitgo/Akgitgo/output/telemetry-light.svg" />
  <img src="https://raw.githubusercontent.com/Akgitgo/Akgitgo/output/telemetry-light.svg" width="100%" alt="GitHub engineering telemetry: contributions, 16-week cadence, and language footprint" />
</picture>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Akgitgo/Akgitgo/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Akgitgo/Akgitgo/output/github-contribution-grid-snake.svg" />
  <img src="https://raw.githubusercontent.com/Akgitgo/Akgitgo/output/github-contribution-grid-snake.svg" width="100%" alt="Contribution graph snake animation for Akgitgo" />
</picture>

---

### `06` · Contact

- **LinkedIn:** [linkedin.com/in/arya-kulkarni-4321](https://www.linkedin.com/in/arya-kulkarni-4321)
- **GitHub:** [github.com/Akgitgo](https://github.com/Akgitgo)
- **Portfolio Projects (Source):** [AryaGPT](https://github.com/Akgitgo/aryagpt) · [Portfolio](https://github.com/Akgitgo/Portfolio_new)
