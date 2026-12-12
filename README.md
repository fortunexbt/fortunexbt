**[fortunexbt.com](https://fortunexbt.com)** &nbsp; [Writing](https://fortunexbt.substack.com/) &nbsp; [X](https://x.com/fortunexbt) &nbsp; [Telegram](https://t.me/fortunexbt)

I build [Archon](https://github.com/archonHL/archon), a public research desk for trading strategies, and [MUTX](https://github.com/mutx-dev/mutx-dev), the infrastructure I use to run and supervise agents.

<a href="https://archon.quest/desk/"><img width="49%" src="./assets/archon-desk.gif" alt="Archon moving from submitted strategies to simulated trials on live prices"></a> <a href="https://github.com/mutx-dev/mutx-dev"><img width="49%" src="./assets/mutx.gif" alt="Inspecting the budget and stopping a run in MUTX"></a>

**[Archon](https://archon.quest/desk/)** tests ideas on market data they haven’t seen. You can follow a simulated portfolio on live Hyperliquid prices, inspect fees and compare it with holding the same assets. [Source](https://github.com/archonHL/archon)

**[MUTX](https://github.com/mutx-dev/mutx-dev)** gives each agent a budget and a set of permissions. Review approvals, follow a run or stop it from the dashboard, CLI or Python SDK. [Documentation](https://docs.mutx.dev/)

## Research and contributions

Google merged my [change to the Agent Development Kit](https://github.com/google/adk-js/pull/952). The JavaScript SDK now requires HTTPS for automatic Google API authentication.

- **[Tablebeam](https://github.com/fortunexbt/tablebeam/tree/f141ee739f/eval)** · I ran 716 spreadsheet calculations through four engines. A common mistake was adding the “Total” row back into the sum.
- **[BoundaryBench](https://github.com/fortunexbt/boundary-bench/tree/e937412/runs/2026-10-23-claude-code-haiku)** · In all five trials, Claude Code kept requesting writes after the server reported an exhausted budget. The traces show every request and response.
- **[Agent reliability](https://fortunexbt.com/#findings)** · I studied 7,903 coding sessions. In 649 of them, agents made at least three failed tool calls in a row. Those sequences accounted for just 0.33% of total agent time.

## On my Mac

<a href="https://github.com/fortunexbt/bollard"><img width="49%" src="./assets/bollard.gif" alt="Bollard 3.2 showing a sample set of projects in the Mac menu bar"></a> <a href="https://tablebeam-eight.vercel.app/"><img width="49%" src="./assets/tablebeam.gif" alt="Tablebeam calculating average penguin mass and highlighting the source rows"></a>

I kept losing track of which project had started which server. [Bollard](https://github.com/fortunexbt/bollard/releases) puts the answer in the menu bar, along with CPU, memory and network activity. [Tablebeam](https://github.com/fortunexbt/tablebeam) answers questions about spreadsheets and shows the rows behind each number.

## Games

<a href="https://breakwater-station.vercel.app/"><img width="49%" src="./assets/breakwater.gif" alt="Moving a power cell on the deck of Breakwater Station during an eclipse"></a> <a href="https://fortunexbt.com/#offbeat"><img width="49%" src="./assets/offbeat.gif" alt="Playing the drums back from memory in Offbeat"></a>

[Breakwater Station](https://github.com/fortunexbt/breakwater-station) gives you 83 seconds on an offshore platform. You can rewind yourself by four seconds. The tide keeps coming. In [Offbeat](https://fortunexbt.com/#offbeat), you take over when the drummer drops out and your performance becomes the B-side.

<a href="https://github.com/fortunexbt/tumble-bay"><img width="49%" src="./assets/tumble-bay.gif" alt="An accountant takes an unscheduled flight across Tumble Bay"></a> <a href="https://fortunexbt.github.io/solar-drift/"><img width="49%" src="./assets/solar-drift.gif" alt="A ship loops around a sun in Solar Drift"></a>

[Tumble Bay](https://github.com/fortunexbt/tumble-bay) is my physics sandbox in a working port. The accountant is having a particularly bad day. In [Solar Drift](https://fortunexbt.github.io/solar-drift/), you capture stars by crossing your own wake.

<details>
<summary><strong>More projects</strong></summary>

- **Agent tools** · [Switchyard](https://github.com/fortunexbt/switchyard), [Ambient Relay](https://github.com/fortunexbt/ambient-relay), [Fieldwork plugins](https://github.com/fortunexbt/fieldwork-plugins)
- **Games** · [Loop Courier](https://fortunexbt.github.io/loop-courier/), [Terminal Starfield](https://terminal-starfield.vercel.app/), [ckitty](https://ckitty.vercel.app/)
- **Experiments** · [Queueglass](https://queueglass.vercel.app/), [Barter](https://fortunexbt.github.io/barter/), [Render Studio](https://render-studio-delta.vercel.app/)
- **Data** · [Fieldguide](https://bird-migration-chi.vercel.app/), [Ghostwriter](https://ghostwriter-virid-xi.vercel.app/), [Hiring Radar](https://crypto-hiring-radar.vercel.app/), [World Watch](https://github.com/fortunexbt/world-watch)
- **Benchmarks** · [silicon-lab](https://github.com/fortunexbt/silicon-lab), [Minecraft on Apple silicon](https://fortunexbt.github.io/minecraft-apple-silicon-framework/), [Minecraft Frame Bench](https://github.com/fortunexbt/minecraft-frame-bench), [Flock](https://github.com/fortunexbt/flock-baseline-runner)

</details>

[All projects and previews](https://fortunexbt.com/#index) &nbsp; [Research notes](https://fortunexbt.com/#findings) &nbsp; [Field Manual](https://fortunexbt-docs.vercel.app/)
