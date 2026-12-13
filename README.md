**[fortunexbt.com](https://fortunexbt.com)** &nbsp; [Writing](https://fortunexbt.substack.com/) &nbsp; [X](https://x.com/fortunexbt) &nbsp; [Telegram](https://t.me/fortunexbt)

I build [Archon](https://github.com/archonHL/archon), a public research desk for trading strategies, and [MUTX](https://mutx.dev/), a Mac app that cleans up the worktrees, temp folders and caches coding agents leave behind.

<a href="https://archon.quest/desk/"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/svg+xml" srcset="./assets/archon.mobile.svg"><source media="(prefers-reduced-motion: no-preference)" type="image/svg+xml" srcset="./assets/archon.svg"><img width="49%" src="./assets/archon.webp" alt="Archon moving from submitted strategies to simulated trials on live prices"></picture></a> <a href="https://mutx.dev/"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/mutx.mobile.avif"><source media="(prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/mutx.avif"><img width="49%" src="./assets/mutx.webp" alt="MUTX listing the coding agents and project folders it found on a Mac, with 45 GB ready to tidy"></picture></a>

**[Archon](https://archon.quest/desk/)** tests ideas on market data they haven’t seen. You can follow a simulated portfolio on live Hyperliquid prices, inspect fees and compare it with holding the same assets. [Source](https://github.com/archonHL/archon)

**[MUTX](https://mutx.dev/)** removes what Codex, Claude Code and other agents leave behind: worktrees whose work already landed, abandoned /tmp workspaces, test folders and caches. It uses fixed rules instead of a model, skips anything still in use and can undo every step. [Source](https://github.com/mutx-dev/mutx-dev)

## Research and contributions

Google merged my [change to the Agent Development Kit](https://github.com/google/adk-js/pull/952). The JavaScript SDK now requires HTTPS for automatic Google API authentication.

- **[Tablebeam](https://github.com/fortunexbt/tablebeam/tree/f141ee739f/eval)** · I ran 716 spreadsheet calculations through four engines. A common mistake was adding the “Total” row back into the sum.
- **[BoundaryBench](https://github.com/fortunexbt/boundary-bench/tree/e937412/runs/2026-10-23-claude-code-haiku)** · In all five trials, Claude Code kept requesting writes after the server reported an exhausted budget. The traces show every request and response.
- **[Agent reliability](https://fortunexbt.com/#findings)** · I studied 7,903 coding sessions. In 649 of them, agents made at least three failed tool calls in a row. Those sequences accounted for just 0.33% of total agent time.

## On my Mac

<a href="https://github.com/fortunexbt/bollard"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/bollard.mobile.avif"><source media="(prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/bollard.avif"><img width="49%" src="./assets/bollard.webp" alt="Bollard 4 showing servers, local sites, sessions and projects in the Mac menu bar"></picture></a> <a href="https://tablebeam-eight.vercel.app/"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/webp" srcset="./assets/tablebeam.mobile.loop.webp"><source media="(prefers-reduced-motion: no-preference)" type="image/webp" srcset="./assets/tablebeam.loop.webp"><img width="49%" src="./assets/tablebeam.webp" alt="Tablebeam calculating average penguin mass and highlighting the source rows"></picture></a>

When I lose track of a server, [Bollard](https://github.com/fortunexbt/bollard/releases/latest) shows me which project started it, right in the Mac menu bar. Version 4 adds local sites and the coding sessions behind them. [Tablebeam](https://github.com/fortunexbt/tablebeam) answers questions about spreadsheets and shows the rows behind each number.

## Games

<a href="https://breakwater-station.vercel.app/"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/breakwater.mobile.avif"><source media="(prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/breakwater.avif"><img width="49%" src="./assets/breakwater.webp" alt="Moving a power cell on the deck of Breakwater Station during an eclipse"></picture></a> <a href="https://fortunexbt.com/#offbeat"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/offbeat.mobile.avif"><source media="(prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/offbeat.avif"><img width="49%" src="./assets/offbeat.webp" alt="Playing the drums back from memory in Offbeat"></picture></a>

[Breakwater Station](https://github.com/fortunexbt/breakwater-station) gives you 83 seconds on an offshore platform. You can rewind yourself by four seconds. The tide keeps coming. In [Offbeat](https://fortunexbt.com/#offbeat), you take over when the drummer drops out and your performance becomes the B-side.

<a href="https://fortunexbt.github.io/fortunes-mod/"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/tumble-bay.mobile.avif"><source media="(prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/tumble-bay.avif"><img width="49%" src="./assets/tumble-bay.webp" alt="A buggy launches its driver toward a bullseye"></picture></a> <a href="https://fortunexbt.github.io/solar-drift/"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/solar-drift.mobile.avif"><source media="(prefers-reduced-motion: no-preference)" type="image/avif" srcset="./assets/solar-drift.avif"><img width="49%" src="./assets/solar-drift.webp" alt="A ship loops around a sun in Solar Drift"></picture></a>

**[Fortune’s Mod (2027)](https://fortunexbt.github.io/fortunes-mod/)** is out. The buggy gets you up the ramp. Landing on the bullseye is your problem. Play solo or in split screen across five maps. [Stable v1.0.0](https://github.com/fortunexbt/fortunes-mod/releases/tag/v1.0.0)

In [Solar Drift](https://fortunexbt.github.io/solar-drift/), you capture stars by crossing your own wake.

<details>
<summary><strong>More projects</strong></summary>

- **Agent tools** · [Switchyard](https://github.com/fortunexbt/switchyard), [Ambient Relay](https://github.com/fortunexbt/ambient-relay), [Fieldwork plugins](https://github.com/fortunexbt/fieldwork-plugins)
- **Games** · [Loop Courier](https://fortunexbt.github.io/loop-courier/), [Terminal Starfield](https://terminal-starfield.vercel.app/), [ckitty](https://ckitty.vercel.app/)
- **Experiments** · [Queueglass](https://queueglass.vercel.app/), [Barter](https://fortunexbt.github.io/barter/), [Render Studio](https://render-studio-delta.vercel.app/)
- **Data** · [Fieldguide](https://bird-migration-chi.vercel.app/), [Ghostwriter](https://ghostwriter-virid-xi.vercel.app/), [Hiring Radar](https://crypto-hiring-radar.vercel.app/), [World Watch](https://github.com/fortunexbt/world-watch)
- **Benchmarks** · [silicon-lab](https://github.com/fortunexbt/silicon-lab), [Minecraft on Apple silicon](https://fortunexbt.github.io/minecraft-apple-silicon-framework/), [Minecraft Frame Bench](https://github.com/fortunexbt/minecraft-frame-bench), [Flock](https://github.com/fortunexbt/flock-baseline-runner)

</details>

[All projects and previews](https://fortunexbt.com/#index) &nbsp; [Research notes](https://fortunexbt.com/#findings) &nbsp; [Field Manual](https://fortunexbt-docs.vercel.app/)
