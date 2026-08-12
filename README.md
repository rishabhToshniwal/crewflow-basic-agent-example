# Test Flow — Poet & Poetry Judge

A [CrewAI](https://www.crewai.com) Flow that writes a short poem on a topic you provide, has a judge review it, and retries once with feedback if the poem is disapproved.

## Agents

| Agent | Role | What it does |
|-------|------|----------------|
| **Poet** | Writes / revises | Creates a 2–3 line poem on `{topic}`. On retry it receives the previous poem and judge feedback, revises, and saves via the `write_poem_file` tool under `output/`. |
| **Poetry Judge** | Reviews | Scores the poem as `Approved` or `Disapproved` and returns actionable `feedback` (structured Pydantic output). |

The Flow (`PoetFlow` in `src/test_flow/main.py`) orchestrates them: start → write → judge → approve or retry (max 2 attempts).

## Flow diagram

Based on a real run with topic **"AI is mess"** (disapproved once, then stopped at attempt 2):

```mermaid
flowchart TD
    A[Start: enter topic] --> B[Poet writes poem]
    B --> C[Poetry Judge reviews]
    C --> D{Approved or trials >= 2?}
    D -->|No: Disapproved| E[Retry with poem + feedback]
    E --> B
    D -->|Yes| F[Finish: print poem, feedback, trials]
```

Example path from that run:

1. **Attempt 1** — Poet writes; Judge **Disapproves** and returns feedback  
2. **Attempt 2** — Poet revises using previous poem + feedback; Judge may still disapprove  
3. **Finish** — Flow stops at `trials >= 2` and prints the final poem

## Setup

1. Copy env template and set your key:

```bash
cp .env.example .env
```

2. Install dependencies (from this project folder):

```bash
crewai install
# or: uv sync
```

## Run

```bash
crewai run
```

You will be prompted for a topic. Poems are written under `output/`.

Optional: plot the flow graph with `crewai flow plot` (or the project’s `plot()` entrypoint).
