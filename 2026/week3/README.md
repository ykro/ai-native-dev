# Week 3: Debugging, Testing & Documentation

Welcome to Week 3. This week we focus on **Reliability**. You will learn how to use AI Agents not just to write code, but to debug it, test it, and document it professionally.

## Topics Covered

*   **Debugging**: Structured workflows (Context Injection -> Hypothesis -> Fix) to solve logic and state bugs.
*   **Testing**: AI-Driven TDD with Vitest and React Testing Library.
*   **Documentation**: Generating architectural diagrams (Mermaid) and Onboarding guides automatically.
*   **Hallucinations**: Identifying and avoiding "Ghost Libraries" (The Nano Banana Trap).

## Project Preview

| Visual Discovery | Rental Flow |
| :---: | :---: |
| ![Home](rent-my-gear/assets/home_demo.png) | ![Detail](rent-my-gear/assets/detail_demo.png) |


## The AI Native Toolchain
*   **Vitest**: Blazing fast unit test framework.
*   **React Testing Library**: Testing UI components by user interaction.
*   **Mermaid.js**: Diagramming complex flows as code.
*   **Google Cloud Storage**: Asset persistence for our "Smart Image" strategy.
*   **Zod**: Runtime schema validation.

## Directory Structure

### `rent-my-gear/`
The Next.js Application source code.
*   **Stack**: Next.js 16, Tailwind, Shadcn. Requires Node.js 20.9+ (22 recommended).
*   **Docs**: See `docs/` folder for Architecture and Diagrams.

### `prompts/`
Contains the **Prompt Library** for this week.
*   **`prompts.md`**: Includes specific prompt chains for "Guided Debugging", "Generating Test Suites", and "Reverse Engineering Architecture".

### `slides/`
Contains the **Course Materials**.
*   **`slides.md`**: The lecture slides in MARP Markdown format.

## The Challenge: Feature Expansion (TDD)

**Objective**: Add an optional "Smart Insurance" feature to the application using Strict AI-Driven TDD.

**Context**: Users are breaking equipment. We need an optional protection plan.
*   **Photography** (`fotografia-video`): 20% fee on the rental subtotal.
*   **Others**: 10% fee on the rental subtotal.

**What already exists in `rent-my-gear/`** (a reference solution; try the challenge first and compare after):
*   `mcp_server.py`: example MCP server with `cotizar_reserva` and `auditar_catalogo` that already applies the 20% / 10% rule in Python. Run `python3 mcp_server.py --self-test`.
*   `hooks/pre_commit_check.py`: script that checks the business rules and runs the MCP self-test. Run `python3 hooks/pre_commit_check.py`.
*   `getInsuranceRateForCategory` and `calculateInsuranceFee` in `src/lib/date-utils.ts`, and the insurance line in `PriceSummary.tsx`. They always apply the fee.

**What you build in your app**: the TypeScript logic written with TDD (failing tests first), the on/off switch in `RentalFlow`, and the price breakdown that updates when the user turns insurance on or off. The MCP server does not replace any of that.

**Definition of Done**:
- [ ] **Existing tests stay green**: `npm run test:run` passes (the starter repo has 61 tests).
- [ ] **Feature TDD**: Implement "Smart Insurance" with failing tests first, reaching 100% coverage on the code you add or change.
- [ ] **Documentation**: Update `docs/DIAGRAMS.md`, `docs/ONBOARDING.md`, and `README.md`.
- [ ] **Verification**: Submit the output of `npm run test:coverage`. The starter repo reports about 19% overall; 100% is your goal for the feature, not the starting point.

## Resources

### Debugging & Agents
*   [The Debugging Decay Index: Rethinking Debugging Strategies for Code LLMs (2025)](https://arxiv.org/abs/2506.18403)
*   [COAST, with the DebugEval benchmark](https://arxiv.org/abs/2408.05006)
*   [A debugging manifesto (Julia Evans)](https://jvns.ca/blog/2022/12/08/a-debugging-manifesto/)
*   [Prompt Engineering for Debugging](https://www.promptingguide.ai/applications/coding)

### Testing Strategy
*   [Exploring Generative AI (Martin Fowler)](https://martinfowler.com/articles/exploring-gen-ai.html)
*   [React Testing Library: Common Mistakes](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library)
*   [The Practical Test Pyramid (Martin Fowler)](https://martinfowler.com/articles/practical-test-pyramid.html)

### Documentation & Knowledge
*   [Docs as Code: A Comprehensive Guide](https://www.writethedocs.org/guide/docs-as-code/)
*   [Bus factor (Wikipedia)](https://en.wikipedia.org/wiki/Bus_factor)
*   [Google's Style Guide for Dev Docs](https://developers.google.com/style)
