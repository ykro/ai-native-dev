# AI Native Dev

Welcome to the **AI Native Dev** course repository. This 4-week program transforms traditional developers into AI-Native Engineers, mastering the art of coding *with*, *for*, and *by* AI.

## Syllabus

| Week | Topics | Project | Materials |
| :--- | :--- | :--- | :--- |
| **Week 1** | **The AI-Native Mindset**<br><ul><li>Terminology (LLMs, Context Window)</li><li>Prompt Engineering (CoT, ToT)</li><li>Tooling (Antigravity, Claude Code)</li></ul>| **[PawsMatch](./week1/pawsmatch)**<br>Pet Adoption App (React 19 + Vite) | [Slides](./week1/slides/slides.md) |
| **Week 2** | **AI-Driven SDLC**<br><ul><li>Roles (Arch, Frontend, Backend)</li><li>Agent Workflows & Context</li><li>UI/UX Refinement</li></ul> | **[TraveLens](./week2/travelensapp)**<br>AI Travel Planner (Next.js) | [Slides](./week2/slides/slides.md) |
| **Week 3** | **Quality & Verification**<br><ul><li>Structured Debugging</li><li>AI Testing & TDD</li><li>Documentation Generation</li></ul> | **[Rent My Gear](./week3/rent-my-gear)**<br>Rental Marketplace | [Slides](./week3/slides/slides.md) |
| **Week 4** | **Delivery & The Future**<br><ul><li>Decoupled Architecture (BFF)</li><li>Deployment (Cloud Run/Vercel)</li><li>Future of SE (Agentic Dev)</li></ul> | **[TraderPulse](./week4/traderpulse)**<br>Real-Time Finance SaaS (Next.js + FastAPI) | [Slides](./week4/slides/slides.md) |

## Tools & Technologies

*   **Models**: `gemini-3.8-flash` in the apps (see [ACTUALIZACION-MODELOS-Y-CODIGO.md](./ACTUALIZACION-MODELOS-Y-CODIGO.md) for the current model lineup).
*   **Frontend**: Next.js 16, React 19, Vite 8, Tailwind CSS 4, Shadcn/UI.
*   **Runtime**: Node.js 22+ (Rent-My-Gear requires it; the other apps run on 20.9+), Python with `uv` or a `venv`.
*   **Backend**: Python 3.12+, FastAPI, Pydantic.
*   **DevOps**: Docker, Google Cloud Run, Vercel.
*   **Development Environments**: Antigravity, Claude Code, Codex, Gemini CLI.

## Repository Structure

- `/weekX`: Contains the source code, prompts, and specific README for that week.
- `/weekX/prompts`: The "Prompt Library" used to generate the week's project.
- `/weekX/slides`: The Markdown slides for the lecture.

## Instructor

**Adrián Catalán** - *Universidad Galileo* / *Google Developer Expert*

---

> "The specific language matters less. The fundamental understanding of Computing matters more."
