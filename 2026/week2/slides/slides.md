---
marp: true
size: 16:9
paginate: true
math: mathjax
footer: 'AI Native Dev · Week 2 · AI-Driven SDLC · @adriancs.tech'
style: |
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');

  :root {
    --paper: #F8F7F4;
    --paper-deep: #EFECE6;
    --ink: #141820;
    --ink-soft: #3F4451;
    --muted: #6B7280;
    --accent: #2563EB;
    --accent-soft: #EFF6FF;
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

  /* Code tokens: light colors for the dark code background */
  pre code .hljs-keyword, pre code .hljs-type, pre code .hljs-template-tag, pre code .hljs-doctag { color: #FF7B72 !important; }
  pre code .hljs-title, pre code .hljs-title.function_, pre code .hljs-title.class_ { color: #D2A8FF !important; }
  pre code .hljs-attr, pre code .hljs-attribute, pre code .hljs-literal, pre code .hljs-number, pre code .hljs-operator, pre code .hljs-variable, pre code .hljs-meta { color: #79C0FF !important; }
  pre code .hljs-string, pre code .hljs-regexp, pre code .hljs-meta .hljs-string { color: #A5D6A7 !important; }
  pre code .hljs-built_in, pre code .hljs-symbol, pre code .hljs-subst { color: #FFA657 !important; }
  pre code .hljs-name, pre code .hljs-selector-tag, pre code .hljs-quote { color: #7EE787 !important; }
  pre code .hljs-comment, pre code .hljs-code, pre code .hljs-formula { color: #9CA3AF !important; }
  pre code .hljs-params { color: #F3F4F6 !important; }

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

  img {
    border-radius: 14px;
    box-shadow: 0 14px 34px rgba(20, 24, 32, 0.14);
  }

  /* Cover & Topic Dividers (Dark Ink Editorial) */
  section.lead {
    background: radial-gradient(circle at 86% 24%, rgba(37, 99, 235, 0.24) 0%, rgba(17, 21, 30, 0) 48%), #11151E;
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

  .big-table table { font-size: 26px; }
  .big-table td, .big-table th { padding: 14px 18px; }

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
## Week 2
### Adrián Catalán · @adriancs.tech · Universidad Galileo

---

<div class="update-badge">UPDATE</div>

# TraveLens

TraveLens is an **AI-powered travel planning application** built with Next.js 16. It combines dynamic imagery from Unsplash with intelligent itineraries generated by Google Gemini to create a premium travel planning experience.

- **Visual Discovery**: Masonry grid layout.
- **AI Travel Plans**: 3-day itineraries generated by Gemini 3 Flash.
- **Modern UI/UX**: Glassmorphism and "Premium" aesthetic.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El repo actualizado migró a <code>@google/genai</code> con <code>gemini-3.8-flash</code> (vía <code>GEMINI_MODEL</code>) e incluye fallback automático a <code>MOCK_DESTINATIONS</code> si aún no configuras <code>UNSPLASH_ACCESS_KEY</code>.</div>

---

# TraveLens Demo: Visual Discovery

<div style="display:flex;justify-content:center;margin-top:10px;"><img src="../travelensapp/assets/slide-home.png" style="max-height:470px;width:auto;object-fit:contain;" /></div>

---

# TraveLens Demo: AI Planning

<div style="display:flex;justify-content:center;margin-top:10px;"><img src="../travelensapp/assets/slide-detail.png" style="max-height:470px;width:auto;object-fit:contain;" /></div>

---

<!-- _class: lead -->

# Topic 1: AI-Driven SDLC

**Software Development Life Cycle**

It is the structured framework that software organizations use to design, develop, and test high-quality software.

**Why do we need it?**
1.  **Cost Efficiency**: Detecting errors early (Plan/Design) is 100x cheaper than in Production.
2.  **Quality Assurance**: Ensures the final product meets user expectations.
3.  **Predictability**: Provides a roadmap for timelines and resource allocation.

*It acts as the "Blueprint" for the entire project life.*

---

# Core Phases of SDLC

1.  **Plan**: Requirements & Feasibility.
    *   *Ex: Product Manager defines "Travel Plan" feature.*
2.  **Design**: Architecture & UI/UX.
    *   *Ex: System Architect defines Next.js; Designer draws Cards.*
3.  **Develop**: Coding the solution.
    *   *Ex: Frontend builds Grid; Backend connects Gemini.*
4.  **Test**: Verification & Validation.
    *   *Ex: QA checks if "Save" button triggers animation.*
5.  **Deploy**: Release & Maintenance.
    *   *Ex: Deploy to Vercel; Monitor logs.*

---

# The Implementation Gap

In Week 1, we saw that AI can write code. But **Context Management** is the real challenge.

*   **The Issue**: LLMs have a limited "Context Window".
*   **The Symptom**: As files grow, the AI "forgets" previous instructions.
*   **The Solution**: We don't ask for the whole app at once. We break it down.

---

# What is an Agent?

An autonomous entity that perceives its environment, reasons about it, and acts to achieve a goal. Unlike a script (A → B), an Agent can decide *"Plan A failed, try Plan B"*.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 245" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#2563EB"/></marker></defs>
  <rect x="24" y="44" width="200" height="106" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="124" y="92" text-anchor="middle" font-size="22" font-weight="700" fill="#141820">Environment</text>
  <text x="124" y="120" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#6B7280">Repo · Files · APIs</text>

  <line x1="224" y1="78" x2="314" y2="78" stroke="#2563EB" stroke-width="3" marker-end="url(#a2)"/>
  <text x="269" y="66" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#2563EB">Perception</text>

  <rect x="322" y="20" width="690" height="154" rx="18" fill="#141820"/>
  <text x="352" y="50" font-size="14" font-family="JetBrains Mono, monospace" font-weight="700" fill="#60A5FA">AGENT LOOP</text>
  <rect x="352" y="68" width="175" height="78" rx="12" fill="#1F2937" stroke="#374151"/>
  <text x="439" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#F8F7F4">Reason</text>
  <text x="439" y="130" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#9CA3AF">LLM Engine</text>

  <line x1="527" y1="107" x2="574" y2="107" stroke="#60A5FA" stroke-width="2.5" marker-end="url(#a2)"/>

  <rect x="582" y="68" width="175" height="78" rx="12" fill="#1F2937" stroke="#374151"/>
  <text x="669" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#F8F7F4">Plan</text>
  <text x="669" y="130" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#9CA3AF">Next Action</text>

  <line x1="757" y1="107" x2="804" y2="107" stroke="#60A5FA" stroke-width="2.5" marker-end="url(#a2)"/>

  <rect x="812" y="68" width="175" height="78" rx="12" fill="#2563EB"/>
  <text x="899" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#FFFFFF">Tool Use</text>
  <text x="899" y="130" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#DBEAFE">Edit · Test · Run</text>

  <path d="M 899 174 L 899 220 L 124 220 L 124 158" fill="none" stroke="#141820" stroke-width="2.5" stroke-dasharray="7 5" marker-end="url(#a2)"/>
  <rect x="440" y="202" width="180" height="34" rx="17" fill="#F8F7F4" stroke="#D4D0C7"/>
  <text x="530" y="224" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" font-weight="600" fill="#141820">Observed Effect</text>
</svg>
</div>

---

# What is a Coding Agent?

An AI specialized in the domain of Software Engineering.

**Capabilities**:
1.  **Perception**: Reads File System, Terminal Stdout, Git Diff.
2.  **Action**: Writes Files, Runs Commands, Commits Code.
3.  **Strength**: It understands the *AST* (Abstract Syntax Tree), not just text.

---

# Basics on SDLC and Roles

**The Shift**

In an AI-Native team, you are not just a contributor; you are the **Manager**. You define the roles that the AI agents will play.

We identified **8 Distinct Roles** to build TraveLens. Breaking the monolith prevents "Context Drift" (when the AI forgets instructions because the prompt is too long).

---

# Role 1: System Architect 

**Standard Industry Responsibility**:
The Architect makes high-level design choices and dictates technical standards. They don't write the UI; they decide *which UI library* to use.

**AI Agent Responsibility**:
*   Sets up the `package.json`.
*   Defines the directory structure (`src/services`, `src/components`).
*   Establishes patterns (BFF, Repository Pattern).

---

# SDLC Role 1: System Architect

> **System Architect Prompt**
> - Use **context7** to fetch the latest documentation for **Next.js v16+**.
> - Initialize the project and install `shadcn/ui`.
> - **Architectural Requirements:**
>   - **BFF Pattern:** Implement `src/app/api/` for secure routes.
>   - **Services Layer:** Create `src/services/` for core logic.
>   - **Component Hierarchy:** Separate `ui` from `features`.

---

# Role 2: UI/UX Frontend Developer

**Standard Industry Responsibility**:
Translates Figma designs into code. Focuses on accessibility, responsiveness, and visual fidelity.

**AI Agent Responsibility**:
*   Builds components using the *Architect's* specified library (`shadcn`).
*   Implements layouts (Grids, Flexbox).
*   **Constraint**: Must NOT implement backend logic. Mock data only.

---

# SDLC Role 2: Frontend Developer

> **UI/UX Frontend Developer Prompt**
> - Build the interface in **Spanish** using **shadcn/ui**.
> - **Homepage:** Responsive Masonry Grid using Tailwind `columns`.
> - **Detail View:**
>   - **Left Panel:** High-res photo with clean overlay.
>   - **Far-right Sidebar:** "Similar Destinations" as a **Bento Grid**.
> - **Constraints:** Use `urls.small` for performance.

---

# Role 3: Backend Developer 

**Standard Industry Responsibility**:
Handles data processing, database interactions, and API integrations.

**AI Agent Responsibility**:
*   Implements the Interface defined by the Frontend (e.g., `Destination` type).
*   Connects to 3rd party APIs (Unsplash).
*   Ensures data security (BFF Pattern).

---

# SDLC Role 3: Backend Developer

> **Backend Developer Prompt**
> - Implement **Unsplash API** in `src/services/unsplash.ts`.
> - **Logic:**
>   - `fetchPopular()`: Randomized selection of top cities.
>   - `fetchRelated(location, tags)`: Search logic with fallbacks.
> - **Data Mapping:**
>   - Ensure `title` never contains IDs.
>   - Map `urls.thumb`, `small`, and `regular`.

---

# Role 4: Data Specialist 

**Standard Industry Responsibility**:
Often a Data Scientist or AI Engineer. Manages model selection, prompting strategies, and data schema validation.

**AI Agent Responsibility**:
*   Manages the Gemini API connection.
*   Writes the *System Prompt* that the App sends to Gemini.
*   Enforces JSON Schema validation.

---

<div class="update-badge">UPDATE</div>

# SDLC Role 4: Data Specialist

> **Data Specialist (AI Integration) Prompt**
> - **Service:** Implement `src/services/gemini.ts`.
> - **Model:** Use `gemini-3-flash-preview` for speed.
> - **Function:** `generateTravelPlan()` returning **Structured JSON**.
> - **Frontend:** Create `TravelPlanPanel.tsx` to render the JSON output.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Usa el SDK oficial <code>@google/genai</code> (no <code>@google/generative-ai</code>) y <code>gemini-3.8-flash</code> leído desde <code>process.env.GEMINI_MODEL</code>.</div>

---

# Role 5: QA & Code Reviewer

**Standard Industry Responsibility**:
Ensures quality before release. Looks for bugs, accessibility issues, and performance regressions.

**AI Agent Responsibility**:
*   Scans generated code for "AI Hallucinations" (e.g., importing non-existent libs).
*   Checks for Hydration Errors (Next.js specific).
*   Adds educational comments.

---

# SDLC Role 5: QA & Code Reviewer

> **QA & Code Reviewer Prompt**
> - Audit the code from previous roles.
> - **Requirements:** Check for hydration errors, accessibility (ARIA), and API error handling.
> - **Pedagogical Note:** Add comments titled 'REVIEWER_NOTE' to explain complex sections.

---

# Role 6: API Explanation 

**Standard Industry Responsibility**:
Senior Devs document the "Why" and "How" for junior devs.

**AI Agent Responsibility**:
*   Reads the final code.
*   Synthesizes a "How it works" summary.
*   Explains complex logic (e.g., the Unsplash <-> Gemini sync).

---

# SDLC Role 6: API Explanation

> **API Connection Explanation Prompt**
> - Analyze `src/services/unsplash.ts` and `src/services/gemini.ts`.
> - Provide a detailed explanation of:
>   - How the connection with Unsplash API and Gemini API is established.
>   - The logic used to synchronize external images with Gemini-generated plans.

---

# SDLC Roles 7 & 8: Documentation & Media

**Standard Industry Responsibility**:
*   **Role 7 (Media)**: Marketing or Design team creates "glamour shots".
*   **Role 8 (Docs)**: Technical Writers or Junior devs write docs (often outdated).

**AI Agent Responsibility**:
*   **Role 7**: Runs *Visual Regression Tests*. The "screenshots" are proof of UI stability.
*   **Role 8**: Generates *Living Documentation*. Parses the actual AST to write accurate docs.

---

# SDLC Roles 7 & 8: Documentation & Media

> **Automated Media Capture (Role 7)**
> - **Task**: Launch server, screenshot initial state, record video of interactions.
> - **Output**: `assets/home_demo.webp`, `assets/detail_demo.webp`.

> **Technical Documentation (Role 8)**
> - **Task**: Generate `README.md`.
> - **Content**: Architecture overview, API logic explanation, Setup guide.
> - **Visuals**: Embed assets from Role 7.

---

<!-- _class: lead -->

# Topic 2: Agent Workflows
## The Hand-off Mechanism

---

# The Traditional Handoff
(Friction Points)

*   **Design -> Dev**: "Pixel Perfect" myth. Figma files drift from implemented code. Redlines are ignored.
*   **Dev -> QA**: "Works on my machine." Context of environment variables is lost.
*   **Back -> Front**: "Is the API ready?" Swagger docs are outdated.

*Result: High friction, slow velocity.*

---

# The Agentic Handoff
(Context as Code)

In an Agentic SDLC, the "Output" of one agent becomes the **Immutable Context** for the next.

1.  **Strict**: Agent B cannot proceed until Agent A's output (file) exists.
2.  **Explicit**: No "Slack messages." Instructions are prompt-engineered.
3.  **Verifiable**: A file is either present or absent.

---

# Comparison: Context Management

<div class="big-table">

| Feature | Traditional | Agentic |
| :--- | :--- | :--- |
| **Medium** | Meetings / Syncs | Files / Prompts |
| **Latency** | Hours/Days | Milliseconds |
| **Risk** | "Context Drift" (Forgetting) | "Hallucination" (Inventing) |
| **Fix** | Documentation | Structuring Context (RAG) |

</div>

---

# The Agentic Loop

Using Agents turns the SDLC into a series of **Feedback Loops**.

1.  **Draft**: Agent generates v1.
2.  **Review**: Human (or another Agent) critiques.
3.  **Refine**: Agent generates v2 based on critique.

*This cycle repeats until the "Definition of Done" is met.*

---

# Automation vs Agentic

<div class="big-table">

| Feature | Traditional Automation | Agentic Workflow |
| :--- | :--- | :--- |
| **Trigger** | Script run manually/CI | Autonomous decision |
| **Logic** | `if/else` rigid paths | LLM Reasoning |
| **Failure** | Crashes on error | Self-corrects / Retries |
| **Role** | Tool | Collaborator |

</div>

---

<div class="update-badge">UPDATE</div>

# The Hand-off Mechanism

The critical part of an Agentic Workflow is not the *Agent*, but the **Hand-off**. How does information flow from Agent A to Agent B without loss?

**Context Passing Strategy**:
1.  **File Based**: Agent A writes to `src/`. Agent B reads `src/`.
2.  **Interface Based**: Architect defines `interfaces`. Frontend implements `UI`. Backend implements `Data`. Both adhere to the Architect's Interface.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Hoy los roles se operan como <strong>Skills, subagentes y archivos <code>AGENTS.md</code></strong>: el agente lee ese archivo antes de tocar el código. TraveLens trae el suyo (estructura y comandos) en <code>travelensapp/AGENTS.md</code>, y el contrato entre pasos es una interface de TypeScript, <code>TravelPlan</code>. Más ejemplos: <code>week1/pawsmatch/AGENTS.md</code> y <code>week3/rent-my-gear/AGENTS.md</code>.</div>

---

# Workflow: Architect -> Frontend

**The Foundation Hand-off**

*   **Input**: Empty Folder.
*   **Agent**: Architect.
*   **Output**: `package.json`, `tsconfig.json`, Folder Structure.

**Why is this hand-off critical?**
If the Architect fails to install `shadcn/ui`, the Frontend agent will fail when asked to "Use shadcn Input". The Frontend *depends* on the Architect's output as its "Truth".

---

# Workflow: Frontend -> Backend

**The "Mock" Hand-off**

*   **Input**: UI Components with hardcoded/mock data.
*   **Agent**: Backend.
*   **Output**: Real API Services replacing mocks.

**The Danger Zone**:
The Backend agent must not *change* the UI structure. It should only *wire up* the data. We explicitly prompt: "Implement the service to match the existing UI props."

---

# Workflow: Backend -> Data Specialist

**The "Intelligence" Hand-off**

*   **Input**: A working data layer (Unsplash).
*   **Agent**: Data Specialist.
*   **Output**: AI Generation Service (`gemini.ts`).

**Why separate?**
Prompting Gemini for a travel plan is a *content* task. Fetching images is a *data* task. By separating them, we verify the Image API works *before* debugging why the AI is generating bad text.

---

<!-- _class: lead -->

# Topic 3: UI Improvements
## Theory & Principles

---

# What makes a UI "Premium"?

1.  **Visual Hierarchy**: The eye should be guided. Large images first, bold titles second, metadata last.
2.  **Gestalt Principles**:
    *   *Proximity*: Related items (Title + City) stay close.
    *   *Common Region*: The Card container groups content.
3.  **Feedback Loops**: Every interaction (Hover, Click) must have an immediate visual response (Scale, Opacity change).

---

# The Default: Generic by Design
(What happens without prompting)

If you ask an LLM: *"Make a travel page"*, it will minimize risk.

*   **Result**: Standard Bootstrap/Tailwind card.
*   **Why**: It's the statistically most probable token sequence.
*   **Problem**: It looks like a template.

---

# Simple Implementation
(Before Refinement)

*Standard Implementation without refinement:*

*   **Layout**: Simple CSS Grid (Rows/Columns).
*   **Images**: standard `<img>` tags (slow loading, layout shift).
*   **Interaction**: Browser default (blue outline, instant page changes).
*   **Result**: Functional, but feels "Cheap".

---

# Result of Detailed Prompting
(After Refinement)

*Applying Role 2 Constraints:*

*   **Masonry Grid**: Tailwind `columns-3` for organic layout.
*   **Bento Grid**: "Similar Destinations" in a structured, hierarchical grid.
*   **Visuals**: High-res photos with *clean overlays* (Gradient text protection).
*   **Performance**: `urls.small` used for speed, pre-fetched.

---

# Prompt Specifics: The Masonry Grid
(UI Structure)

> "**Homepage:** Responsive Masonry Grid (Pinterest-style) using Tailwind `columns`... Use `urls.small` for performance."

*   **Constraint**: We forced a specific layout engine (`columns`) instead of generic Flexbox.
*   **Performance**: We explicitly requested the optimized image size.

---

# Prompt Specifics: Visual Hierarchy
(Visual Fidelity)

> "**Left panel (Hero):** Selected high-res photo (`urls.regular`). Overlay must be **clean**: Display only **Title** and **Tags** (Remove location text and Compass/Map icons)."

*   **Reduction**: We explicitly told the Agent what to *remove* to achieve a cleaner look.

---

# Prompt Specifics: UX & Search
(Interactivity)

> "**Search Bar:** A centered shadcn `Input` with a search icon that updates the grid in real-time (Syncs with URL query params)."

*   **Behavior**: We defined the *state mechanism* (URL Params), ensuring the search is shareable and bookmarks work (UX Best Practice).

---

<!-- _class: lead -->

# Deep Dive: Code Spotlight
## Why the AI wrote it this way

---

# 1. Performance First: CSS Masonry

The AI chose **CSS Columns** over JavaScript libraries to prevent Layout Shift.

```tsx
// MasonryGrid.tsx
export function MasonryGrid({ items }: MasonryGridProps) {
    return (
        <div className="columns-1 sm:columns-2 lg:columns-3 gap-4">
             {/* break-inside-avoid prevents items from being cut in half */}
            {items.map((item) => (
                <div className="break-inside-avoid mb-4">
                    <Card item={item} />
                </div>
            ))}
        </div>
    );
}
```

*   **Decision**: `Masonry.js` causes "Hydration Mismatch" in Next.js 14+. CSS is instant.

---

# 2. Clean Architecture: `cn()` Utility

The AI standardizes class merging to avoid template literal hell.

```ts
// lib/utils.ts
import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  // Merges Tailwind classes safely (e.g., p-4 vs p-8)
  return twMerge(clsx(inputs))
}
```

*   **Decision**: This enables "Agentic Overrides". The Agent can pass `className="bg-red-500"` to a component and it *actually works*.

---

<!-- _class: lead -->

# Weekly Project
## Polish "TraveLens"

---

<div class="update-badge">UPDATE</div>

# The Challenge: Polish to Perfection


**Goal**: The current app is functional. Your job is to make it delightful.

**Definition of Done**:

- [ ] **Favorites**: Implement "Save" button with `localStorage` persistence.
- [ ] **UI Animation**: Clicking "Save" triggers a Heart/Confetti scale effect.
- [ ] **UI Polish**: Grid items load with a "Staggered Fade-in" effect.
- [ ] **UX**: Masonry Grid supports Keyboard Navigation (Arrow Keys).
- [ ] **UX**: "Recent Searches" chips appear below the search bar.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Consulta el checklist actualizado y el setup sin fricción en <a href="https://github.com/ykro/ai-native-dev/blob/main/2026/week2/GUIA-PRACTICA-TRAVELENS.md">2026/week2/GUIA-PRACTICA-TRAVELENS.md</a>. Corre <code>npm run build</code> antes de enviar.</div>

---

# Resources

**Foundations & Strategy**

*   [Software Engineering at Google](https://abseil.io/resources/swe-book) - *Winters, Manshreck, Wright (O'Reilly).*
*   [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) - *Rich Sutton.*
*   [Strategies for rigorous agentic workflows](https://www.anthropic.com/research/building-effective-agents) - *Anthropic Research.*

**Architecture & Workflow**
*   [Patterns for Building LLM-based Systems & Products](https://eugeneyan.com/writing/llm-patterns/) - *Eugene Yan.*
*   [SWE-agent: Agent-Computer Interfaces](https://swe-agent.com/) - *Princeton University.*
*   [Building LLM Applications for Production](https://huyenchip.com/2023/04/11/llm-engineering.html) - *Chip Huyen.*

---

# Resources

**Design Engineering**

*   [Announcing v0: Generative UI](https://vercel.com/blog/announcing-v0-generative-ui) - *Vercel.*
*   [Generative UI & Vercel AI SDK](https://vercel.com/blog/ai-sdk-3-generative-ui) - *Concept deep dive.*
*   [Gestalt Principles in UI Design](https://www.usertesting.com/blog/gestalt-principles) - *Theory.*
*   [Design Engineering at Vercel](https://vercel.com/blog/design-engineering-at-vercel) - *Rauno Freiberg.*
*   [Understanding React Server Components](https://www.joshwcomeau.com/react/server-components/) - *Josh W. Comeau.*
