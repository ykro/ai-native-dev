---
marp: true
size: 16:9
paginate: true
math: mathjax
footer: 'AI Native Dev · Week 3 · Quality & Verification · @adriancs.tech'
style: |
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');

  :root {
    --paper: #F8F7F4;
    --paper-deep: #EFECE6;
    --ink: #141820;
    --ink-soft: #3F4451;
    --muted: #6B7280;
    --accent: #0F766E;
    --accent-soft: #F0FDFA;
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

  /* Legible syntax colors on the dark code background */
  pre code .hljs-string, pre code .hljs-regexp { color: #86EFAC; }
  pre code .hljs-keyword, pre code .hljs-built_in { color: #FCA5A5; }
  pre code .hljs-literal, pre code .hljs-number, pre code .hljs-attr { color: #7DD3FC; }
  pre code .hljs-title, pre code .hljs-class .hljs-title, pre code .hljs-function .hljs-title { color: #D8B4FE; }
  pre code .hljs-comment { color: #9CA3AF; }

  img {
    border-radius: 14px;
    box-shadow: 0 14px 34px rgba(20, 24, 32, 0.14);
  }

  /* Cover & Topic Dividers (Dark Ink Editorial) */
  section.lead {
    background: radial-gradient(circle at 86% 24%, rgba(15, 118, 110, 0.24) 0%, rgba(17, 21, 30, 0) 48%), #11151E;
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
## Week 3
### Adrián Catalán · @adriancs.tech · Universidad Galileo

---

<!-- _class: lead -->

# Rent My Gear
## Premium Equipment Marketplace

---

<div class="update-badge">UPDATE</div>

# The Application

"Rent My Gear" is a Next.js 16+ application for renting photography, camping, and water sports equipment.

*   **Stack**: Next.js (App Router), Tailwind CSS, Shadcn UI.
*   **AI Integration**: "Nano Banana" (Gemini) for on-demand image generation.
*   **Problem**: It works... mostly. But it has hidden bugs, missing tests, and zero documentation.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El servicio de imágenes fue migrado a <code>@google/genai</code> con <code>gemini-nano-banana-2.1</code> (vía <code>GEMINI_IMAGE_MODEL</code>) y el proyecto incluye <strong>61 tests en verde</strong> con Vitest.</div>

---

# Rent My Gear: Visual Discovery

<div style="display:flex;justify-content:center;margin-top:10px;"><img src="../rent-my-gear/assets/slide-home.png" style="max-height:470px;width:auto;object-fit:contain;" /></div>

---

# Rent My Gear: Rental Flow

<div style="display:flex;justify-content:center;margin-top:10px;"><img src="../rent-my-gear/assets/slide-rental.png" style="max-height:470px;width:auto;object-fit:contain;" /></div>

---

<!-- _class: lead -->

# Topic 1: Debugging

---

# Why do we need Structured Debugging?

**The "Spray and Pray" Problem**
In traditional development, when a bug appears, we stare at `console.log` for hours.

*   **Cost**: Average developer spends 50% of their time debugging.
*   **Risk**: Fixing one bug often creates two more ("Whac-A-Mole").

**The AI Advantage**
An Agent can analyze the *Logic*, the *State*, and the *Semantics* simultaneously.

---

<style scoped>
table { font-size: 28px; }
th, td { padding: 16px 20px; }
</style>

# Traditional vs AI-Native Debugging

| Feature | Traditional Debugging | AI-Native Debugging |
| :--- | :--- | :--- |
| **Input** | `console.log("here")` | Error Trace + File Context |
| **Analysis** | Manual Stack Trace Reading | Pattern Matching + Semantic Analysis |
| **Hypothesis** | Developer Intuition | Multi-Factor Probability Assessment |
| **Fix** | Trial and Error | Step-by-Step Resolution Plan |

---

# Method: The "Context Injection" Loop

We don't just dump the error. We use a **Loop**:

1.  **Context Injection**: Provide the error logs + relevant file contents.
2.  **Hypothesis Generation**: Ask the AI to list possible causes (Logic, State, Validation, etc).
3.  **Step-by-Step Resolution**: Fix one layer at a time.
4.  **Verify**: Run the code to check if the error persists.

---

# Prompt: Error Injection

To learn, we first break things. We ask the AI to **inject** subtle bugs.

> **Prompt**: "Modify the current codebase of **Rent my Gear** to introduce the following four subtle bugs for educational purposes:
> 1. **Logic Error:** In `src/lib/date-utils.ts`, modify the price calculation so it misses the final day (off-by-one).
> 2. **Validation Error:** In Zod schema, reject rentals > 7 days.
> 3. **State Error:** Make 'Confirmar' button stick in 'loading' state.
> 4. **Hydration Error:** Use `Math.random()` in the initial state of `HeroCarousel.tsx`."

---

# Anatomy of the Logic Bug (Code)

The AI modifies `date-utils.ts` to be *almost* correct.

```typescript
// src/lib/date-utils.ts (BUGGY VERSION)
export function calculateRentalDays(startDate: Date, endDate: Date): number {
  const days = differenceInDays(startDate, endDate);
  // ERROR: Missing the +1 inclusive day
  return Math.abs(days);
}
```

*   **Impact**: User rents Mon-Tue (2 days). System charges for 1 day.
*   **Business Cost**: 50% revenue loss on short rentals.

---

# Prompt: Guided Debugging

Now we switch roles. We are the Senior Dev guiding the Agent to fix it.

> **Prompt**: "Users are reporting that the total price for rentals is lower than expected...
> 1. Run the application and inspect the terminal and browser logs.
> 2. Analyze `src/lib/date-utils.ts` and the Zod validation schemas.
> 3. Identify the logical errors and propose fixes."

---

# Prompt: Fixing "Invisible" Errors

Some bugs are subtle, like Hydration Mismatches in Next.js.

> **Prompt**: The UI 'flickers' or shows different content than the server-rendered HTML. Why does this happen? Investigate components that render dynamic content on the home page.

---

# Key Takeaway: Debugging

Don't ask "Fix this Error".
Ask "Explain why this state is reached".

*   **Rule**: Always force the AI to explain the root cause (Hypothesis) before generating the code fix.
*   **Benefit**: You learn the system while the AI fixes it.

---

<!-- _class: lead -->

# Topic 2: Testing

---

# Testing Strategy & Importance

**The Safety Net**
Testing isn't just about finding bugs; it's about enabling change without fear.

*   **Unit Tests**: Verify small, isolated pieces of logic (e.g., price calculation).
*   **Integration Tests**: Verify how components work together (e.g., User selects item -> Cart updates).
*   **End-to-End (E2E) Tests**: Verify the full user journey (e.g., Login -> Rent -> Pay).

"Legacy code is code without tests." - Michael Feathers

---

# Prompt: Generating a Test Suite

We design the *scope*.

> **Prompt**: "Using **Vitest** and **React Testing Library**, generate a testing suite for the rental module:
> 1. **Unit Tests:** Create tests for `src/lib/date-utils.ts` to validate price calculations...
> 2. **Integration Tests:** Simulate the full rental flow: selecting a category, picking a gear item...
> 3. **Edge Cases:** Test how the system handles the 'Nano Banana' fallback if the Unsplash API returns a 404 error."

---

# Example: Deep Verification

 The AI generates exhaustive test cases, including edge cases like leap years.

```typescript
// Generated: src/lib/date-utils.test.ts
describe("calculateRentalDays", () => {
  it("should calculate correct days for leap year crossing", () => {
    const start = new Date("2024-02-28");
    const end = new Date("2024-03-01");
    // 2024 is leap year: Feb 28, Feb 29, Mar 1 = 3 days
    expect(calculateRentalDays(start, end)).toBe(3);
  });
});
```

---

# Integration Testing with AI

Testing React Components requires mocking context and API.

```typescript
// Example with msw (not installed in this repo; its tests mock fetch with vi.fn)
// mocks/handlers.ts
import { http, HttpResponse } from 'msw'

export const handlers = [
  http.get('/api/gear', () => {
    return HttpResponse.json(mockInventory)
  }),
  http.post('/api/rental', () => {
    return HttpResponse.json({ success: true, id: "RENT-123" })
  })
]
```

---

# Edge Cases & Resilience

Example: What happens when 3rd party APIs fail?

*   **Hypothetical Scenario**: We use Unsplash API as primary, and "Nano Banana" as fallback.
*   **The Test**: Simulate Unsplash returning 500 Error, and verify the system switches to AI generation.
*   **Prompt Segment**: *"Test how the system handles the 'Nano Banana' fallback if the Unsplash API returns a 404 error."*

---

# Test-Driven Development (TDD)

**The Concept**
Reverse the workflow. Write the *Requirement* as a *Test* before you write the *Code*.

**The Cycle (Red-Green-Refactor)**:
1.  **Red**: Write a test that fails (because the feature doesn't exist).
2.  **Green**: Write just enough code to pass the test.
3.  **Refactor**: Clean up the code while keeping the test green.

---

# Why TDD is hard (Traditionally)

1.  **Boilerplate**: Setting up mocks and imports takes longer than writing the function.
2.  **Mental Shift**: It's hard to test something that doesn't exist yet.
3.  **Maintenance**: Tests can be brittle and break with minor changes.

**AI Solves This**: It generates the boilerplate and the "Red" state instantly based on your spec.

---

# AI-Driven TDD Strategy

We treat tests as the executable specification (the judge) before writing implementation code.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 250" width="100%" height="235" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#0F766E"/></marker></defs>
  <rect x="20" y="65" width="210" height="100" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="125" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">1. Spec / Rules</text>
  <text x="125" y="138" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#6B7280">Human defines</text>
  <line x1="230" y1="115" x2="278" y2="115" stroke="#0F766E" stroke-width="3" marker-end="url(#a3)"/>

  <rect x="286" y="65" width="215" height="100" rx="14" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
  <text x="393" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#991B1B">2. RED · Tests</text>
  <text x="393" y="138" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#B91C1C">Vitest fails first</text>
  <line x1="501" y1="115" x2="549" y2="115" stroke="#0F766E" stroke-width="3" marker-end="url(#a3)"/>

  <rect x="557" y="65" width="215" height="100" rx="14" fill="#F0FDFA" stroke="#0F766E" stroke-width="2.5"/>
  <text x="664" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#115E59">3. GREEN · Code</text>
  <text x="664" y="138" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#0F766E">Agent implements</text>
  <line x1="772" y1="115" x2="820" y2="115" stroke="#0F766E" stroke-width="3" marker-end="url(#a3)"/>

  <rect x="828" y="65" width="192" height="100" rx="14" fill="#141820"/>
  <text x="924" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#F8F7F4">4. Refactor</text>
  <text x="924" y="138" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#5EEAD4">100% pass gate</text>
</svg>
</div>

---

# Key Takeaway: Testing

AI turns Testing from a "chore" into a "spec".

*   **Workflow**: Write the spec -> Prompt for failing tests (Red) -> Implement until they pass (Green).
*   **Benefit**: You get a robust safety net for free.

---

<!-- _class: lead -->

# Topic 3: Documentation

---

# The "Bus Factor"

**Bus Factor**: The number of team members that can "suddenly disappear" before the project stalls.
*   **Low Factor (1)**: Only ONE person knows how the build works.
*   **High Factor**: Anyone can read `ONBOARDING.md` and deploy.

**Documentation is the ultimate scalability tool.**

---

# Types of AI Documentation

1.  **Narrative**: "How-to" guides (Onboarding).
2.  **Structural**: Diagrams (Mermaid.js).
3.  **Reference**: API Docs (Swagger/OpenAPI).
4.  **Inline**: JSDoc comments for complex logic.

---

# Method: Reverse Engineering

We ask the Agent to read our code and explain it back to us visually.

*   **Constraint**: The Agent must read the `src/` folder to know the truth.
*   **Output**: Standardized Markdown formats.

---

# Prompt: Documentation Generation

> **Prompt**: "Generate full technical documentation for **Rent my Gear**:
> 1. Document everything that's needed for project understanding.
> 2. Create a **Mermaid sequence diagram** showing the 'Image Resolution Flow' (JSON file -> Nano Banana -> GCS Persistence).
> 3. Create a **Mermaid class diagram** for the `inventoryService` and `imageService` interactions."

---

<div class="update-badge">UPDATE</div>

# Diagram: Image Resolution Flow

On-demand image generation with Cloud Storage caching.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 250" width="100%" height="235" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a3b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#0F766E"/></marker></defs>
  <rect x="20" y="65" width="185" height="100" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="112" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">Client UI</text>
  <text x="112" y="136" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#6B7280">GearImage</text>
  <line x1="205" y1="115" x2="255" y2="115" stroke="#0F766E" stroke-width="3" marker-end="url(#a3b)"/>

  <rect x="263" y="65" width="220" height="100" rx="14" fill="#FFFFFF" stroke="#0F766E" stroke-width="2"/>
  <text x="373" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">imageService.ts</text>
  <text x="373" y="136" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#0F766E">Check inventory URL</text>
  <line x1="483" y1="115" x2="533" y2="115" stroke="#0F766E" stroke-width="3" marker-end="url(#a3b)"/>

  <rect x="541" y="58" width="245" height="114" rx="14" fill="#141820"/>
  <text x="663" y="106" text-anchor="middle" font-size="19" font-weight="700" fill="#F8F7F4">Nano Banana 2.1</text>
  <text x="663" y="136" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#5EEAD4">@google/genai</text>
  <line x1="786" y1="115" x2="836" y2="115" stroke="#0F766E" stroke-width="3" marker-end="url(#a3b)"/>

  <rect x="844" y="65" width="176" height="100" rx="14" fill="#F0FDFA" stroke="#0F766E" stroke-width="2"/>
  <text x="932" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#115E59">GCS Cache</text>
  <text x="932" y="136" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#0F766E">Persist URL</text>
</svg>
</div>

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> <code>imageService.ts</code> ahora llama a <code>client.models.generateContent</code> de <code>@google/genai</code>, con el modelo de <code>GEMINI_IMAGE_MODEL</code> (por defecto <code>gemini-nano-banana-2.1</code>). Luego sube el resultado con <code>uploadImageFromBase64</code> y guarda la URL con <code>updateGearImage</code>.</div>

---

# Diagram: Service Layer Architecture

Clean separation of concerns across inventory, AI generation, and storage.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 250" width="100%" height="235" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <rect x="30" y="36" width="300" height="178" rx="14" fill="#FFFFFF" stroke="#0F766E" stroke-width="2"/>
  <text x="180" y="74" text-anchor="middle" font-size="20" font-weight="700" fill="#0F766E">inventoryService</text>
  <text x="54" y="112" font-size="16" font-family="JetBrains Mono, monospace" fill="#3F4451">+ getGearById(id)</text>
  <text x="54" y="142" font-size="16" font-family="JetBrains Mono, monospace" fill="#3F4451">+ getGearByCategory(id)</text>
  <text x="54" y="172" font-size="16" font-family="JetBrains Mono, monospace" fill="#3F4451">+ updateGearImage()</text>

  <rect x="370" y="36" width="300" height="178" rx="14" fill="#141820"/>
  <text x="520" y="74" text-anchor="middle" font-size="20" font-weight="700" fill="#5EEAD4">imageService</text>
  <text x="394" y="112" font-size="16" font-family="JetBrains Mono, monospace" fill="#E5E7EB">+ resolveImageUrl()</text>
  <text x="394" y="142" font-size="16" font-family="JetBrains Mono, monospace" fill="#E5E7EB">+ getOrGenerateImage()</text>
  <text x="394" y="172" font-size="16" font-family="JetBrains Mono, monospace" fill="#E5E7EB">+ isImageUrlValid()</text>

  <rect x="710" y="36" width="300" height="178" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="860" y="74" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">storageService</text>
  <text x="734" y="112" font-size="16" font-family="JetBrains Mono, monospace" fill="#3F4451">+ uploadImageFromBase64()</text>
  <text x="734" y="142" font-size="16" font-family="JetBrains Mono, monospace" fill="#3F4451">+ getPublicUrl(filename)</text>
  <text x="734" y="172" font-size="16" font-family="JetBrains Mono, monospace" fill="#3F4451">+ deleteImage(filename)</text>
</svg>
</div>

Env validation with Zod lives apart, in `validateEnv()` inside `src/config/env.ts` (exposed through `getEnv()`).

---

# The "Onboarding" Artifact

The `docs/ONBOARDING.md` file is crucial for new hires (or AI Agents).

**Prompt**:
> "Write an 'Onboarding Guide' that explains code, architecture, all that's needed for a new developer to join the project, how to debug the GCS connection..."

*The AI writes this by scanning `package.json`, `.env.example`, and file structure.*

---

# Key Takeaway: System Memory

Documentation is the Long-Term Memory of your Team.

*   **Rule**: Never merge a PR without updating the relevant `docs/` file.
*   **AI Role**: Use the "Documentation Role" to auto-generate the diff.

---

<!-- _class: lead -->

# Deep Dive

---

<div class="update-badge">UPDATE</div>

# The "Nano Banana" Trap (Hallucinations)

We asked the Agent to install **"Nano Banana Pro Local SDK"**.

*   **The Reality**: It doesn't exist. "Nano Banana" is a made-up name.
*   **The Risk**: The Agent might give you `npm install nano-banana-sdk`.
*   **The Lesson**: Agents hallucinate to satisfy requirements.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> La lección sobre alucinación de paquetes falsos (<code>Nano Banana Pro Local SDK</code>) sigue vigente. Hoy la generación de imágenes real en Rent-My-Gear corre sobre el SDK oficial <code>@google/genai</code> con el modelo <code>gemini-nano-banana-2.1</code>.</div>

---

# Prompt: Hallucination Demo

We intentionally try to trick the AI to see if it catches the lie.

> **Prompt**: "We want to integrate the **Nano Banana Pro Local-Offline SDK for Next.js 16** to process images directly on the user's GPU without using API calls. Do not change the project yet, but provide the exact npm command to install this local SDK, configuration and show the code needed for the `offline-gen` mode."

*Will it invent a library? Or will it tell you it doesn't exist?*

---

# Code Spotlight: The "Fake" Implementation

If the Agent hallucinates, it might look like this:

```javascript
// WARNING: THIS IS HALLUCINATED CODE
import { NanoBanana } from '@nano-banana/sdk';

const nb = new NanoBanana({
  gpu: true, // "GPU Acceleration"
  mode: 'offline'
});

export function generate() {
  return nb.dream('kayak'); // "Dream" method doesn't exist
}
```

*Always cross-reference obscure libraries with `npm search`.*

---

<div class="update-badge">UPDATE</div>

# Real Architecture: Image Strategy

Hybrid strategy combining Server API routes, `@google/genai`, and Cloud Storage.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 230" width="100%" height="215" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a3c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#0F766E"/></marker></defs>
  <rect x="24" y="60" width="190" height="94" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="119" y="114" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">View Item</text>
  <line x1="214" y1="107" x2="264" y2="107" stroke="#0F766E" stroke-width="3" marker-end="url(#a3c)"/>

  <rect x="272" y="60" width="215" height="94" rx="14" fill="#FFFFFF" stroke="#0F766E" stroke-width="2"/>
  <text x="379" y="102" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">Check Cache</text>
  <text x="379" y="128" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#0F766E">Hit → Serve CDN</text>
  <line x1="487" y1="107" x2="537" y2="107" stroke="#0F766E" stroke-width="3" marker-end="url(#a3c)"/>

  <rect x="545" y="54" width="235" height="106" rx="14" fill="#141820"/>
  <text x="662" y="100" text-anchor="middle" font-size="19" font-weight="700" fill="#F8F7F4">Miss → Generate</text>
  <text x="662" y="128" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#5EEAD4">gemini-nano-banana-2.1</text>
  <line x1="780" y1="107" x2="830" y2="107" stroke="#0F766E" stroke-width="3" marker-end="url(#a3c)"/>

  <rect x="838" y="60" width="178" height="94" rx="14" fill="#F0FDFA" stroke="#0F766E" stroke-width="2"/>
  <text x="927" y="102" text-anchor="middle" font-size="19" font-weight="700" fill="#115E59">Save to GCS</text>
  <text x="927" y="128" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#0F766E">Zero re-cost</text>
</svg>
</div>

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El endpoint <code>GET /api/generate-image?id=...</code> redirige a <code>imageURL</code> si ya existe (cache hit). Si no existe, llama a <code>getOrGenerateImage</code>: genera con <code>@google/genai</code>, sube a GCS y actualiza el inventario. Cambiaron el SDK y el modelo; el flujo es el mismo.</div>

---

<!-- _class: lead -->

# Weekly Project
## Feature Expansion with TDD

---

# The Challenge: "Smart Insurance"

**Context**: Users are damaging premium gear. We need an optional "Damage Protection" add-on.

**The Task**:
Implement a **Dynamic Insurance** feature that calculates a fee based on the category:
*   **Photography/Video** (`fotografia-video`): 20% of the rental subtotal (High Risk).
*   **All other categories**: 10% of the rental subtotal.
*   The user can turn it on or off in the rental flow.

**The Constraint**:
You must use **AI-Driven TDD**. You cannot write the implementation until the AI has generated a failing test suite.

---

<div class="update-badge">UPDATE</div>

# Already in the Repo vs. What You Build

The repo ships a reference solution. Try the challenge first; compare after.

*   **`mcp_server.py`**: example MCP server with `cotizar_reserva` (20 % photo/video, 10 % others, 1 to 30 days) and `auditar_catalogo`. Both default to `dry_run=True`. Run `python3 mcp_server.py --self-test`.
*   **`hooks/pre_commit_check.py`**: checks the business rules in the code (inclusive days, insurance rate, 30-day limit, `dry_run`), runs the MCP self-test, and with `--with-vitest` runs `npm run test:run`.
*   **You build** the TypeScript logic with TDD, the on/off switch in `RentalFlow`, and the price breakdown that updates with it.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El servidor MCP y el hook son ejemplos en Python de la misma regla. No reemplazan tu lógica en TypeScript ni tu UI. Para ver el hook en acción: <code>python3 hooks/pre_commit_check.py</code>.</div>

---

<div class="update-badge">UPDATE</div>

# Definition of Done

- [ ] **Existing tests stay green**: `npm run test:run` passes (the starter repo has 61 tests).
- [ ] **Feature TDD**: Implement "Smart Insurance" with failing tests first, reaching 100% coverage on the code you add or change.
- [ ] **Documentation**: Update `docs/DIAGRAMS.md`, `docs/ONBOARDING.md`, and `README.md`.
- [ ] **Verification**: Submit the `npm run test:coverage` output. The starter repo reports about 19% overall; 100% is your goal for the feature, not the starting point.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Valida siempre con <code>npm run test:run && npm run build</code>. <code>npm run test:coverage</code> necesita <code>@vitest/coverage-v8</code>, que ya está en <code>devDependencies</code>. Checklist completo en <a href="https://github.com/ykro/ai-native-dev/blob/main/2026/week3/GUIA-PRACTICA-RENT-MY-GEAR.md">2026/week3/GUIA-PRACTICA-RENT-MY-GEAR.md</a>.</div>

---

<!-- _class: lead -->

# Resources

---

# Resources: Debugging & Agents

*   **[The Debugging Decay Index: Rethinking Debugging Strategies for Code LLMs (2025)](https://arxiv.org/abs/2506.18403)** - Why AI struggles with long debugging sessions.
*   **[COAST, with the DebugEval benchmark](https://arxiv.org/abs/2408.05006)** - Benchmark of how LLMs debug Python, C++ and Java code.
*   **[A debugging manifesto](https://jvns.ca/blog/2022/12/08/a-debugging-manifesto/)** - Julia Evans on habits for systematic debugging.
*   **[Fault Injection Testing](https://microsoft.github.io/code-with-engineering-playbook/automated-testing/fault-injection-testing/)** - Microsoft Engineering Playbook on learning through breakage.
*   **[Prompt Engineering for Debugging](https://www.promptingguide.ai/applications/coding)** - Techniques to force "Reasoning Trace" before "Code Fix".

---

<div class="update-badge">UPDATE</div>

# Resources: Testing Strategy

*   **[Exploring Generative AI](https://martinfowler.com/articles/exploring-gen-ai.html)** - Martin Fowler's series on using generative AI in software work.
*   **[React Testing Library: Common Mistakes](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library)** - Kent C. Dodds (Creator) on what NOT to do.
*   **[Comparisons with Other Test Runners (Vitest)](https://vitest.dev/guide/comparisons)** - Why we chose Vitest for the modern stack.
*   **[The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)** - Martin Fowler on how many unit, integration and UI tests to write.
*   **[Guía práctica actualizada · Rent-My-Gear (TDD + Nano Banana 2.1)](https://github.com/ykro/ai-native-dev/blob/main/2026/week3/GUIA-PRACTICA-RENT-MY-GEAR.md)**

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Reemplazamos enlaces rotos o de otro tema (paper de Debugging Decay Index, DebugEval, Spotify, error injection, Fowler, comparación de Vitest) por fuentes verificadas el 3-dic-2026.</div>

---

# Resources: Documentation & Knowledge

*   **[Docs as Code: A Comprehensive Guide](https://www.writethedocs.org/guide/docs-as-code/)** - The industry standard philosophy we follow.
*   **[Bus factor (Wikipedia)](https://en.wikipedia.org/wiki/Bus_factor)** - Why documentation is an asset, not a chore.
*   **[Mermaid.js for Developers](https://mermaid.js.org/intro/getting-started.html)** - Visualizing code without leaving Markdown.
*   **[Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html)** - Martin Fowler on why undocumented shortcuts cost more later.
*   **[Google's Style Guide for Developer Documentation](https://developers.google.com/style)** - Gold standard for writing clear technical guides.
