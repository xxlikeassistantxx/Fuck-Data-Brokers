# Fuck Data Brokers

Plans, a design sketch and small tools for getting people out of data brokers' files. It is a separate project, meant to help [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers), the free tool that already writes the letters.

**Status, December 24, 2026: ideas and a sketch. Nothing here sends anything yet.**

## The idea

One letter is easy to ignore. Thousands are not.

- The middle registered broker got **81** deletion requests in all of 2024. If 10,000 people wrote to it, that would be about 120 years of requests at that pace.
- **1 in 4** registered brokers got no request of any kind that year.
- Letters alone are not enough. Brokers can buy your data again, and in 31 states no broad law makes them delete it (29 from January 1). It takes letters, public proof of who ignores them, and laws that fine by the day.

These numbers are what brokers told California about themselves. They cover 2024, before the state's one-stop deletion tool started. Run `python tools/registry_stats.py` to check them.

## What is here

| File | What it is |
|---|---|
| [Legal ways to hurt data brokers](docs/1-legal-pressure.md) | Ranked, with who can use each one |
| [Getting people to join in](docs/2-going-viral.md) | The hook, the pitches, what not to say, the dates |
| [An app anyone can use](docs/3-simple-app.md) | The design rules, the screens, what to build first |
| [app-sketch/index.html](app-sketch/index.html) | The app as a clickable sketch. Download it and open it in a browser |
| [tools/registry_stats.py](tools/registry_stats.py) | Works out our numbers from California's public file. Nothing to install |

## Our rules

1. Your details stay on your device until you press send. No accounts, and no database of people.
2. Sharing your results is off unless you turn it on.
3. Legal only. No fake requests, no flooding, no writing for someone who has not agreed.
4. Say only what we can show.
