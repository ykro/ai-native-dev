# Week 1: Foundations & Terminology

Welcome to the first week of the **AI Native Dev** course. This week focuses on establishing the core terminology, understanding the "AI Native" toolchain, and mastering basic prompt engineering strategies.

## Topics Covered

*   **Terminology**: LLM Internals (Tokens, Context Window), Transformer Architecture, and Key Concepts (Hallucinations, Stochasticity).
*   **Models**: Gemini 3.8 Flash for apps; Gemini 4 Neon, Gemini 4 Carbon, Claude Opus 5.5 and GPT-6.2 Sol for coding agents.
*   **Prompt Engineering**: Moving from basic Zero-Shot to advanced ReAct loops and Chain-of-Thought.

## The AI Native Toolchain
*   **Claude Code (Anthropic)**: The "Deep Thinker" for reasoning and architecture.
*   **Antigravity (Google DeepMind)**: The "Agentic Engineer" for execution and file manipulation.
*   **Cursor**: The "AI-Native IDE" for speed, polish, and vibe coding.
*   **Codex (OpenAI)**: Terminal agent for coding tasks and test runs.
*   **Gemini CLI** and **OpenCode**: Terminal utilities for quick prototyping and API testing, without IDE overhead.

## Prompting Strategies
We cover 9 specific phases of interaction with LLMs, moving from basic to advanced:
1.  **Zero-Shot**
2.  **Few-Shot (K-Shot)**
3.  **Context-Augmented**
4.  **Chain of Thought (CoT)**
5.  **Tree of Thoughts (ToT)**
6.  **ReAct (Reasoning + Acting)**
7.  **Feedback Loops**
8.  **Explanation**
9.  **Verification**

## Directory Structure

### `pawsmatch/`
Contains the **Introduction Demo App** ("Tinder for Pets").
*   **Stack**: React, Vite, Tailwind CSS, Framer Motion.
*   **Features**: Glassmorphism UI, Zero-latency swiping (pre-fetch stack).
*   **Goal**: This is the reference app you will re-build in the Weekly Project using a *different* stack.

### `prompts/`
Contains the **Prompt Library**.
*   **`prompts.md`**: A comprehensive markdown file detailing the 9 phases of interaction. It includes exact prompts used to build the PawsMatch app, serving as a practical reference for your own workflows.

### `slides/`
Contains the **Course Materials**.
*   **`slides.md`**: The lecture slides in MARP Markdown format. Cover all theoretical concepts, diagrams, and project requirements.

## The Challenge

**Objective**: Re-build the PawsMatch demo app with a **different stack** from the demo, keeping React (for example Next.js instead of Vite, or another styling or state library). The auto-grader renders your React root component, so a non-React version (Vue, Svelte) cannot be graded; build one only as extra practice.

**Definition of Done**:
- [ ] Project compiles/runs without errors (`npm run build`).
- [ ] Pet cards show name, photo and bio, with several pets (not one static profile).
- [ ] Swiping right "Likes", swiping left "Passes" (buttons for both actions too).
- [ ] Liking a pet shows a clear adoption confirmation.
- [ ] The user never hits a dead end: either the stack refills itself (like the demo) or, if it can run out, a clean empty state offers to restart.
- [ ] Pets are fetched from Dog CEO API + merged with local JSON.
- [ ] **Pre-fetch buffer** is implemented (no loading between swipes).
- [ ] Responsive mobile-first design.
- [ ] README.md documents the new stack and how to run it.

**Constraints**:
1.  **Functionality**: Must have 100% feature parity.
2.  **Design**: Must look *exactly* the same (Glassmorphism).

## Resources
*   [The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/)
*   [The Rise of the AI Engineer (swyx)](https://www.latent.space/p/ai-engineer)
*   [Chain-of-Thought Prompting Elicits Reasoning](https://arxiv.org/abs/2201.11903)
*   [Building LLM Applications for Production](https://huyenchip.com/2023/04/11/llm-engineering.html)
*   [A Guide to Claude Code 2.0 (Sankalp)](https://sankalp.bearblog.dev/my-experience-with-claude-code-20-and-how-to-get-better-at-using-coding-agents/)

Good luck!
