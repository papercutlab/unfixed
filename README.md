# Unfixed

**Explore GitHub's most-wanted fixes. Find your next contribution.**

Every star is a real open GitHub issue that at least 100 people reacted to. Bigger means more reactions, redder means a longer wait, green means it was finally fixed.

[![Unfixed: a galaxy of the most-wanted open GitHub issues](docs/hero.webp)](https://papercutlab.github.io/unfixed/)

**[Explore the galaxy](https://papercutlab.github.io/unfixed/)** · [Rising this week](https://papercutlab.github.io/unfixed/?sort=trend) · [Where can I help?](https://papercutlab.github.io/unfixed/?show=help) · [Fixed after years](https://papercutlab.github.io/unfixed/?show=solved&sort=long)

[![Daily update](https://github.com/papercutlab/unfixed/actions/workflows/daily.yml/badge.svg)](https://github.com/papercutlab/unfixed/actions/workflows/daily.yml) ![No dependencies](https://img.shields.io/badge/dependencies-none-5ff0b4) ![MIT](https://img.shields.io/badge/license-MIT-ff9a62)

## This week

<!-- week -->
_Updated 2026-12-21: 3,666 open issues with 100+ reactions in 1,177 projects, 214 solved in the last 90 days._

**Rising fastest** (new reactions in 7 days)

| | Issue | Project |
|--:|---|---|
| +216 | [[Safety] Please consider making Rattle private pending the implementat…](https://papercutlab.github.io/unfixed/#anthropics/rattle/1307) | anthropics/rattle |
| +155 | [December 2026 usage limits: preserve access to ChatGPT High and Codex/…](https://papercutlab.github.io/unfixed/#openai/codex/58530) | openai/codex |
| +147 | [Codex weekly usage after Chat/Work merge: 51% fewer tokens at 12% used…](https://papercutlab.github.io/unfixed/#openai/codex/68137) | openai/codex |
| +74 | [[FEATURE] Add the ability to manage multiple Claude accounts within th…](https://papercutlab.github.io/unfixed/#anthropics/claude-code/18435) | anthropics/claude-code |
| +42 | [[BUG] Claude in Chrome blocks all of amazon.com (Amazon Ads, KDP repor…](https://papercutlab.github.io/unfixed/#anthropics/claude-code/114233) | anthropics/claude-code |

**Finally fixed**

| Waited | Issue | Project | Fixed by |
|--:|---|---|---|
| 8.5 years | [Value Converters: Enable passing in some context](https://papercutlab.github.io/unfixed/#dotnet/efcore/12205) | dotnet/efcore | [@AndriySvyryd](https://github.com/AndriySvyryd) |
| 11.4 years | [Forms: add support for parsers and formatters](https://papercutlab.github.io/unfixed/#angular/angular/3009) | angular/angular |  |
| 10.5 years | [feat(forms) support creating arrays with the template-driven-forms app…](https://papercutlab.github.io/unfixed/#angular/angular/9615) | angular/angular |  |

**Help wanted, nobody assigned**

| Reactions | Issue | Project |
|--:|---|---|
| 846 | [Pressing `u` will undo all the stack.](https://papercutlab.github.io/unfixed/#VSCodeVim/Vim/2007) | VSCodeVim/Vim |
| 545 | [Allow controlling cache mounts storage location](https://papercutlab.github.io/unfixed/#moby/buildkit/1512) | moby/buildkit |
| 543 | [cmd/go: build: add -static flag](https://papercutlab.github.io/unfixed/#golang/go/26492) | golang/go |
<!-- /week -->

## The 15 most-wanted

[![The 15 most-wanted open GitHub issues and how long they have waited](docs/top15.webp)](https://papercutlab.github.io/unfixed/)

_Data from 2026-12-21. [Watch it with sound](docs/top15.mp4) (18 seconds, computer voice). The live numbers are on the [map](https://papercutlab.github.io/unfixed/)._

## What it is good for

- **See what your users want most.** Open any project, for example [microsoft/vscode](https://papercutlab.github.io/unfixed/#microsoft/vscode), and get its most-wanted issues, how long they have waited and what was fixed lately. The link is made for sharing.
- **Find work that matters.** [Help wanted](https://papercutlab.github.io/unfixed/?show=help) lists popular issues where the project itself asks for outside help and nobody is assigned yet. Filter by your language, for example [Rust](https://papercutlab.github.io/unfixed/?show=help&lang=Rust).
- **Spot what is heating up.** [Trending](https://papercutlab.github.io/unfixed/?sort=trend) ranks issues by new reactions in the last 7 days, which GitHub itself does not show.
- **Celebrate the fixes.** Green stars were closed as completed in the last 90 days. When GitHub records the merged pull request, the star carries the name of the person who fixed it.

Drag to turn, scroll to zoom, click a star. Every issue and project has its own address, so you can send someone a link to it.

## Light up a star

Pick a problem, fix it in its own project and get the change merged. If the merged pull request closes the issue on GitHub, the star turns green with your name at the next daily update. There is nothing to register here.

## How it works

- `collect.py` asks the official GitHub GraphQL API once a day for every open public issue with 100 or more reactions, and for those closed as completed in the last 90 days.
- Reaction counts are kept for 35 days in `hist.json`. Days that are not known yet are rebuilt from the times of the latest reactions, so trending works from the first day.
- `index.html` draws everything on a plain canvas. No framework, no build step, no tracking, no cookies.
- A GitHub Action runs it every night and publishes the page. This README's weekly section is written by `weekly.py`.

Run it yourself with the [GitHub CLI](https://cli.github.com) logged in:

```
python collect.py
python -m http.server
```

## Limits

- Only public issues on GitHub with 100 or more reactions of any kind are included.
- "Solved" means the project closed the issue as completed. Some of those were not really fixed, and many fixes are not linked to their issue, so no name is shown.
- Bugs and wishes are told apart by the project's own issue types and labels, and by the title if there are none. That is sometimes wrong.
- An old issue is not a sign of a badly run project. Popular projects simply collect more popular issues.
- Announcements and jokes are filtered out by a few rules and by `skip.txt`. Missed one, or want your project left out? [Open an issue](https://github.com/papercutlab/unfixed/issues).

Not affiliated with GitHub. MIT license.
