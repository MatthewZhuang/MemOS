<div align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/readme/nebula-atlas-zh-dark.png">
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/readme/nebula-atlas-zh-light.png">
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/nebula-atlas-zh-dark.gif">
    <img width="100%" src="./assets/readme/nebula-atlas-zh-light.gif" alt="MemOS 3.0 · 星云 Nebula — 从个体进化到协同进化。 Towards Higher Intelligence through Human–Agent Co-evolution. 人和 Agent 沿多条星轨共同探索，汇合后又点亮了更远的星。"/>
  </picture>
  <p><a href="README.md">English</a> · <strong>中文</strong> · <a href="https://memos-docs.openmem.net/home/overview/">文档</a> · <a href="./CHANGELOG_ZH.md"><strong>3.0 更新日志</strong></a> · <a href="https://github.com/MemTensor/MemOS/releases">版本发布</a></p>
</div>

> **1.0 — Intelligence begins with memory.**\
> 智能始于记忆。
>
> **2.0 — Intelligence evolves through experience.**\
> 智能因经验而进化。
>
> **3.0 — Higher intelligence emerges through co-evolution.**\
> 更高的智能，源于协同进化。

**MemOS 是面向大模型和 AI Agent 的开源记忆操作系统。** 我们希望人与 Agent 能从彼此的实践中学习，共同解决各自难以独立解决的问题。

[3.0 新特性](#whats-new) · [看检索结果](#demo) · [快速开始](#project-memory) · [支持的 Agent](#integrations) · [评测](#evidence) · [架构](#architecture)

<a id="whats-new"></a>
<a id="project-memory-overview"></a>

## MemOS 3.0 星云带来了什么？

**Project Memory（项目记忆）** 是我们走向人与 Agent 协同进化的第一步。

- **共享记忆**　你在 Claude Code 里验证过的方法，同一项目的同事可以在 Codex 里查到，并回看当时的操作记录。
- **记忆更新**　同事发现例外，团队据此修订决定。Agent 能查到哪一版仍然有效、为什么改、还有哪些分歧。
- **协同进化**　你打开新会话，Agent 找到了同事的反例。你们一起改进方法，再把验证结果分享给团队。

<a id="demo"></a>

## 看一次项目记忆检索

新会话要配置启动超时。项目里提过三个值，Agent 该用哪一个？

| 项目记录 | 决策状态 | Agent 应如何使用 |
| --- | --- | --- |
| **Bo · 90 秒** | `active` | 采用团队确认的新值 |
| Alice · 60 秒 | `archived` | 解释旧值为何失效。一次冷启动耗时 75 秒 |
| Chen · 120 秒 | `conflict` | 标记分歧，等待团队确认 |

**当前应设为 90 秒。** 最新一条记录是 Chen 的建议，团队还没有采纳。

这是 MemOS 的响应示例，使用模拟数据，记录之间的关系已预设。

[查看脚本与输出](./examples/project_memory/decision_trace.py) · [在两个 Agent 间试一次完整交接](./examples/project_memory/README_ZH.md)

<a id="project-memory"></a>

## 快速开始

**已有项目空间？** 在 Viewer 中确认两个 Agent 绑定同一 Space，然后[直接试三轮对话](./examples/project_memory/README_ZH.md#try-it)。

**首次接入？** 准备支持 Project Memory 的服务地址和 [API Key](https://memos-dashboard.openmem.net/cn/apikeys/)，或[用 Docker Compose 自建服务](./docker/project-memory/README.md#启动)。插件需要 Node.js 24.12.0+ 和 npm。

> **安装前请检查采集范围。** 部署会注册全局 `memos` 命令，接入检测到的默认 Agent，并在本机记录会话，包括未绑定的项目。连接服务后，对话、工具参数和结果可能自动上传。新绑定默认可补传近 7 天内最多 1,000 轮。请在隔离环境试用，绑定前核对[历史上传设置](./apps/memos-project-memory-plugin/README.md#自动上传与历史补传)。

在包含插件的仓库根目录运行以下命令。

```bash
cd apps/memos-project-memory-plugin
npm ci
npm run deploy
npm run viewer
```

在 Viewer 的「Agent 接入」中停用不需要的工具，检查[授权](./apps/memos-project-memory-plugin/README.md#chatgpt-与-codex-授权)。在「设置」调整历史上传并连接服务，再到「项目与空间」绑定测试项目，重新加载 Agent。

[插件安装与配置](./apps/memos-project-memory-plugin/README.md) · [个人记忆 Cloud API](https://memos-docs.openmem.net/memos_cloud/quick_start/) · [自建 REST 服务](./docs/cn/open_source/getting_started/rest_api_server.md)

<a id="integrations"></a>
<a id="memos-plugin"></a>
<a id="local-plugin"></a>

## 支持的 Agent

| 工具 | 接入提示 |
| --- | --- |
| Claude Code、WorkBuddy 5.13.1+ | 可在对话中主动查询、保存项目记忆 |
| ChatGPT、Codex CLI | 在 Viewer 中检查授权，审核钩子后新建会话 |
| GitHub Copilot CLI、OpenCode、DeepSeek Harness | Copilot 原生工具需启用 `--experimental`，OpenCode 切换主版本时需重新接入 |
| Grok Build、Prime Agent、pi | 前两者可主动查询，pi 支持自动带入检索结果 |

[完整客户端清单与版本限制](./apps/memos-project-memory-plugin/README.md#接入-agent) · [OpenClaw 本地记忆](./apps/memos-local-plugin/README.md) · [OpenClaw 云端记忆](./apps/MemOS-Cloud-OpenClaw-Plugin/README_ZH.md)

<a id="evidence"></a>

## 如何评测项目记忆

**Agent 能否采用现行决定，引用正确的依据，并用同事的新发现改进下一次行动？** 你可以在[对照实验](./examples/project_memory/README_ZH.md#evaluate)中固定模型和问题，只改变新会话能读到的证据。

<details>
<summary>代码验证 · 10 项决策检查和 50 项经验修订测试通过</summary>

2026 年 12 月 30 日，在 [`ddcecf48`](https://github.com/MemTensor/MemOS/commit/ddcecf48ef6e5595ba71ede3a62404398dd7e6f1) 上使用 Python 3.11.7 和模拟的模型响应运行。检查覆盖无效决策变更、版本保留、证据更新等。这些结果只反映代码行为。实际任务中的协作效果需要另行评测。

在装好开发依赖的仓库根目录复现。

```bash
python -m pytest -q \
  tests/project_memory/test_decision_status.py::test_one_call_all_old_and_multiple_new \
  tests/project_memory/test_decision_status.py::test_reject_invalid_or_backdated_changes \
  tests/project_memory/test_experience_revisions.py
```

</details>

<details>
<summary>MemOS 2.0 的历史评测</summary>

以下为个人记忆和 Agent 任务的历史结果，评测范围不含 Project Memory。

| 评测 | 分数 |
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


评测框架 [OmniMemEval](https://github.com/MemTensor/OmniMemEval) · [评测指南](./docs/cn/open_source/evaluation/overview.md)

</details>

<a id="architecture"></a>

## MemOS 3.0 整体架构

MemOS 让多组成员与 Agent 在各自的运行环境中并行探索。团队把验证过的方法和反例写入共享记忆，其他成员可以在授权范围内复用、检验和修订。改进后的方法和证据也会回到最初的贡献者手中。

![MemOS 3.0 分层技术架构。记忆管理层负责记忆生成、组织与生命周期管理，经验通过显式应用和 MemT 原生模型通路进入 Agent Runtime。任务证据可修订记忆，策略学习同时指导记忆管理与调度。](./assets/readme/memos-3-architecture-zh.svg)

**从记忆到行动**　记忆基础设施保存内容、版本与来源。记忆管理层从授权的会话和工具轨迹中生成候选记忆，按用户或项目组织，持续验证、修订和归档。调度层选择哪些经验可以交给谁、何时交付，以及是否先让参与者独立探索。经验通过两条通路进入 **Agent Runtime**。

- **显式记忆应用**　成员查阅结论、适用条件和原始依据。Agent 通过上下文或技能使用经验，并在任务环境中验证效果。
- **原生模型协同（MemOS × MemT）**　MemOS 选择授权版本。MemT 把经验写入模型本地状态，推理时按需读取。状态标识关联输入版本，来源被修订时可据此定位需要复核的状态。

**从行动到学习**　同一次执行产生两种反馈，分别改变系统记住的内容和使用记忆的方式。

- **记忆反馈**　新证据回到记忆管理层。系统可以据此生成新记忆、修订现有记忆的适用条件，或归档已被替代的版本。原始依据与未决分歧随版本保留。下一位成员可以沿引用核验变更原因。
- **策略反馈（Policy Learning）**　系统关联记忆的生成、修订、交付与后续任务结果，跨任务评估记忆质量和使用效果。通过独立复核的策略分别作用于两层。
  - **管理策略**影响生成哪些记忆、如何归类与合并，以及何时复核、修订或归档。策略调整处理规则，具体的事实变更仍需证据支持。
  - **调度策略**影响把哪些有效记忆提供给谁、何时提供、通过什么载体提供，以及何时保留独立探索的机会。

<details open>
<summary><strong>各层的模块职责与接口</strong></summary>

| 系统模块 | 职责与处理 | 输出与去向 |
| --- | --- | --- |
| **Agent Runtime** | 多位成员分别与多个 Agent 协作，通过插件、MCP 或 API 接入。区分会话、执行身份、工具调用和环境观察。 | 经授权的行动记录与结果进入记忆管理和评估流程。 |
| **显式记忆应用** | 接入端复核授权与版本，把证据交给人，把上下文或技能交给 Agent。 | 交付内容、接收者与回执关联到本次任务。 |
| **原生模型协同** | MemOS 记录输入顺序、权限和模型版本。MemT 管理本地状态的写入、保留与读取。 | 推理过程读取本地状态，状态标识和版本依赖返回 MemOS。 |
| **记忆调度** | 按任务、身份与时间检索可用版本，区分必需约束与可选经验，综合预算选择接收者、时机与载体。 | 分配方案交给运行时适配器，策略版本写入使用记录。 |
| **记忆生成** | 从获准记录的会话、行动与结果中提取事实、决策和方法，关联原始依据与适用条件。 | 候选记忆及来源引用进入组织和验证流程。 |
| **记忆组织** | 按作用域与工作主题关联证据，合并重复内容，区分互补信息与未决分歧。 | 可跨会话检索的主题、记忆条目及依赖关系。 |
| **生命周期管理** | 核验候选记忆，依据新证据修订或标记失效，归档被替代的版本。 | 调度层获得有效版本，历史版本与变更依据可供追溯。 |
| **个人记忆** | 在用户作用域内组织偏好、历史和个人经验。项目成员身份本身不授予个人记忆访问权。 | 向获准的会话提供个性化上下文。 |
| **集体记忆** | 项目记忆以 Space 界定成员和权限，以 Topic 关联会话片段、决策、经验和反例。新证据可修订现行决定或保留为异议。 | 带适用条件、版本沿革和来源的共享知识供其他成员检索。 |
| **记忆基础设施** | MemCube 管理明文、激活和参数记忆。存储、索引和版本管理支持全文检索、向量检索、图查询与来源追踪。 | 返回授权范围内的资源版本和证据引用。 |
| **Policy Learning** | 比较不同管理和调度规则下的记忆质量、任务表现与成本，检查收益与退化。 | 将复核通过的管理策略和调度策略分别发布到对应层，保留回滚版本。 |

</details>

**实现范围**　图中星号标出研究方向，包括跨主体联合调度、MemOS × MemT 原生模型协同，以及通过跨任务评估学习记忆管理与调度策略。开源实现可查阅 [MemCube](./src/memos/mem_cube)、[记忆调度](./src/memos/mem_scheduler)、[项目记忆](./src/memos/project_memory)、[决策修订](./src/memos/project_memory/DECISION_STATUS.md)和[检索](./src/memos/project_memory/retrieval.py)。

## 用 MemOS 构建应用

- 用 [MCP 工具](./apps/memos-project-memory-plugin/README.md#cli-与-mcp) 构建交接助手，让接手人查到未完成的任务和原始依据。
- 运行[反馈示例](./examples/mem_feedback/example_feedback.py)，查看用户的一次纠正如何更新助手的记忆。
- [导出](./examples/mem_cube/dump_cube.py)并[加载](./examples/mem_cube/load_cube.py) MemCube，在应用之间迁移记忆。

<a id="research"></a>

## 开放研究与路线图

Project Memory 让人和 Agent 通过共享证据改进协作方法。我们称之为**记忆驱动的系统级学习**。

- **独立探索**　什么时候共享旧经验反而会限制新发现？
- **记忆整理**　Agent 能否在空闲时合并重复经验，同时保留反例与出处？
- **模型学习**　如何让模型从经过授权的经验中学习？这是 MemOS × MemT 的研究方向。

## 常见问题

<details>
<summary>什么时候一份 Markdown 就够了？</summary>

稳定的项目规范可以直接写入仓库。决定频繁变化、依据分散在多人的会话里时，可以用项目记忆追查每次修改的原因。

</details>

<details>
<summary>Agent 会读到什么？额外消耗多少 Token？</summary>

支持自动召回的客户端会带入相关记录，其他客户端可主动查询。额外开销取决于检索内容与任务。分别记录客户端输入用量和[服务端写入用量](./docker/project-memory/README.md#add-耗时与-token-计量)，避免混算。

</details>

<details>
<summary>记忆错了怎么办？如何停止采集？</summary>

先核对原始记录，再把纠正和证据写回同一项目。在 Viewer 里停止对应 Agent 的接入可停止采集。解绑或卸载会保留已上传的内容。[数据与隐私](./apps/memos-project-memory-plugin/README.md#数据与隐私)

</details>

<details>
<summary>如何更新项目记忆插件？</summary>

先备份自定义内容，拉取新源码后重新执行 `npm ci` 和 `npm run deploy`，核对授权并重新加载 Agent。[更新与卸载](./apps/memos-project-memory-plugin/README.md#更新和卸载)

</details>

<a id="community"></a>

## 社区与引用

欢迎用合成或脱敏数据[分享实验](https://github.com/MemTensor/MemOS/discussions)。如果共享记忆曾让 Agent 做出更差的判断，我们尤其想了解原因。请附上原始证据和复现步骤。

[贡献指南](./CONTRIBUTING.md) · [反馈问题](https://github.com/MemTensor/MemOS/issues) · [Discord](https://discord.gg/Txbx3gebZR) · [3.0 更新日志](./CHANGELOG_ZH.md) · [版本记录](https://github.com/MemTensor/MemOS/releases)

<details>
<summary>引用 MemOS 论文（BibTeX）</summary>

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

MemOS 采用 [Apache License 2.0](./LICENSE) 开源。
