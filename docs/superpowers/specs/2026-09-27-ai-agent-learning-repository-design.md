# AI Agent Learning Repository Design

## Goal

Create a public GitHub repository named `ai-agent-learning-journey` that records a structured path toward AI Agent engineering. The repository must serve both as a learning knowledge base and as a job-ready portfolio.

The learning program uses the Hugging Face Agents Course as its primary source and keeps the existing daily split:

- 50% foundations: concepts, recall, and focused experiments
- 50% projects: runnable code, tests, evaluation, and iteration

## Source Curriculum

Primary source:

- Repository: `https://github.com/huggingface/agents-course`
- Initial reviewed revision: `b3946b1d09d29c65736e219d48a8a736a2c52154`

Selected path:

1. Unit 0: environment and course orientation
2. Unit 1: agent fundamentals, messages, tools, and ReAct
3. Unit 2.3: LangGraph only
4. Bonus Unit 2: observability and evaluation
5. Unit 3: Agentic RAG
6. Unit 4: evaluated final project

Smolagents and LlamaIndex are deferred until the learner can build and evaluate a complete LangGraph agent. This prevents framework breadth from replacing conceptual depth.

## Repository Strategy

Publish the existing local Git repository rather than forking the course or creating a disconnected history. Preserve its current AI learning roadmap commit and track only files related to AI and Agent learning.

The repository will be public. Secrets, local environments, caches, generated files, and unrelated learning materials must never be committed.

The default branch will be `main`.

## Structure

```text
ai-agent-learning-journey/
|-- README.md
|-- .gitignore
|-- .env.example
|-- roadmap/
|   `-- learning-roadmap.md
|-- knowledge-base/
|   |-- concepts/
|   `-- sources.md
|-- fundamentals/
|   `-- unit-01/
|-- labs/
|   `-- day-001/
|-- projects/
|-- progress/
|   `-- learning-log.md
`-- docs/
    `-- superpowers/specs/
```

Responsibilities:

- `README.md`: portfolio overview, current stage, verified skills, and project links.
- `roadmap/`: the approved learning sequence and milestones.
- `knowledge-base/concepts/`: short Feynman-style concept notes written in the learner's own words.
- `knowledge-base/sources.md`: source URLs, reviewed revisions, and selection notes.
- `fundamentals/`: small exercises that demonstrate one concept at a time.
- `labs/`: daily experiments with runnable code and recorded observations.
- `projects/`: larger, independently runnable portfolio projects.
- `progress/learning-log.md`: dated evidence of completed work and identified weaknesses.

## Daily Learning Loop

Each four-hour session follows this loop:

1. Study one small concept.
2. Explain it from memory in plain language.
3. Run a minimal example.
4. Change one variable and predict the result before running it.
5. Add a small feature or solve a focused problem.
6. Verify behavior with tests, assertions, metrics, or reproducible output.
7. Record the result and commit the verified work.

A daily submission is complete only when it contains:

- runnable code
- observable output or automated checks
- the learner's explanation
- one controlled experiment
- no credentials or generated clutter

## Commit Policy

Use one coherent commit after the day's work passes review. Examples:

```text
learn(day-001): understand agent messages and tools
lab(day-002): build a minimal tool-calling agent
project: add agentic RAG evaluation
docs: record LangGraph state model
```

Commits must stage explicit files. Broad commands that may include unrelated files, such as `git add .`, are not used while unrelated local files exist.

## Security

- Real API keys belong in an ignored `.env` file.
- `.env.example` contains variable names only.
- Before every push, inspect staged changes and scan for likely secrets.
- Local virtual environments, caches, model weights, datasets, and IDE metadata are ignored unless a small artifact is intentionally required.
- Public output must not contain personal paths, account identifiers, or unrelated documents.

## GitHub Publication

1. Create the local repository structure and safety files.
2. Move or copy the approved AI learning roadmap into the public structure without modifying unrelated local files.
3. Rename the local default branch from `master` to `main`.
4. Authenticate to GitHub using an approved account connection or GitHub CLI login.
5. Create the public repository `ai-agent-learning-journey` without auto-generated files.
6. Add it as `origin` and push `main`.
7. Verify the remote repository visibility, branch, README, and absence of secrets.

## Verification

Before the initial push and every daily push:

- `git status` shows only intended files staged.
- Python exercises run in the documented environment.
- Tests or assertions pass when present.
- links in the README and source manifest are valid.
- a secret scan finds no credentials.
- the remote push succeeds and the expected commit is visible on `main`.

## Success Criteria

The setup is complete when:

- the public GitHub repository exists under the user's account
- `main` contains the initial structure and approved roadmap
- the Hugging Face course and reviewed revision are recorded
- unrelated local files remain untracked and unpublished
- the first daily learning directory is ready for Unit 0 and Unit 1 work
- future sessions can add one verified daily commit without restructuring the repository
