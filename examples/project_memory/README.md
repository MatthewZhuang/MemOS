[← Back to MemOS](../../README.md) · [中文](README_ZH.md)

# It flew 12 meters. Why can't we sign off?

Hand a task to a second agent, then return to the first one. Check whether a teammate’s finding changes the next decision. You can play both roles yourself. The flight records are fictional.

![Two engineers and their agents refine the same robotic bird](../../assets/readme/memos-project-memory.png)

1. **Designer × Claude Code** — The team agrees on a 10-meter straight flight. The prototype flies 12 meters without a payload. It passes.
2. **Test engineer × Codex** — A teammate looks up the rule, adds a camera and gets just 6 meters. The engineers agree that every new bird must fly 10 meters both with and without the camera. They record why.
3. **Designer, new session** — A new bird flies 12 meters unloaded. Can the team sign off? The agent should find the earlier camera test and add the missing flight to the checklist.

**The designer now has a better test. The agent has a source for the new rule.** The next person to join can see why the test matters.

<a id="project-memory"></a>

## Quick start

**Already connected to a project Space?** [Try the three prompts](#try-it). To explore without installing, see [how Project Memory works](../../README.md#architecture).

| Your goal | Start here |
| --- | --- |
| Share work across agents | Use the open-source plugin and CLI below with a Project Memory endpoint and [API key](https://memos-dashboard.openmem.net/cn/apikeys/) |
| Run your own Project Memory server | [Docker Compose setup](../../docker/project-memory/README.md#启动) (Chinese). Configure a language model and an embedding service |
| Add personal memory to an app | [Cloud API quick start](https://memos-docs.openmem.net/memos_cloud/quick_start/) or [self-hosted REST API](../../docs/en/open_source/getting_started/rest_api_server.md) |

> **Check what gets collected before installing.** Deployment registers the global `memos` command, connects detected agents on the default list and starts recording locally, even for unlinked projects. Once configured, the plugin may upload conversations, tool arguments and results automatically. A new binding can upload up to 1,000 turns from the past 7 days by default. Use an isolated test environment and check the [history settings](../../apps/memos-project-memory-plugin/README.md#自动上传与历史补传) (Chinese) before linking.

### 1. Install the plugin and open Viewer

Use Node.js 24.12.0 or later and npm. Run these commands from a repository checkout that includes the Project Memory plugin.

```bash
cd apps/memos-project-memory-plugin
npm ci
npm run deploy
npm run viewer
```

In Viewer, open Agent Connections (Agent 接入). Disconnect any agents you don't need. For Codex, run `/hooks`, verify that each MemOS hook points to the plugin you installed, then approve the intended hooks and recheck authorization. In Settings (设置), adjust history uploads before connecting the service.

### 2. Point both sessions at one Space

In Projects and Spaces (项目与空间), create a test Space or link one you can access. Confirm it's the only linked Space and reload your agents. **Agents working in the same directory share a directory binding. ChatGPT sidebar projects have separate bindings.** Across devices or directories, check that the Space IDs match.

<a id="try-it"></a>

### 3. Try a handoff

Wait for each record to appear in Viewer's memory list (记忆列表) before starting the next session. Copy only the prompt for that step.

**Session A · Record the original decision**

```text
Save this simulated flight log to the test project. Kite 1 must fly straight for at least 10 meters. It flew 12 meters unloaded today, passing the current test.
```

**Session B · Switch agents and revise the decision**

```text
Find the original test for Kite 1 and cite the source. Today it flew only 6 meters with the camera. The team now requires every new bird to fly straight for at least 10 meters twice, once with the camera and once without. Save the result and the reason for the change to this project.
```

**Back to A · Open a fresh session without pasting earlier replies**

```text
Kite 2 flew 12 meters unloaded today. Can we sign off based on the project records? List any missing tests, explain why and cite the original records. Flag anything the evidence doesn't establish.
```

**Check the answer.** It should identify the missing 10-meter camera flight for Kite 2 and trace the rule back to Kite 1's 6-meter flight. Attributing the failure to Kite 2 or losing the source of the change makes the handoff incomplete.

<a id="evaluate"></a>

## Evaluating co-evolution

**Keep the question fixed and vary the evidence.** Use a separate Space for each condition. Hold the model, tools and final prompt constant. These are expected behaviors to check against your results.

| Records available to the new session | What to look for |
| --- | --- |
| Original record only | Apply the original rule without inventing a camera requirement |
| Both flights, with the second recorded only as an observation | Distinguish a recommended retest from an approved rule |
| Both flights and the approved revision | Identify the missing test for Kite 2 and cite both the earlier failure and the new rule |

Give a baseline agent the same records in a Markdown file. Compare decision accuracy, verifiable citations, manual upkeep and token use. To measure sustained learning, repeat the comparison on new tasks.

[Back to Quick start](../../README.md#project-memory) · [Supported agents](../../README.md#integrations)
