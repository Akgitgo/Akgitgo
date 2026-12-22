# GitHub README updates for Arya Kulkarni

Prepared 22 December 2026 for the HypeOn AI and GetSeen applications.

Your correct GitHub profile is https://github.com/Akgitgo
(github.com/Akgitgoand returns "Page not found" — do not use it anywhere.)

Do these in order. Total time: about 30-45 minutes, most of it recording two short demo GIFs.

---

## 0. Two things to verify before pasting anything

1. **LinkedIn URL.** Your resume says `linkedin.com/in/arya-kulkarni-ak4321`; your GitHub profile README says `linkedin.com/in/arya-kulkarni-4321`. Open both, keep the one that loads your profile, and use it in the drafts below where you see `YOUR-LINKEDIN`.
2. **JARVIS model wording.** Your resume says the six agents are powered by Claude Sonnet; your portfolio says GPT-4o intent classification with a 6-agent Paperclip backend. In the JARVIS draft below I wrote it neutrally ("LLM-powered agents"). If one is clearly correct, swap in that name — recruiters do cross-check resume vs. GitHub vs. portfolio.

---

## 1. Profile README (surgical edits ONLY — keep your design theme)

**Do not replace the whole file.** Your existing theme stays exactly as it is:
the banner/assets, the numbered sections (`01` Current Focus through `06` Contact),
the architecture diagrams, and the GitHub Activity automation. Only two small
edits inside your existing structure:

### Edit A — add your two current roles to `04 · Experience`

Where: open https://github.com/Akgitgo/Akgitgo , open `README.md`, pencil icon.
Find the `### \`04\` · Experience` section and paste these two entries **above**
the Webfudge entry, in the same style as the existing ones:

```markdown
- **Fellow, AI and Application Development — MCCIA Pune** *(Jul 2026 – Present)*

  Implemented and deployed a RAG chatbot on a remote server over organisational
  knowledge sources; automated TDS/Tally financial reconciliation with Python
  (Pandas), processing 400–500 records per run at ~85% automated matching and
  reducing manual audit time by 60%.

- **AI and Automation Engineer (Remote) — Neurology Legal Consulting Inc, USA** *(Jan 2026 – May 2026)*

  Built Python + Claude API pipelines structuring unstructured medical records,
  cutting manual case review and preparation time by ~70%, with validation
  across 100+ generated reports ensuring 100% traceability.

```

### Edit B — add your portfolio link to `06 · Contact`

In the same file, in the `06 · Contact` list, add one line (keep the others):

```markdown
- **Portfolio:** [kulkarniaryaportfolio.vercel.app](https://kulkarniaryaportfolio.vercel.app/)
```

Then commit. Nothing else in the profile README changes.

### Sidebar (separate from the README theme)

On your profile page click **Edit profile**, set Bio to
`AI Engineer · RAG & agentic systems · React/TypeScript`, Website to
`https://kulkarniaryaportfolio.vercel.app/`, and Location to `Pune, India`. Save.
This only fills empty sidebar fields; it does not touch your README design.

---

## 2. Pin order (2 minutes, do this right after the profile README)

### Where

On https://github.com/Akgitgo click **Customize your pins**, tick these six, and drag them into this order. This order works for both HypeOn and GetSeen:

1. AIPersona
2. Jarvis_Assistant
3. Veda_AI
4. Agentic-video-generation-pipeline
5. rag_project
6. SentinelAI

(Unpin dentist-assistant for now — it is JavaScript, has no demo, and dilutes the AI story. Note: your profile README section `02 · Selected Projects` says it is drawn from your six pinned repositories and lists DentAssist Pro as #6 — if you change the pins, either keep dentist-assistant pinned to match, or update that one project entry in the same style. Your call; the theme does not need to change either way.)

Also add a one-line description + website to each pinned repo: open the repo, click the gear icon next to "About", paste a one-line description in your existing style, and add the live URL where one exists (Veda_AI, brahmo-india-legal, Portfolio_new).

---

## 3. AIPersona README — new top section

### Where to paste it

1. Go to https://github.com/Akgitgo/AIPersona and open `README.md`, click the pencil (Edit) icon.
2. Paste the block below at the **very top**, above everything already there. Keep your existing setup/usage sections below it — do not delete them.
3. Record a 20–30 second screen capture of a voice/chat exchange, save it as a GIF, then in the GitHub editor drag the GIF file into the text area where the placeholder line is. GitHub uploads it and inserts the markdown for you. Delete the placeholder line afterwards.
4. Commit changes.

### Paste this at the top

```markdown
# AIPersona — RAG-Grounded Voice & Chat AI Representative

A production-style AI representative that answers questions about a person or
business from their own documents — by voice or chat — with grounded,
citation-backed responses instead of hallucinations.

<!-- DEMO: drag a 20-30s demo GIF of a voice/chat exchange here, then delete this line -->

## Highlights

- **Sub-700ms response latency** for voice interactions
- **RAG-grounded answers** with Qdrant MMR retrieval over embedded source documents
- **Query reformulation** with Claude Haiku; OpenAI embeddings for indexing
- **Voice stack:** Vapi + Deepgram (speech-to-text) + ElevenLabs (text-to-speech)
- **Cal.com booking** integrated into the conversation flow
- **Measured quality:** a 25-question hallucination evaluation set run against the pipeline

## Stack

FastAPI · Next.js · Qdrant · Claude API · OpenAI embeddings · Vapi · Deepgram · ElevenLabs · Cal.com

## How it works

1. Source documents are chunked, embedded, and indexed in Qdrant.
2. Incoming questions are reformulated for retrieval, then matched with MMR
   (maximal marginal relevance) to keep context diverse and on-topic.
3. The LLM answers only from retrieved context; the evaluation set checks
   that it refuses or hedges instead of inventing facts.

Setup and usage instructions are below.
```

---

## 4. JARVIS README — new top section

### Where to paste it

1. Go to https://github.com/Akgitgo/Jarvis_Assistant and open `README.md`, click the pencil (Edit) icon.
2. Paste the block below at the **very top**, above everything already there. Keep your existing setup section below it.
3. This one especially needs a visual: record 20–30 seconds of hand-gesture control + a voice command, save as GIF, drag it into the editor at the placeholder line, delete the placeholder.
4. Commit changes.

### Paste this at the top

```markdown
# JARVIS — Multimodal AI Workspace

A desktop workspace you control with your voice and your hands: 60 FPS
MediaPipe hand tracking and voice commands drive a 6-agent LLM backend,
synced in real time over Redis and Socket.IO.

<!-- DEMO: drag a 20-30s demo GIF of gesture + voice control here, then delete this line -->

## Highlights

- **60 FPS hand-gesture tracking** with MediaPipe, mapped to workspace actions
- **Voice command routing** with LLM intent classification
- **6 specialised agents** coordinated through a FastAPI orchestrator
- **Real-time state sync** over Redis + Socket.IO between the tracking
  pipeline, backend, and React/Three.js HUD
- **Obsidian sync** so notes and tasks stay connected to the workspace
- Cuts manual desktop interaction by ~70% in everyday use

## Stack

Python · FastAPI · React · TypeScript · Three.js · MediaPipe · Redis · Socket.IO · LLM APIs

## Architecture

- **Perception:** Python + MediaPipe processes the camera stream and emits
  gesture events; voice input is transcribed and classified by intent.
- **Orchestration:** a FastAPI backend routes each command to one of six
  specialised agents and publishes state changes to Redis.
- **Interface:** a React + TypeScript HUD (Three.js) subscribes over
  Socket.IO and renders live workspace state with low-latency updates.

Setup instructions are below.
```

---

## 5. Resume header fix (1 minute)

Wherever you edit your resume, change the header line to include both links and drop "AI Intern":

- Headline for HypeOn: `AI Engineer | Python, FastAPI, LLM/RAG Pipelines`
- Headline for GetSeen: `Full-Stack AI Engineer | React, Next.js, TypeScript, LLM Integration`
- Contact line add: `github.com/Akgitgo · kulkarniaryaportfolio.vercel.app`
- Add `Next.js` to your Frontend skills (Veda_AI and brahmo-india-legal are your proof).
- Remove the duplicated skills (RAG, Prompt Engineering, Flask each appear twice).

---

## Checklist before you hit Apply

- [ ] Correct GitHub URL (Akgitgo) on resume and in both application forms
- [ ] LinkedIn URL verified and consistent everywhere
- [ ] Profile README: MCCIA + Neurology entries added to 04 Experience, portfolio added to 06 Contact, theme untouched; sidebar bio/website/location set
- [ ] Six pins in the order above; dentist-assistant unpinned
- [ ] Demo GIF at the top of AIPersona and Jarvis_Assistant READMEs
- [ ] Resume headline + GitHub/portfolio in header; Next.js added; duplicates removed
- [ ] HypeOn application leads with AIPersona + deployed RAG chatbot
- [ ] GetSeen application leads with Veda_AI (live) + React dashboard work
