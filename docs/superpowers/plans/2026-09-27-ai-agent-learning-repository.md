# AI Agent Learning Repository Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish the existing AI learning Git history as a safe public GitHub portfolio named `ai-agent-learning-journey`, initialize its Agent curriculum knowledge base, and establish a verified daily commit workflow.

**Architecture:** Keep the existing local Git repository and its approved roadmap history, but explicitly stage only public AI learning artifacts. Organize learning evidence into foundations, daily labs, knowledge notes, projects, and progress records; use GitHub CLI for authenticated public repository creation and Git for daily pushes.

**Tech Stack:** Git, GitHub CLI, Markdown, Python 3, PowerShell, Hugging Face Agents Course, Codex heartbeat automation

## Global Constraints

- The GitHub repository name is exactly `ai-agent-learning-journey`.
- The repository is public and uses `main` as its default branch.
- The Hugging Face Agents Course is the primary source, initially pinned to revision `b3946b1d09d29c65736e219d48a8a736a2c52154`.
- Daily study remains 50% foundations and 50% projects within a four-hour session.
- Never commit API keys, `.env`, virtual environments, model weights, caches, personal paths, or unrelated learning documents.
- Stage explicit paths only; do not use `git add .` while unrelated local files exist.
- Do not modify or delete the current untracked files owned by the user.

---

### Task 1: Add the public repository safety boundary and portfolio entry point

**Files:**
- Create: `.gitignore`
- Create: `.env.example`
- Create: `README.md`

**Interfaces:**
- Consumes: the existing Git repository and approved repository design.
- Produces: the public tracking boundary, environment contract, and repository landing page used by every later task.

- [ ] **Step 1: Create `.gitignore` with explicit local exclusions**

```gitignore
# Secrets
.env
.env.*
!.env.example

# Python
.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/

# IDE and OS
.idea/
.vscode/
.DS_Store
Thumbs.db

# Generated artifacts
*.pt
*.pth
outputs/
artifacts/
data/

# Local Codex planning and diagnostics
.codex-diagnostics/
task_plan.md
findings.md
progress.md

# Unrelated local study material
物理考试诊断与九年级上册学习规划.md
```

- [ ] **Step 2: Verify local-only files are ignored**

Run:

```powershell
git check-ignore -v .codex-diagnostics task_plan.md findings.md progress.md '物理考试诊断与九年级上册学习规划.md'
```

Expected: one matching `.gitignore` rule for every listed path.

- [ ] **Step 3: Create `.env.example` without credentials**

```dotenv
# Copy this file to .env and fill values locally. Never commit .env.
HF_TOKEN=
OPENAI_API_KEY=
LANGSMITH_API_KEY=
```

- [ ] **Step 4: Create the portfolio `README.md`**

```markdown
# AI Agent Learning Journey

面向 AI Agent 开发工程师岗位的长期学习与项目仓库。

## Learning Strategy

- 每天约 4 小时：基础理解 2 小时，项目实践 2 小时
- 每个概念都经过费曼复述、最小代码、单变量实验和结果验证
- 每天只提交经过检查、可以复现的学习成果

## Primary Curriculum

主线教材：[Hugging Face Agents Course](https://github.com/huggingface/agents-course)

当前路线：

1. Agent 基础、消息、工具调用与 ReAct
2. LangGraph 状态与工作流
3. 可观测性与 Agent 评估
4. Agentic RAG
5. 可测试的综合项目

## Repository Map

- `roadmap/`：长期路线与阶段目标
- `knowledge-base/`：概念笔记和资料来源
- `fundamentals/`：基础练习
- `labs/`：每日可运行实验
- `projects/`：可展示项目
- `progress/`：经过验证的学习记录

## Current Status

已完成 Python、NumPy、经典机器学习、模型评估和 PyTorch 基础训练流程，正在进入 AI Agent 工程主线。

## Evidence Standard

一个学习任务只有同时具备可运行代码、运行证据、自己的解释和至少一次单变量实验，才会进入本仓库。
```

- [ ] **Step 5: Check that only intended new files are visible**

Run:

```powershell
git status --short
```

Expected: `.gitignore`, `.env.example`, and `README.md` are untracked; the unrelated files no longer appear because they are ignored.

---

### Task 2: Initialize the curriculum knowledge base and first daily workspace

**Files:**
- Create: `roadmap/learning-roadmap.md`
- Create: `knowledge-base/sources.md`
- Create: `knowledge-base/concepts/README.md`
- Create: `fundamentals/unit-01/README.md`
- Create: `labs/day-001/README.md`
- Create: `projects/README.md`
- Create: `progress/learning-log.md`

**Interfaces:**
- Consumes: `docs/superpowers/specs/2026-07-14-ai-learning-roadmap-design.md` and the selected Hugging Face course revision.
- Produces: the stable locations used for all future notes, exercises, project work, and progress evidence.

- [ ] **Step 1: Copy the approved long-term roadmap into the public structure**

Run:

```powershell
New-Item -ItemType Directory -Force roadmap | Out-Null
Copy-Item 'docs/superpowers/specs/2026-07-14-ai-learning-roadmap-design.md' 'roadmap/learning-roadmap.md'
```

Expected: `roadmap/learning-roadmap.md` is byte-for-byte identical to the approved design.

Verify:

```powershell
(Get-FileHash 'docs/superpowers/specs/2026-07-14-ai-learning-roadmap-design.md').Hash -eq (Get-FileHash 'roadmap/learning-roadmap.md').Hash
```

Expected: `True`.

- [ ] **Step 2: Create `knowledge-base/sources.md`**

```markdown
# Learning Sources

## Primary Source

- Course: [Hugging Face Agents Course](https://github.com/huggingface/agents-course)
- Reviewed revision: `b3946b1d09d29c65736e219d48a8a736a2c52154`
- Prerequisites: basic Python and basic LLM knowledge

Selected sequence:

1. Unit 0: setup and orientation
2. Unit 1: agent fundamentals
3. Unit 2.3: LangGraph
4. Bonus Unit 2: observability and evaluation
5. Unit 3: Agentic RAG
6. Unit 4: final evaluated project

Smolagents and LlamaIndex are intentionally deferred until one complete LangGraph project has been built and evaluated.

## Secondary References

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python): production-oriented tools, handoffs, guardrails, sessions, and tracing
- [Microsoft AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners): design patterns, MCP, memory, deployment, and security
- [GenAI Agents](https://github.com/NirDiamant/GenAI_Agents): later-stage project and experiment bank

Secondary references support specific gaps; they do not replace the primary sequence.
```

- [ ] **Step 3: Create `knowledge-base/concepts/README.md`**

```markdown
# Concept Notes

Each note answers four questions:

1. What problem does this concept solve?
2. How does it work in my own words?
3. What is the smallest runnable example?
4. What failure mode or trade-off did I observe?

Notes are written after recall and experiment, not copied from source material.
```

- [ ] **Step 4: Create `fundamentals/unit-01/README.md`**

```markdown
# Unit 01: Agent Fundamentals

## Completion Targets

- Explain the difference between an LLM call, a workflow, and an Agent.
- Describe messages, tools, observations, and the ReAct loop.
- Explain why an Agent needs termination conditions and bounded retries.
- Map a tool schema to a normal Python function signature.

## Evidence

- One Feynman note in `knowledge-base/concepts/`
- One minimal tool-calling loop in `labs/`
- One controlled failure experiment
- One short evaluation table
```

- [ ] **Step 5: Create `labs/day-001/README.md`**

```markdown
# Day 001: What Makes an Agent?

## Foundation Block

- Read Hugging Face Agents Course Unit 0 and the opening section of Unit 1.
- Explain from memory: model, tool, observation, action, and stopping condition.
- Draw the loop as plain text: user input -> model decision -> tool -> observation -> next decision.

## Project Block

- Implement two deterministic Python tools without an Agent framework.
- Create a small router that selects one tool from structured input.
- Add one unsupported request and verify that the router fails safely.

## Completion Evidence

- runnable Python file
- at least three assertions
- captured command output
- one paragraph explaining why a tool-calling loop is more than a single model call
```

- [ ] **Step 6: Create `projects/README.md`**

```markdown
# Portfolio Projects

Projects enter this directory only when they include:

- a clear user problem
- reproducible setup
- tests or an evaluation dataset
- error analysis
- safety and cost considerations
- a concise demonstration in the root README
```

- [ ] **Step 7: Create `progress/learning-log.md`**

```markdown
# Learning Log

## 2026-09-27

- Selected the Hugging Face Agents Course as the primary curriculum.
- Narrowed the framework path to LangGraph before broader comparison.
- Defined a 50% foundations and 50% projects daily workflow.
- Prepared a public, evidence-based GitHub portfolio structure.
```

- [ ] **Step 8: Verify all required paths exist**

Run:

```powershell
$required = @(
  'README.md',
  '.gitignore',
  '.env.example',
  'roadmap/learning-roadmap.md',
  'knowledge-base/sources.md',
  'knowledge-base/concepts/README.md',
  'fundamentals/unit-01/README.md',
  'labs/day-001/README.md',
  'projects/README.md',
  'progress/learning-log.md'
)
$required | ForEach-Object { [pscustomobject]@{ Path = $_; Exists = Test-Path $_ } }
```

Expected: every row has `Exists = True`.

---

### Task 3: Verify, commit, and normalize the local repository

**Files:**
- Stage: `.gitignore`
- Stage: `.env.example`
- Stage: `README.md`
- Stage: `roadmap/learning-roadmap.md`
- Stage: `knowledge-base/sources.md`
- Stage: `knowledge-base/concepts/README.md`
- Stage: `fundamentals/unit-01/README.md`
- Stage: `labs/day-001/README.md`
- Stage: `projects/README.md`
- Stage: `progress/learning-log.md`

**Interfaces:**
- Consumes: all public files created in Tasks 1 and 2.
- Produces: a reviewed `main` branch commit ready for public push.

- [ ] **Step 1: Stage only the explicit public files**

Run:

```powershell
git add -- .gitignore .env.example README.md roadmap/learning-roadmap.md knowledge-base/sources.md knowledge-base/concepts/README.md fundamentals/unit-01/README.md labs/day-001/README.md projects/README.md progress/learning-log.md
```

- [ ] **Step 2: Inspect the staged file list**

Run:

```powershell
git diff --cached --name-status
```

Expected: exactly the ten paths listed above; no `.env`, personal document, virtual environment, cache, or model file.

- [ ] **Step 3: Run whitespace and secret checks**

Run:

```powershell
git diff --cached --check
git diff --cached | Select-String -Pattern '(sk-[A-Za-z0-9_-]{16,}|hf_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY)'
```

Expected: both commands produce no findings.

- [ ] **Step 4: Commit the initial public structure**

Run:

```powershell
git commit -m 'chore: initialize AI agent learning journey'
```

Expected: one commit containing the ten reviewed public files.

- [ ] **Step 5: Rename the default branch and inspect history**

Run:

```powershell
git branch -M main
git status --short --branch
git log -3 --oneline --decorate
```

Expected: current branch is `main`, working tree has no visible unrelated files because they are ignored, and the design plus initialization commits are present.

---

### Task 4: Authenticate and publish the public GitHub repository

**Files:**
- Modify Git metadata: add remote `origin`.
- External resource: create public GitHub repository `ai-agent-learning-journey`.

**Interfaces:**
- Consumes: the verified local `main` branch from Task 3.
- Produces: an authenticated `origin` and a public remote branch tracking local `main`.

- [ ] **Step 1: Install GitHub CLI with Windows Package Manager**

Run:

```powershell
winget install --id GitHub.cli -e --source winget --accept-package-agreements --accept-source-agreements
```

Expected: GitHub CLI installs successfully. Start a new shell if `gh` is not immediately on `PATH`.

- [ ] **Step 2: Verify GitHub CLI and authenticate in the browser**

Run:

```powershell
gh --version
gh auth login --hostname github.com --git-protocol https --web
gh auth status
```

Expected: the user completes GitHub OAuth in the browser and `gh auth status` reports an authenticated GitHub account with Git operations configured for HTTPS.

- [ ] **Step 3: Confirm the target name is unused under the authenticated account**

Run:

```powershell
$owner = gh api user --jq .login
gh repo view "$owner/ai-agent-learning-journey"
```

Expected before creation: `gh repo view` reports that the repository is not found. If it already exists, stop and inspect it rather than overwriting or attaching the wrong remote.

- [ ] **Step 4: Create and push the public repository**

Run:

```powershell
gh repo create ai-agent-learning-journey --public --source . --remote origin --push
```

Expected: GitHub creates the repository without generated starter files, adds `origin`, pushes `main`, and configures upstream tracking.

- [ ] **Step 5: Verify remote identity, visibility, branch, and URL**

Run:

```powershell
git remote -v
git status --short --branch
gh repo view --json nameWithOwner,visibility,defaultBranchRef,url
```

Expected:

- `origin` points to the authenticated user's `ai-agent-learning-journey` repository.
- visibility is `PUBLIC`.
- default branch is `main`.
- local `main` tracks `origin/main` with no pending commits.

---

### Task 5: Connect daily supervision to the verified commit workflow

**Files:**
- No repository file changes.
- External configuration: update the existing daily learning heartbeat if one exists; do not create a duplicate schedule.

**Interfaces:**
- Consumes: the public remote and daily evidence standard.
- Produces: a daily supervision prompt that only commits and pushes completed, verified work.

- [ ] **Step 1: Inspect existing automations for the daily AI learning heartbeat**

Inspect `$CODEX_HOME/automations/*/automation.toml` and use the Codex automation tool in `view` mode for the matching automation. Preserve its existing schedule, status, destination, and notification policy.

Expected: exactly one existing daily learning automation is identified. If none exists, report that state before creating a new schedule.

- [ ] **Step 2: Update the heartbeat prompt without changing its schedule**

Use this complete prompt:

```text
Continue supervising my AI Agent engineering study in the current thread. Follow the repository curriculum and keep each day within four hours, split evenly between foundations and project practice. Start from the next incomplete task. Require runnable code, observable output, my own explanation, and one controlled experiment. Review the evidence and correct misunderstandings before advancing. When the day's work is complete, inspect the Git diff, run relevant checks, scan staged changes for secrets, commit only the intended daily files using the repository convention, and push main to origin. Never commit .env files, credentials, virtual environments, caches, model weights, personal paths, or unrelated documents. If no verified learning work exists, do not create an empty commit and ask me for the missing evidence instead.
```

Expected: the existing heartbeat retains its original recurrence and now includes the safe daily commit workflow.

- [ ] **Step 3: Run the final local and remote preflight**

Run:

```powershell
git status --short --branch
git log -3 --oneline --decorate
git ls-remote --heads origin main
gh repo view --json visibility,defaultBranchRef,url
```

Expected: local `main` is synchronized with `origin/main`, the remote main SHA exists, visibility is `PUBLIC`, and the default branch is `main`.

- [ ] **Step 4: Record the first daily workflow rule**

No new commit is created for an empty day. The next commit is created only after the learner completes the concrete Day 001 evidence defined in `labs/day-001/README.md`.
