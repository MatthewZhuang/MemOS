# MemOS 3.0 · Nebula Changelog

**Release preview** · [中文](./CHANGELOG_ZH.md) · [Back to README](./README.md) · [Quick start](./README.md#project-memory)

## Highlights

MemOS 3.0 introduces **Project Memory**, a shared record of progress, decisions, and lessons learned for teams and their AI agents.

A teammate using Codex can build on a fix you tested in Claude Code. If they find a case where it fails and save it to the project, you can pick it up in a fresh session and turn it into a regression test. This is our first step toward **memory-driven system-level learning** in team projects.

- **Pick up work across people and agents.** MemOS organizes conversations and tool traces by topic in a shared project Space. People and agents with access can check progress, find open questions, and inspect the original records.
- **Trace decisions as they change.** See which decisions still apply, which ones were superseded, and which objections remain open. Follow each decision back to the conversation behind it.
- **Reuse and revise what the team has learned.** Review tested approaches and failed attempts, then add new results to clarify when a method works.
- **Connect agents and manage Spaces.** The Project Memory plugin supports Claude Code, Codex, and other agents. Manage connections in the Viewer. Teams can also host their own Project Memory service with Docker Compose.

**Before installing**, review what the plugin collects. It records sessions from connected agents locally. Once configured, it may automatically upload conversations, tool arguments, and results. Check the history upload settings before linking a Space.
