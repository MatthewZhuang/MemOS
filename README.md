<div align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/readme/nebula-atlas-en-dark.png">
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/readme/nebula-atlas-en-light.png">
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/nebula-atlas-en-dark.gif">
    <img width="100%" src="./assets/readme/nebula-atlas-en-light.gif" alt="MemOS 3.0 · Nebula — From Individual Evolution to Co-evolution. Towards Higher Intelligence through Human–Agent Co-evolution. Humans and agents explore together. Their paths meet, then reach a new star."/>
  </picture>
  <p><strong>English</strong> · <a href="README_ZH.md">中文</a> · <a href="https://memos-docs.openmem.net/home/overview/">Docs</a> · <a href="./CHANGELOG.md"><strong>3.0 Changelog</strong></a> · <a href="https://github.com/MemTensor/MemOS/releases">Releases</a></p>
</div>

> **1.0 — Intelligence begins with memory.**
>
> **2.0 — Intelligence evolves through experience.**
>
> **3.0 — Higher intelligence emerges through co-evolution.**

**MemOS is an open-source memory operating system for LLMs and AI agents.** Our goal is for people and agents to learn from each other and solve problems together that none of them could solve alone.

[What's new](#whats-new) · [See it in action](#demo) · [Quick start](#project-memory) · [Supported agents](#integrations) · [Evaluation](#evidence) · [Architecture](#architecture)

<a id="whats-new"></a>
<a id="project-memory-overview"></a>

## What's new in MemOS 3.0 Nebula

**Project Memory** is our first step toward human–agent co-evolution.

- **Shared memory.** You test a method in Claude Code. A teammate using Codex can find the steps, when they apply, and the original conversation.
- **Evolving memory.** Your teammate finds an exception and the team revises its decision. Agents can trace the change and distinguish current decisions from older versions and open disagreements.
- **Co-evolution.** In a fresh session, your agent brings back the exception. Together you refine the method and record what worked for the next person.

<a id="demo"></a>

## See Project Memory in action

Three startup timeouts appear in the project history. Which one should an agent use in a fresh session?

| Project record | Decision state | How to use it |
| --- | --- | --- |
| **Bo · 90 s** | `active` | Apply the value the team approved. |
| Alice · 60 s | `archived` | Explain the change. A cold start took 75 seconds. |
| Chen · 120 s | `conflict` | Flag the disagreement for review. |

**Use 90 seconds.** Chen’s suggestion is the most recent entry, but the team hasn’t approved it.

This table summarizes a run of the MemOS retrieval response code with synthetic records and predefined relationships.

[Inspect the script and output](./examples/project_memory/decision_trace.py) · [Try a complete handoff between two agents](./examples/project_memory/README.md)

<a id="project-memory"></a>

## Quick start

**Already have a project Space?** Confirm that both agents use the same Space in Viewer, then [try three prompts](./examples/project_memory/README.md#try-it).

**Setting up for the first time?** Get a Project Memory endpoint and an [API key](https://memos-dashboard.openmem.net/cn/apikeys/), or [run your own server with Docker Compose](./docker/project-memory/README.md#启动) (Chinese). The plugin requires Node.js 24.12.0+ and npm.

> **Check what gets collected before installing.** Deployment registers the global `memos` command, connects detected agents on the default list and starts recording locally, even for unlinked projects. Once configured, the plugin may upload conversations, tool arguments and results automatically. A new binding can upload up to 1,000 turns from the past 7 days by default. Use an isolated test environment and check the [history settings](./apps/memos-project-memory-plugin/README.md#自动上传与历史补传) (Chinese) before linking.

Run these commands from the root of a checkout that includes the plugin.

```bash
cd apps/memos-project-memory-plugin
npm ci
npm run deploy
npm run viewer
```

In Viewer, open Agent Connections (Agent 接入), disconnect unused agents and [review permissions](./apps/memos-project-memory-plugin/README.md#chatgpt-与-codex-授权) (Chinese). Adjust history uploads in Settings (设置) before connecting the service. Link a test project under Projects and Spaces (项目与空间), then reload the agents.

[Plugin setup](./apps/memos-project-memory-plugin/README.md) (Chinese) · [Cloud API for personal memory](https://memos-docs.openmem.net/memos_cloud/quick_start/) · [Self-hosted REST API](./docs/en/open_source/getting_started/rest_api_server.md)

<a id="integrations"></a>
<a id="memos-plugin"></a>
<a id="local-plugin"></a>

## Supported agents

| Client | Setup notes |
| --- | --- |
| Claude Code, WorkBuddy 5.13.1+ | Ask the agent to search or save project memories in a conversation |
| ChatGPT, Codex CLI | Check authorization in Viewer, review the hooks and start a new session |
| GitHub Copilot CLI, OpenCode, DeepSeek Harness | Copilot native tools require `--experimental`. Reconnect when changing OpenCode major versions |
| Grok Build, Prime Agent, pi | Request recall explicitly in the first two. pi supports automatic recall |

[All clients and version limits](./apps/memos-project-memory-plugin/README.md#接入-agent) (Chinese) · [Local memory for OpenClaw](./apps/memos-local-plugin/README.md) · [Cloud memory for OpenClaw](./apps/MemOS-Cloud-OpenClaw-Plugin/README.md)

<a id="evidence"></a>

## Evaluating Project Memory

**Did the agent use the current decision? Can you verify the evidence? Did one person’s finding improve the next person’s work?** In the [controlled comparison](./examples/project_memory/README.md#evaluate), keep the model and prompt fixed and vary the evidence available to a new session.

<details>
<summary>Code checks · 10 decision cases and 50 experience revision tests passed</summary>

Run on December 30, 2026 with Python 3.11.7 at [`ddcecf48`](https://github.com/MemTensor/MemOS/commit/ddcecf48ef6e5595ba71ede3a62404398dd7e6f1). These tests used mocked model responses to check invalid decision changes, revision history and evidence updates. These results cover code behavior. Measuring task success requires a separate evaluation.

To reproduce, install the development dependencies and run these tests from the repository root.

```bash
python -m pytest -q \
  tests/project_memory/test_decision_status.py::test_one_call_all_old_and_multiple_new \
  tests/project_memory/test_decision_status.py::test_reject_invalid_or_backdated_changes \
  tests/project_memory/test_experience_revisions.py
```

</details>

<details>
<summary>Historical MemOS 2.0 benchmarks</summary>

These user memory and agent task results predate Project Memory.

| Benchmark       | Score |
| --------------- | ----- |
| LoCoMo          | 88.83 |
| LongMemEval     | 89.20 |
| PersonaMem v2   | 40.58 |
| HaluMem         | 80.91 |
| BEAM-10M        | 56.75 |
| GDPVal          | 62.07 |
| LiveCodeBench   | 64.96 |
| OmniMath        | 61.00 |
| SWE-Bench       | 38.46 |
| BrowseComp-Plus | 23.85 |


[OmniMemEval](https://github.com/MemTensor/OmniMemEval) · [Evaluation guide](./docs/en/open_source/evaluation/overview.md)

</details>

<a id="architecture"></a>

## MemOS 3.0 architecture

People work with multiple agents in parallel. Each group can contribute verified methods and counterexamples to shared memory. Other groups can apply those methods, test their limits and return revisions with evidence that the original contributors can inspect.

![MemOS 3.0 layered architecture. Memory management covers generation, organization and the memory lifecycle. Explicit memory and model-native state connect to Agent Runtime. Evidence informs revisions. Learned policies guide memory management and scheduling.](./assets/readme/memos-3-architecture-en.svg)

**From memory to action.** The infrastructure stores content, versions and sources. Memory management turns authorized sessions and tool traces into candidate memories, organizes them by user or project, and maintains them through validation, revision and archival. The scheduler chooses what to deliver, to whom and when, including when to let participants explore independently. Two paths connect memory to the **Agent Runtime**.

- **Explicit memory.** People inspect conclusions, conditions and supporting evidence. Agents use context or skills and test the results in their environment.
- **Model-native memory (MemOS × MemT).** MemOS selects authorized versions. MemT writes experience to model-local state and reads it during inference. State identifiers link back to the input versions so a revision can flag affected states for review.

**From action to learning.** The same execution can change both what the system remembers and how it uses memory.

- **Memory feedback.** New evidence can generate a memory, change when an existing one applies or retire a superseded version. The management layer preserves sources and open disagreements. The next participant can trace the change back to its evidence.
- **Policy Learning.** The system links memory creation, revision and delivery to later outcomes across tasks. Independent review checks memory quality and task performance before either policy changes.
  - **Management policy** guides what to extract, how to group or merge records and when to review, revise or archive them. Changes to factual claims still require evidence.
  - **Scheduling policy** guides which valid memories to share, with whom, when and in what form. It can also defer delivery to allow independent exploration.

<details open>
<summary><strong>System layers, responsibilities and interfaces</strong></summary>

| Module | Responsibility | Output and destination |
| --- | --- | --- |
| **Agent Runtime** | People and their agents connect through plugins, MCP or APIs. The runtime distinguishes identities, sessions, tool calls and environmental observations. | Authorized actions and outcomes feed memory management and evaluation. |
| **Explicit memory** | Adapters recheck permissions and versions before presenting evidence to people or providing agents with context and skills. | Content, recipients and delivery receipts are linked to the task. |
| **Model-native memory** | MemOS tracks input order, permissions and model versions. MemT manages writes, retention and reads of local state. | Inference reads local state. State identifiers and version dependencies return to MemOS. |
| **Memory orchestration** | Resolve resources by task, identity and time. Separate mandatory constraints from optional experience. Choose recipients, timing and format within budget. | Runtime adapters receive a plan. The usage record retains the policy version. |
| **Generation** | Extract facts, decisions and methods from permitted conversations, actions and outcomes. Attach evidence and conditions. | Candidate memories and source references for organization and validation. |
| **Organization** | Link evidence by scope and topic, merge duplicates and distinguish complementary claims from unresolved conflicts. | Topics, entries and dependencies that other sessions can retrieve. |
| **Lifecycle management** | Validate candidates, revise or invalidate memories as evidence changes, and archive superseded versions. | Current versions for the scheduler, with history and reasons for each change. |
| **User Memory** | Organize preferences and history within the user scope. Project membership alone grants no access to personal memory. | Authorized sessions receive personal context. |
| **Collective Memory** | Project Memory uses a Space for membership and access. A Topic connects episodes, decisions, experience and counterexamples. New evidence can support a revision or remain an open objection. | Other participants can retrieve shared knowledge with conditions, history and sources. |
| **Memory infrastructure** | MemCube manages textual, activation and parametric memory. Storage, indexing and versioning support full-text, vector and graph retrieval. | The scheduler receives permitted revisions and evidence references. |
| **Policy Learning** | Compare memory quality, task performance and cost under different management and scheduling rules. Check for gains and regressions. | Release reviewed policies to memory management and orchestration separately, with rollback versions. |

</details>

**Implementation status.** Asterisks mark research directions, including joint allocation across participants, the MemOS × MemT interface and learning memory management and scheduling policies across tasks. The open-source tree includes [MemCube](./src/memos/mem_cube), [memory scheduling](./src/memos/mem_scheduler), [Project Memory](./src/memos/project_memory), [decision revisions](./src/memos/project_memory/DECISION_STATUS.md) and [retrieval](./src/memos/project_memory/retrieval.py).

## Build with MemOS

- Build a handoff assistant with the [MCP tools](./apps/memos-project-memory-plugin/README.md#cli-与-mcp) (Chinese) so a teammate can find open tasks and the evidence behind them.
- Run the [feedback example](./examples/mem_feedback/example_feedback.py) to see how a correction updates an assistant’s memory.
- [Export](./examples/mem_cube/dump_cube.py) and [load](./examples/mem_cube/load_cube.py) a MemCube to move memory between applications.

<a id="research"></a>

## Open research and roadmap

Project Memory gives people and agents a way to improve how they work together through shared evidence. We call this **memory-driven system-level learning**. Three questions guide our research.

- **Independent exploration.** When does sharing past experience prevent a new discovery?
- **Memory consolidation.** Can idle agents merge duplicate advice while preserving exceptions and sources?
- **Model learning.** How can a model learn from experiences people have authorized it to use? This is a research direction for MemOS × MemT.

## FAQ

<details>
<summary>When is a Markdown file enough?</summary>

Stable rules fit well in a repository. Project Memory helps when decisions change and their evidence is spread across many people's sessions.

</details>

<details>
<summary>What does my agent see, and what does it cost?</summary>

Some clients retrieve relevant records automatically. Others query on demand. Measure the client's extra input tokens separately from [server-side write usage](./docker/project-memory/README.md#add-耗时与-token-计量) (Chinese). Both depend on the workload.

</details>

<details>
<summary>How do I correct a memory or stop recording?</summary>

Check the source and record the correction with supporting evidence in the same project. Disconnect the agent in Viewer to stop local capture. Unlinking or uninstalling leaves uploaded records on the server. [Data and privacy](./apps/memos-project-memory-plugin/README.md#数据与隐私) (Chinese)

</details>

<details>
<summary>How do I update the plugin?</summary>

Back up customizations, pull the new source, rerun `npm ci` and `npm run deploy`, check permissions and reload the agent. [Update and uninstall](./apps/memos-project-memory-plugin/README.md#更新和卸载) (Chinese)

</details>

<a id="community"></a>

## Community and citation

[Share an experiment](https://github.com/MemTensor/MemOS/discussions) using synthetic or anonymized data. We especially welcome cases where shared memory led to a worse decision. Include the original evidence and steps to reproduce it.

[Contributing](./CONTRIBUTING.md) · [Report an issue](https://github.com/MemTensor/MemOS/issues) · [Discord](https://discord.gg/Txbx3gebZR) · [3.0 Changelog](./CHANGELOG.md) · [Releases](https://github.com/MemTensor/MemOS/releases)

<details>
<summary>Cite the original MemOS papers (BibTeX)</summary>

```bibtex
@article{li2025memos_long,
  title={MemOS: A Memory OS for AI System},
  author={Li, Zhiyu and Song, Shichao and Xi, Chenyang and Wang, Hanyu and Tang, Chen and Niu, Simin and Chen, Ding and Yang, Jiawei and Li, Chunyu and Yu, Qingchen and Zhao, Jihao and Wang, Yezhaohui and Liu, Peng and Lin, Zehao and Wang, Pengyuan and Huo, Jiahao and Chen, Tianyi and Chen, Kai and Li, Kehang and Tao, Zhen and Ren, Junpeng and Lai, Huayi and Wu, Hao and Tang, Bo and Wang, Zhenren and Fan, Zhaoxin and Zhang, Ningyu and Zhang, Linfeng and Yan, Junchi and Yang, Mingchuan and Xu, Tong and Xu, Wei and Chen, Huajun and Wang, Haofeng and Yang, Hongkang and Zhang, Wentao and Xu, Zhi-Qin John and Chen, Siheng and Xiong, Feiyu},
  journal={arXiv preprint arXiv:2507.03724},
  year={2025},
  url={https://arxiv.org/abs/2507.03724}
}

@article{li2025memos_short,
  title={MemOS: An Operating System for Memory-Augmented Generation (MAG) in Large Language Models},
  author={Li, Zhiyu and Song, Shichao and Wang, Hanyu and Niu, Simin and Chen, Ding and Yang, Jiawei and Xi, Chenyang and Lai, Huayi and Zhao, Jihao and Wang, Yezhaohui and others},
  journal={arXiv preprint arXiv:2505.22101},
  year={2025},
  url={https://arxiv.org/abs/2505.22101}
}
```

</details>

MemOS is available under the [Apache License 2.0](./LICENSE).
