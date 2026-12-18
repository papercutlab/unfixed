# Unfixed

**A galaxy of software problems still waiting for a fix.** Every star is a real open GitHub issue that at least 100 people reacted to.

[![Unfixed](docs/preview.png)](https://papercutlab.github.io/unfixed/)

**[Open the map](https://papercutlab.github.io/unfixed/)** · [Watch the 30-second video](docs/unfixed.mp4) (computer voice)

- **Size** is the number of 👍 votes.
- **Color** is the waiting time, from blue (new) to red (10 years and more).
- **Green** means solved in the last 90 days. If GitHub records who fixed it, the star carries that name.

Drag to turn, scroll to zoom, click a star to read it. The address changes with every star you open, so you can send someone a link to it.

## Light up a star

Pick a problem, fix it in its own project, and get the change merged. If the merged change closes the issue on GitHub, the star turns green with your name at the next daily update. There is nothing to register here.

## How it works

`collect.py` asks the official GitHub API once a day and writes `data.js`. `index.html` draws it, with no libraries and no tracking.

To run it yourself, install the [GitHub CLI](https://cli.github.com), log in, then:

```
python collect.py
python -m http.server
```

## Limits

- Only public issues on GitHub with 100 or more reactions are included.
- "Solved" means the project closed the issue as completed. Some of those were not really fixed.
- Many fixes are not linked to their issue, so their author is not shown.
- Bugs and wishes are told apart by the project's own labels, and by the title if there are none. That is sometimes wrong.
- Announcements and jokes are filtered out by a few rules and by `skip.txt`. Missed one? Open an issue.

Not affiliated with GitHub. MIT license.
