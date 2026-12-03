---
marp: true
size: 16:9
paginate: true
math: mathjax
footer: 'AI Native Dev · Week 1 · The AI-Native Mindset · @adriancs.tech'
style: |
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');

  :root {
    --paper: #F8F7F4;
    --paper-deep: #EFECE6;
    --ink: #141820;
    --ink-soft: #3F4451;
    --muted: #6B7280;
    --accent: #D94E1F;
    --accent-soft: #FFF1EC;
    --rule: #E2DFD7;
    --code-bg: #141820;
  }

  section {
    background-color: var(--paper);
    color: var(--ink);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: 24px;
    line-height: 1.48;
    padding: 60px 76px 76px;
    justify-content: flex-start;
  }

  section::after {
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    color: var(--muted);
    right: 76px;
    bottom: 28px;
  }

  footer {
    font-family: 'JetBrains Mono', monospace;
    font-size: 14px;
    color: var(--muted);
    left: 76px;
    bottom: 28px;
    letter-spacing: 0.03em;
  }

  h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 46px;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.08;
    color: var(--ink);
    margin: 0 0 22px 0;
    padding-left: 22px;
    border-left: 9px solid var(--accent);
  }

  h2 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 30px;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--ink);
    margin: 12px 0 12px 0;
  }

  h3 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 24px;
    font-weight: 600;
    color: var(--accent);
    margin: 10px 0 8px 0;
  }

  p {
    color: var(--ink-soft);
    margin: 0 0 14px 0;
  }

  strong {
    color: var(--ink);
    font-weight: 600;
  }

  a {
    color: var(--accent);
    text-decoration: none;
    border-bottom: 1.5px solid var(--accent);
  }

  ul, ol {
    margin: 6px 0 14px 0;
    padding-left: 26px;
  }

  li {
    margin-bottom: 8px;
    color: var(--ink-soft);
  }

  li::marker {
    color: var(--accent);
    font-weight: 700;
  }

  blockquote {
    background: #FFFFFF;
    border-left: 5px solid var(--accent);
    border-radius: 0 14px 14px 0;
    margin: 16px 0;
    padding: 16px 24px;
    color: var(--ink);
    box-shadow: 0 8px 24px rgba(20, 24, 32, 0.05);
  }

  blockquote p {
    margin: 0;
    color: var(--ink);
  }

  code {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8em;
    background: var(--paper-deep);
    color: var(--ink);
    padding: 2px 7px;
    border-radius: 6px;
  }

  pre {
    background: var(--code-bg);
    color: #F3F4F6;
    border-radius: 14px;
    padding: 18px 22px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 12px 28px rgba(20, 24, 32, 0.14);
    margin: 12px 0;
    overflow: hidden;
  }

  pre code {
    background: transparent;
    color: #F3F4F6;
    padding: 0;
    font-size: 16.5px;
    line-height: 1.45;
  }

  table {
    display: table;
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: #FFFFFF;
    border: 1.5px solid var(--rule);
    border-radius: 14px;
    overflow: hidden;
    font-size: 20px;
    margin: 14px 0;
    box-shadow: 0 8px 24px rgba(20, 24, 32, 0.04);
  }

  th {
    background: #141820;
    color: #F8F7F4;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600;
    padding: 12px 16px;
    text-align: left;
  }

  td {
    border-top: 1px solid var(--rule);
    padding: 11px 16px;
    color: var(--ink-soft);
    text-align: left;
  }

  tr:nth-child(even) td {
    background: #FAF9F6;
  }

  /* Syntax highlight tokens: legibles sobre --code-bg */
  pre code .hljs-string, pre code .hljs-regexp, pre code .hljs-addition { color: #FFB27A; }
  pre code .hljs-comment, pre code .hljs-quote { color: #9AA3B2; }
  pre code .hljs-keyword, pre code .hljs-selector-tag { color: #8CC8FF; }
  pre code .hljs-number, pre code .hljs-literal, pre code .hljs-attr, pre code .hljs-operator, pre code .hljs-meta { color: #FFD479; }
  pre code .hljs-variable, pre code .hljs-symbol, pre code .hljs-property, pre code .hljs-type { color: #79C0FF; }
  pre code .hljs-title, pre code .hljs-built_in { color: #A5E6A0; }

  img {
    border-radius: 14px;
    box-shadow: 0 14px 34px rgba(20, 24, 32, 0.14);
  }

  /* Cover & Topic Dividers (Dark Ink Editorial) */
  section.lead {
    background: radial-gradient(circle at 86% 24%, rgba(217, 78, 31, 0.24) 0%, rgba(17, 21, 30, 0) 48%), #11151E;
    color: #F8F7F4;
    justify-content: center;
    padding: 76px 96px;
  }

  section.lead::before {
    content: "";
    display: block;
    width: 72px;
    height: 8px;
    background: var(--accent);
    border-radius: 4px;
    margin-bottom: 28px;
  }

  section.lead h1 {
    font-size: 72px;
    color: #F8F7F4;
    border-left: none;
    padding-left: 0;
    margin-bottom: 16px;
    line-height: 1.02;
  }

  section.lead h2 {
    font-size: 34px;
    color: var(--accent);
    margin: 0 0 22px 0;
  }

  section.lead h3, section.lead p {
    color: #B6BECC;
    font-size: 24px;
  }

  section.lead strong {
    color: #F8F7F4;
  }

  section.lead footer,
  section.lead::after {
    display: none;
  }

  /* Editorial Duel & Vector Diagram helpers */
  .duel {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
    margin-top: 18px;
  }
  .panel {
    border-radius: 16px;
    padding: 26px 30px;
  }
  .panel-muted {
    background: var(--paper-deep);
    border: 1.5px solid var(--rule);
  }
  .panel-accent {
    background: #FFFFFF;
    border: 2px solid var(--accent);
    box-shadow: 0 14px 36px rgba(20, 24, 32, 0.07);
  }
  .panel-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 12px;
  }
  .panel-muted .panel-tag { color: var(--muted); }
  .panel-accent .panel-tag { color: var(--accent); }
  .takeaway {
    margin-top: 24px;
    padding: 18px 26px;
    border-radius: 14px;
    background: #11151E;
    color: #F8F7F4;
    font-size: 22px;
    font-weight: 500;
  }
  .takeaway strong { color: #FF8C66; }

  /* Q4 2026 Update Badge & Callout */
  .update-badge {
    position: absolute;
    top: 30px;
    right: 76px;
    background: var(--accent);
    color: #FFFFFF;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 6px 14px;
    border-radius: 999px;
    box-shadow: 0 6px 16px rgba(20, 24, 32, 0.14);
  }
  .update-box {
    margin-top: 16px;
    padding: 14px 20px;
    border-radius: 12px;
    background: var(--accent-soft);
    border: 1.5px solid var(--accent);
    color: var(--ink);
    font-size: 19px;
    line-height: 1.42;
  }
  .update-box strong {
    color: var(--accent);
  }
  .update-box code {
    background: #FFFFFF;
    font-size: 0.85em;
  }

  .diagram-wrap {
    margin-top: 14px;
    background: #FFFFFF;
    border: 1.5px solid var(--rule);
    border-radius: 18px;
    padding: 18px 24px;
    box-shadow: 0 10px 28px rgba(20, 24, 32, 0.05);
  }
---

<!-- _class: lead -->

# AI Native Dev
## Week 1
### Adrián Catalán · @adriancs.tech · Universidad Galileo

---

# Introduction: PawsMatch

<div style="display:grid;grid-template-columns:1.05fr 1fr;gap:36px;align-items:center;margin-top:8px;">
<div>
<p>PawsMatch is a <strong>pet adoption application</strong> designed to connect loving families with pets in need.</p>
<ul>
<li><strong>Objective:</strong> Tinder-like interface for adopting pets.</li>
<li><strong>Tech Stack:</strong> React 19, Vite 8, Tailwind CSS, Framer Motion.</li>
<li><strong>UX:</strong> Mobile-first card stack with pre-fetch buffer.</li>
</ul>
</div>
<div style="display:flex;justify-content:center;">
<img src="../pawsmatch/assets/slide-home.png" style="max-height:430px;width:100%;object-fit:cover;border:1.5px solid #E2DFD7;" />
</div>
</div>

---

# Demo: PawsMatch

<div style="display:flex;justify-content:center;margin-top:4px;">
<img src="../pawsmatch/assets/slide-adopt.png" style="max-height:430px;width:auto;object-fit:contain;border:1.5px solid #E2DFD7;" />
</div>

<p style="text-align:center;margin-top:14px;font-size:20px;color:#6B7280;max-width:100%;"><em>Zero-latency swiping implementation with pre-fetch buffer and instant adoption confirmation.</em></p>

---

# What does "AI Native" mean?

It represents a **paradigm shift** in how we design, build, and verify software.

<div class="duel">
  <div class="panel panel-muted">
    <div class="panel-tag">Old Way</div>
    <ul>
      <li>You write every line manually</li>
      <li>You Google errors and Stack Overflow</li>
      <li>You write boilerplate and tests last</li>
    </ul>
  </div>
  <div class="panel panel-accent">
    <div class="panel-tag">AI Native</div>
    <ul>
      <li>You <strong>orchestrate</strong> models and agents</li>
      <li>You define context, specs, and contracts</li>
      <li>Agents write, debug, and test under your judgment</li>
    </ul>
  </div>
</div>

<div class="takeaway">
  You cease to be just a coder and become a <strong>director of intelligence</strong>.
</div>

---

# Why Now?

We are in the **Intelligence Era**.

1.  **Speed**: Agents can scaffold entire apps in minutes.
2.  **Complexity**: Models can reason through architecture better than tired humans.
3.  **Future-Proofing**: The developer who ignores AI will be replaced by the developer who masters it.

*The goal of this course is to make you that master.*

---

<!-- _class: lead -->

# Topic 1: Terminology
## Under the Hood of LLMs

---

# 1. Large Language Model (LLM)

An **LLM** is a probabilistic system trained to predict the next token in a sequence. It does not "know" facts; it understands statistical correlations between words.

> "It's not a search engine, it's a reasoning engine."

*   **Architecture**: Transformer (Attention Is All You Need, 2017).
*   **Scale**: Billions of parameters (weights) learned from massive datasets.

---

# LLM Flow Diagram

How an LLM processes your input probabilistically across four stages:

<div class="diagram-wrap">
<svg viewBox="0 0 1080 285" width="100%" height="260" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#D94E1F" />
    </marker>
  </defs>
  <rect x="16" y="42" width="190" height="106" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="111" y="88" text-anchor="middle" font-size="22" font-weight="700" fill="#141820">Input Text</text>
  <text x="111" y="118" text-anchor="middle" font-size="16" font-family="JetBrains Mono, monospace" fill="#6B7280">Tokenization</text>
  <line x1="206" y1="95" x2="264" y2="95" stroke="#D94E1F" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="272" y="42" width="190" height="106" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="367" y="88" text-anchor="middle" font-size="22" font-weight="700" fill="#141820">Token IDs</text>
  <text x="367" y="118" text-anchor="middle" font-size="16" font-family="JetBrains Mono, monospace" fill="#6B7280">[15496, 995]</text>
  <line x1="462" y1="95" x2="520" y2="95" stroke="#D94E1F" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="528" y="34" width="236" height="122" rx="16" fill="#141820"/>
  <text x="646" y="88" text-anchor="middle" font-size="23" font-weight="700" fill="#F8F7F4">Model Layers</text>
  <text x="646" y="118" text-anchor="middle" font-size="16" font-family="JetBrains Mono, monospace" fill="#FF8C66">Self-Attention + MLP</text>
  <line x1="764" y1="95" x2="822" y2="95" stroke="#D94E1F" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="830" y="42" width="230" height="106" rx="14" fill="#FFF1EC" stroke="#D94E1F" stroke-width="2.5"/>
  <text x="945" y="88" text-anchor="middle" font-size="22" font-weight="700" fill="#141820">Logits → Token</text>
  <text x="945" y="118" text-anchor="middle" font-size="16" font-family="JetBrains Mono, monospace" fill="#D94E1F">Probabilistic Decoding</text>
  <path d="M 945 148 L 945 244 L 367 244 L 367 156" fill="none" stroke="#141820" stroke-width="2.5" stroke-dasharray="8 6" marker-end="url(#arr)"/>
  <rect x="520" y="224" width="276" height="40" rx="20" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="1.5"/>
  <text x="658" y="250" text-anchor="middle" font-size="16" font-family="JetBrains Mono, monospace" font-weight="600" fill="#141820">Autoregressive loop</text>
</svg>
</div>

<p style="margin-top: 16px; font-size: 19px; color: #6B7280; max-width: 100%;">Each generated token is appended to the context window and fed back into the next step.</p>

---

# 2. Transformers: The Engine

Transformers allow models to process entire sequences of data in parallel, rather than sequentially.

**Key Innovation: Self-Attention**
The model assigns a "relevance score" to every word's relationship with every other word.

*Example*: In "The animal didn't cross the street because **it** was too tired", the model knows "**it**" refers to "animal", not "street".

---

# Transformer Architecture

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 330" width="100%" height="310" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#D94E1F"/></marker></defs>
  <rect x="40" y="14" width="420" height="302" rx="16" fill="#F8F7F4" stroke="#E2DFD7" stroke-width="2"/>
  <text x="250" y="46" text-anchor="middle" font-size="18" font-family="JetBrains Mono, monospace" font-weight="700" fill="#6B7280">ENCODER</text>
  <rect x="90" y="66" width="320" height="58" rx="10" fill="#FFFFFF" stroke="#D4D0C7" stroke-width="1.5"/>
  <text x="250" y="101" text-anchor="middle" font-size="20" font-weight="600" fill="#141820">Input Embeddings</text>
  <line x1="250" y1="124" x2="250" y2="152" stroke="#D94E1F" stroke-width="2.5" marker-end="url(#a1)"/>
  <rect x="90" y="156" width="320" height="58" rx="10" fill="#141820"/>
  <text x="250" y="191" text-anchor="middle" font-size="20" font-weight="700" fill="#F8F7F4">Self-Attention</text>
  <line x1="250" y1="214" x2="250" y2="242" stroke="#D94E1F" stroke-width="2.5" marker-end="url(#a1)"/>
  <rect x="90" y="246" width="320" height="54" rx="10" fill="#FFFFFF" stroke="#D4D0C7" stroke-width="1.5"/>
  <text x="250" y="279" text-anchor="middle" font-size="19" font-weight="600" fill="#141820">Feed Forward (MLP)</text>

  <line x1="410" y1="185" x2="574" y2="185" stroke="#D94E1F" stroke-width="3" stroke-dasharray="6 4" marker-end="url(#a1)"/>

  <rect x="530" y="14" width="470" height="302" rx="16" fill="#FFF1EC" stroke="#D94E1F" stroke-width="2"/>
  <text x="765" y="46" text-anchor="middle" font-size="18" font-family="JetBrains Mono, monospace" font-weight="700" fill="#D94E1F">DECODER (MODERN LLMs)</text>
  <rect x="580" y="66" width="370" height="58" rx="10" fill="#FFFFFF" stroke="#D94E1F" stroke-width="1.5"/>
  <text x="765" y="101" text-anchor="middle" font-size="20" font-weight="600" fill="#141820">Output Embeddings + Position</text>
  <line x1="765" y1="124" x2="765" y2="152" stroke="#D94E1F" stroke-width="2.5" marker-end="url(#a1)"/>
  <rect x="580" y="156" width="370" height="58" rx="10" fill="#141820"/>
  <text x="765" y="191" text-anchor="middle" font-size="20" font-weight="700" fill="#FF8C66">Masked Self-Attention</text>
  <line x1="765" y1="214" x2="765" y2="242" stroke="#D94E1F" stroke-width="2.5" marker-end="url(#a1)"/>
  <rect x="580" y="246" width="370" height="54" rx="10" fill="#FFFFFF" stroke="#D94E1F" stroke-width="1.5"/>
  <text x="765" y="279" text-anchor="middle" font-size="19" font-weight="600" fill="#141820">Feed Forward → Softmax / Next Token</text>
</svg>
</div>

---

# 3. Tokens: The Atoms of Language

LLMs don't read words/letters; they read **tokens**.
A token can be a word, part of a word, or a space.

- **English**: ~0.75 words per token.
- **Code**: High efficiency (keywords usually single tokens).

**Example**:
```
"Ingeniería" -> [Ingen, iería] (2 tokens)
"import" -> [import] (1 token)
```

---

<div class="update-badge">UPDATE</div>

# 4. Context Window & Model Landscape

The **Context Window** is the model's working memory (input + output). Choosing the right model tier matters as much as context size:

| Tier | Models (Q4 2026) | Best Use Case |
| :--- | :--- | :--- |
| **App · Fast / JSON** | **Gemini 3.8 Flash**, **Gemini 4 Hydrogen** | Real-time apps, structured output, high volume |
| **Native Image** | **Nano Banana 2.1** (`gemini-nano-banana-2.1`) | On-demand visual generation & editing |
| **Daily Coding** | **Gemini 4 Carbon**, **GPT-6.2 Sol** | Iterative SDLC, tool calling, ops & tests |
| **Frontier Reasoning** | **Gemini 4 Neon**, **Gemini 4 Argon**, **Claude Opus 5.5** | Multi-file architecture, deep debugging, audits |

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Los videos mencionan Gemini 3 Pro, Opus 4.5 y GPT-5.2. El principio sigue igual: usa modelos rápidos dentro de tu app y modelos de frontera en tu agente.</div>

---

<!-- _class: lead -->

# Topic 2: Tech Stack
## The AI Native Toolchain

---

<div class="update-badge">UPDATE</div>

# Primary Tools

### 1. Claude Code (Anthropic)
- **Role**: The "Deep Thinker".
- **Strengths**: Complex reasoning, large context window (200k+), architectural planning.
- **Usage**: Terminology understanding, initial planning, refactoring logic (ReAct loops).

### 2. Antigravity (Google DeepMind)
- **Role**: The "Agentic Engineer".
- **Strengths**: Tool usage, file manipulation, deep context integration, creating artifacts.
- **Usage**: Execution, file creation, systematic modifications.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> el «200k+» ya es viejo. <strong>Gemini 3.8 Flash</strong> trabaja con <strong>1M de tokens</strong> de contexto. Los <em>harnesses</em> actuales son Claude Code, Codex, Gemini CLI, Antigravity, OpenCode y Cursor.</div>

---

<div class="update-badge">UPDATE</div>

# Other Tools

### 3. Cursor
- **Role**: The "IDE".
- **Strengths**: Inline editing (Cmd+K), codebase chat (Cmd+L), context-aware auto-complete.
- **Usage**: Quick edits, reviewing AI changes.

### 4. OpenCode
- **Role**: Technical Utility.
- **Strengths**: Direct API interaction, quick prototyping without IDE overhead.
- **Usage**: Testing generated assets, lightweight scripting.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> <strong>Gemini CLI</strong> y <strong>Codex</strong> cumplen un rol parecido al de OpenCode (terminal, sin IDE). Con Gemini 3.8 Flash el contexto llega a 1M de tokens.</div>

---

<div class="update-badge">UPDATE</div>

# Choosing the Right Tool

The "AI Native" developer is not defined by a single tool, but by their ability to **orchestrate** them.

*   **Deep Reasoning**: Use **Claude Code** when you need architectural planning or complex refactoring.
*   **Heavy Lifting**: Use **Antigravity** for file creation, systematic changes, and shell interactions.
*   **Speed & Polish**: Use **Cursor** for visual fixes, and UI verification.

*The workflow is flexible—adapt it to your immediate needs.*

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> En Q4 2026 el ecosistema principal de <em>harnesses</em> incluye <strong>Claude Code</strong>, <strong>Codex</strong>, <strong>Gemini CLI</strong>, <strong>Antigravity</strong>, <strong>OpenCode</strong> y <strong>Cursor</strong>. Separa siempre el <em>Engine</em> (modelo) del <em>Harness</em> (herramienta) y controla el repo con <code>AGENTS.md</code> y tests.</div>

---

# The Workflow

Flexible and non-linear. Use the best tool for the current task.

```
       +-----------------+
       |  Idea / Prompt  |
       +--------+--------+
                |
    +-----------v-----------+
    |    Reasoning Phase    | <---(Claude Code)
    +-----------+-----------+
                |
    +-----------v-----------+
    |    Execution Phase    | <---(Antigravity / Cursor)
    +-----------+-----------+
                |
    +-----------v-----------+
    |    Final Codebase     |
    +-----------------------+
```

---

<!-- _class: lead -->

# Topic 3: Basic Prompting
## Strategies & Prompts

---

# Context Engineering

**Prompt Engineering**: Writing the best letter to get a specific job done (Micro).

**Context Engineering**: Designing the entire office environment, tools, and filing system so the worker succeeds every time (Macro).

It involves curating the "System Prompt", identifying necessary files, and managing the "State" of the conversation.

---

# Tool Calling

**Tool Calling** is the mechanism that allows an LLM to "act" in the real world.

1.  **Intent**: The model recognizes it needs external info (not in its weights).
2.  **Output**: Instead of text, it outputs a structured command (e.g., JSON).
3.  **Execution**: The system runs the command (e.g., `read_file`, `search_web`).
4.  **Feedback**: The result is fed back to the model as context.

---

# Technique 1: Zero-Shot

**Theory**: Asking the model to perform a task without any prior examples.

*   **Pros**: Fastest to write, lowest token cost.
*   **Cons**: Unpredictable output format. The model guesses the structure you want.
*   **Best for**: Simple questions, creative writing, or when you rely on the model's default training.

---

<div class="update-badge">UPDATE</div>

# Example: One Shot + Tool Calling
**(Phase 1 Prompt)**

> We are building a web app called PawsMatch... Use uv to initialize a new Python project inside a folder named asset-generation/. Install google-genai and create a script named main.py. This script must use gemini-3-flash-preview to generate a pets.json file containing 50 dog profiles... Create a README.md... Verify the existence of both files using terminal tools and run the script.

*Note the tool calling instruction: "Verify the existence..."*

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> En el repo actualizado, <code>asset-generation/main.py</code> usa <code>gemini-3.8-flash</code> (vía <code>GEMINI_MODEL</code>) con salida estructurada <code>response_schema=list[PetProfile]</code> en Pydantic en lugar de limpiar bloques Markdown a mano.</div>

---

# Technique 2: Few-Shot (K-Shot)

**Theory**: Providing $K$ examples (shots) of "Input -> Output" pairs to guide the model.

*   **Pros**: Drastically improves adherence to specific formats or styles (e.g., JSON structure, Coding Style).
*   **Cons**: Consumes more context window.
*   **Best for**: API payload generation, enforcing coding standards.

---

# Example: K-Shot
**(Phase 2 Prompt)**

> I want to define the coding standards for PawsMatch. Here are 3 examples of how I structure services and types in my projects:
>
> **Example 1 (Types)**: `export interface User { id: string... }`
> **Example 2 (Service)**: `export const fetchUsers = async ()...`
> **Example 3 (Hook)**: `export const useAuth = ()...`
>
> Based on these examples and the @pets.json, generate pet.ts file...

---

# Technique 3: Context-Augmented

**Theory**: Providing external knowledge or documentation before asking for generation.

*   **Pros**: Reduces hallucinations, ensures use of correct/latest API versions.
*   **Cons**: Requires retrieving the context first.
*   **Best for**: Using new libraries (breaking changes) or private documentation.

---

# Example: One-Shot + Context
**(Phase 3 Prompt)**

> Using context7, fetch the latest stable documentation for Vite, React, and Tailwind CSS. Initialize a project named PawsMatch inside a new folder called "app/" using these versions.
>
> Follow this project structure: `src/components`, `src/hooks`...
>
> Make sure the entry point displays a clean, centered layout...

---

# Technique 4: Chain of Thought (CoT)

**Theory**: Instructing the model to "think step-by-step" or produce high-level reasoning before outputting the final answer.

*   **Pros**: Increases accuracy on complex logic/math problems.
*   **Cons**: Slower, more verbose.
*   **Best for**: Architecture analysis, algorithm design, debugging.

---

# Example: CoT + Context
**(Phase 4 Prompt)**

> Search the web for the official documentation for The Dog API... Before coding, perform an analysis to:
>
> 1. Read the local pets.json...
> 2. Identify the exact JSON path...
> 3. Detail how to fetch...
> 4. Explain the TypeScript interface...
>
> Do not write the code yet; provide the analysis first and wait for my confirmation.

---

# Technique 5: Tree of Thoughts (ToT)

**Theory**: Exploring multiple possible solution paths (branches), evaluating them, and selecting the best one.

*   **Pros**: Avoids "tunnel vision" on the first probable token.
*   **Cons**: Very high token cost (requires multiple generations).
*   **Best for**: Critical architectural decisions, trade-off analysis.

---

# Example: ToT
**(Phase 5 Prompt)**

> Explore three technical approaches for the card stack behavior:
>
> - **Simple state**: Only the current pet is in memory.
> - **Pre-fetch stack**: Keep a buffer of 3 upcoming pets...
> - **Virtualized list**: For high-performance rendering...
>
> Compare them regarding network usage and UX fluidity. Wait for my decision before implementing.

---

# Technique 6: ReAct (Reasoning + Acting)

**Theory**: A loop of Reasoning -> Acting (using a tool) -> Observing Result -> Reasoning.

*   **Pros**: Can solve tasks that require multiple steps and information gathering.
*   **Cons**: Can get stuck in loops if not managed.
*   **Best for**: Autonomous agents, complex refactoring across multiple files.

---

# Example: ReAct
**(Phase 6 Prompt)**

> Analyze the entire codebase. Focus on src/services/petProvider.ts... Your task is to refactor the UI into a modern, mobile-first application.
>
> 1. Review README...
> 2. Install lucide-react...
> 3. Create a PetCard.tsx...
> 4. Use useRef guards...
> 5. Ensure the UI feels like a premium native app. Act on all necessary files...

---

# Technique 7: Feedback Loop

**Theory**: Using the output (often an error) of a previous run as input for the next correction.

*   **Pros**: mimics how humans debug.
*   **Best for**: Fixing compile errors, runtime bugs.

**Example (Phase 7)**:
> The application is currently throwing an error... Run it, capture the full stack trace... and use that information to fix the bug.

---

# Technique 8: Explanation

**Theory**: Asking the model to explain its own code or logic.

*   **Pros**: Great for generating documentation or validating the model's understanding.
*   **Best for**: Writing docs, comments, or educational content.

**Example (Phase 8)**:
> Analyze the implementation in src/services/petProvider.ts. Explain in detail how the connection with 'The Dog API' works... Lifecycle... JSON path...

---

# Technique 9: Verification

**Theory**: Using the model to prove that the work was done correctly (Screenshots, Tests).

*   **Pros**: establishing trust.
*   **Best for**: Final sign-off.

**Example (Phase 9)**:
> Use your tools to launch the development server... Take a high-quality screenshot... Record a short video... Save these files in a 'assets/' folder...

---

<!-- _class: lead -->

# Deep Dive
## Architecture & Pre-fetching

---

# The Problem: Network Latency

In a "Tinder-like" app, waiting 1-2 seconds between swipes for the next image kills the experience.

**Solution**: The Pre-fetch Stack.

1.  **Buffer**: Keep `N` pets in memory.
2.  **Background Fetch**: When user swipes, immediately fetch `N+1`.
3.  **Image Pre-loading**: Render hidden `<img>` tags to force browser caching.

---

# Implementation: `usePetStack.ts`

```typescript
const BUFFER_SIZE = 3;

export function usePetStack() {
    // ...
    const advance = useCallback(() => {
        setStack((prev) => {
            const [, ...rest] = prev; // Remove first (FIFO)
            return rest;
        });

        // Background fetch to replenish
        fetchRandomPetProfile().then((newPet) => {
            setStack((prev) => [...prev, newPet]);
        });
    }, []);
}
```

---

# Service Layer: `petProvider.ts`

Merging local data (Bios) with Remote API (Images).

```typescript
export const fetchRandomPetProfile = async (): Promise<PetProfile> => {
    // 1. Local Data
    const randomPet = pets[Math.floor(Math.random() * pets.length)];
    
    // 2. Remote Data (with Fallback)
    try {
        const response = await fetch(DOG_API_URL);
        // ... validation ...
        imageUrl = data.message; 
    } catch (error) {
        console.error('Using fallback image');
    }

    // 3. Merge
    return { ...randomPet, imageUrl };
};
```

---

<!-- _class: lead -->

# Weekly Project
## Re-build "PawsMatch"

---

<div class="update-badge">UPDATE</div>

# The Challenge

**Objective**: Re-build the PawsMatch demo app using a **different stack**, keeping React.

**Constraints**:
1.  **Functionality**: Must have 100% feature parity (Swiping, API integration, Adoption flow).
2.  **Design**: Must look *exactly* the same (Glassmorphism, Animations).

**Suggested Stacks**:
- Next.js (App Router) + Tailwind
- Vite + React + Zustand
- React + CSS Modules (Hard mode)

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El video pide no usar React. El auto-grader renderiza tu componente raíz de React, así que quédate en React (Vite o Next.js). Una versión en Vue o Svelte sirve como práctica extra, pero no se puede calificar.</div>

---

<div class="update-badge">UPDATE</div>

# Definition of Done

- [ ] Project compiles/runs without errors.
- [ ] Swiping right "Likes", swiping left "Passes".
- [ ] Pets are fetched from Dog CEO API + merged with local JSON.
- [ ] **Pre-fetch buffer** is implemented (no loading between swipes).
- [ ] Responsive mobile-first design.
- [ ] README.md documents the new stack and how to run it.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El repo de referencia corre hoy sobre <strong>React 19, Vite 8 y Vitest 5</strong>. Revisa el checklist pre-entrega en <a href="https://github.com/ykro/ai-native-dev/blob/main/2026/week1/GUIA-PRACTICA-PAWSMATCH.md">2026/week1/GUIA-PRACTICA-PAWSMATCH.md</a>.</div>

---

<div class="update-badge">UPDATE</div>

# Resources

**Visual Guides to LLMs**
- [The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/) - The classic visual guide to Attention.
- [The Illustrated GPT-2 (Jay Alammar)](https://jalammar.github.io/illustrated-gpt2/) - How GPT models actually generate text.
- [Transformers Explained Visually (Ketan Doshi)](https://ketanhdoshi.github.io/Transformers-Overview/)

**Prompt Engineering & Agents**
- [Chain-of-Thought Prompting Elicits Reasoning (Paper)](https://arxiv.org/abs/2201.11903) - The original Google Research paper.
- [ReAct: Synergizing Reasoning and Acting (Paper)](https://react-lm.github.io/) - The foundation of Agentic AI.
- [Building LLM Applications for Production (Chip Huyen)](https://huyenchip.com/2023/04/11/llm-engineering.html)

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Guía maestra de SDKs y modelos recientes (Gemini 4 Neon, Gemini 4 Argon, Gemini 4 Carbon, Gemini 4 Hydrogen, Claude Opus 5.5, GPT-6.2 Sol): <a href="https://github.com/ykro/ai-native-dev/blob/main/2026/ACTUALIZACION-MODELOS-Y-CODIGO.md">ACTUALIZACION-MODELOS-Y-CODIGO.md</a>.</div>

---

# Resources

**Deep Dive Articles**
- [The Rise of the AI Engineer](https://latent.space/p/ai-engineer) - *Swyx.*
- [Effective Context Engineering for AI Agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) - How to design better inputs.
- [Tool Use & Function Calling Guide](https://platform.openai.com/docs/guides/function-calling) - Conceptual overview.
- [Generative AI's Act o1 (Sequoia)](https://www.sequoiacap.com/article/generative-ais-act-o1/) - Business and tech landscape of agents.

**Tools**
- [Anthropic Claude](https://www.anthropic.com/claude)
- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
