# SWE-agent: Turn LMs into SWE agents!

![SWE-agent banner](assets/readme_assets/swe-agent-banner.png)

SWE-agent turns LMs (e.g. GPT-4) into software engineering agents that can fix bugs and issues in real GitHub repositories.

## Project overview and progression

SWE-agent currently provides a full workflow around autonomous software engineering: a repository-aware core agent, a Docker-backed execution environment, CLI entry points, a web UI, configurable commands and demonstrations, and documentation for installation, usage, and development.

### Completed milestones

- Real-repository issue solving with the Agent-Computer Interface (ACI)
- CLI, web UI, and Codespaces-based entry points
- Local repository support and customizable environment setup
- Expanded documentation, configuration, and reference material
- Performance improvements such as cached environments and faster setup workflows

### Current improvement areas

- Better dependency and environment compatibility
- More observability for runs, failures, and trajectories
- Additional configuration presets and model/provider integrations
- More tutorials, troubleshooting guides, and benchmark examples

For release details, see the [changelog](installation/changelog.md). For active work and community discussion, visit [GitHub issues](https://github.com/princeton-nlp/SWE-agent/issues) and the [Discord server](https://discord.gg/AVEFbBn2rH).

<div class="grid cards" markdown>

-   :material-book:{ .lg .middle } __Background & goals__

    ---

    Learn more about the project goals and academic research.

    [:octicons-arrow-right-24: Learn more](background/index.md)

-   :material-download:{ .lg .middle } __Installation__

    ---

    We provide three different ways to get started, including running installation-free in your browser.

    [:octicons-arrow-right-24: Get started](installation/index.md)


-   :material-play:{ .lg .middle } __Usage__

    ---

    Learn how to make the most out of SWE-agent.

    [:octicons-arrow-right-24: Tutorials, tips and tricks](usage/index.md)

-   :material-newspaper:{ .lg .middle } __Changelog__

    ---

    See what's new in SWE-agent

    [:octicons-arrow-right-24: Read the changelog](installation/changelog.md)

-   :material-cog:{ .lg .middle } __Configuration__

    ---

    SWE-agent can be tweaked extensively without modifying the code.

    [:octicons-arrow-right-24: Modify SWE-agent behavior](usage/index.md)


-   :material-lightbulb:{ .lg .middle } __Development__

    ---

    Dig into SWE-agent's code and build your own agent!

    [:octicons-arrow-right-24: Development information](reference/index.md)
</div>
