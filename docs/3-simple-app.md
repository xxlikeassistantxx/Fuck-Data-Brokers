# An app anyone can use

**Short answer:** the original tool has no buttons and windows, only a text menu in a terminal. We sketched a version with one question per screen. Open [`app-sketch/index.html`](../app-sketch/index.html) in a browser to click through it. It sends nothing, and the companies in it are made up.

## Design rules

1. One question per screen, with one main button.
2. Short words. If a ten-year-old would ask what it means, change it.
3. Say why we ask for each thing, right where we ask.
4. Show the letter in full, with three plain lines above it saying what it says.
5. Never surprise anyone. Nothing goes out until they press send, five at a time.
6. Every result comes with one next step.
7. Big buttons, bigger-text switch, works by keyboard and on a small phone.
8. The scoreboard is off. The screen shows exactly what it would send.

## The screens

| Screen | What it does | Command behind it in the original tool |
|---|---|---|
| Home | One button: Start | None |
| Where do you live? | Picks the right law. Sends Californians to DROP first | `setup` |
| What do you want to do? | Delete me, show me my file, or both | `letters`. The file request is new |
| How should they go out? | Email, paper, or email then paper | `send`. Paper is new |
| Who are they from? | Name, email, and an address for paper letters | `setup` |
| Read your letter | Plain summary, then the full letter | `letters` |
| Send 5 today | Opens your own email with the letter written | `send` |
| Your answers | Who deleted you, who is late, what to do next | `status`, `inbox`, `reply`, `chase`, `noid`, `formproblem` |
| Share | A card to copy. The scoreboard switch, off | `list --hide`. The scoreboard is new |

## Two homes for the same design

| | A web page, in this project | A window for the original tool |
|---|---|---|
| Best for | Phones, and people who will not install anything | People who already use the tool |
| Can do | Write letters, print them, open your email | Everything: send, read replies, chase |
| Cannot do | Read your replies or send for you | Run without Python |
| How we prove it is private | The browser itself blocks the page from sending anything. The sketch already does this | It runs on your own computer |
| Who decides | Us | Its owner |

Start with the web page. It needs no install and no server, and hosting it is free. A download would cost more: signing a Windows app is about $10 a month, and Apple charges $99 a year (we have not checked Apple's price).

The eight other tools we looked at already send emails or fill in forms. We found none that prints paper letters or publishes a scoreboard, so those two are what would set this apart.

## If we offer it to the original project

The owner [is open to a UI, on conditions](https://github.com/gary23w/f-ck_data_brokers/wiki#a-ui-on-conditions):

- Python's built-in library only. Nothing new to install.
- One person's own computer. No accounts, no sign-in, no shared server.
- Buttons for the commands that exist, not a second engine.
- Small enough to read in one sitting, and it matches their look.
- Not something one AI prompt produced. Whoever sends it must understand every line and stand behind it.
- Show a sketch in their Discord first.

So this sketch is for showing and discussing. AI helped make it, and we should say so. It is not ready to send as code.

## What to build, in order

1. **Watch five people use the sketch** who would never open a terminal. Do not help them. Fix whatever stops them.
2. **The web page:** choose a state, write the letter, print it or open it in your email.
3. **Memory and reminders**, saved only on the person's own device, if they want that.
4. **The scoreboard**, once letters and replies carry dates. Nothing to show before then.

## Still open

- No lawyer has read the letter wording in the sketch.
- The state list in the sketch must be checked again when laws change. It switches Louisiana and Oklahoma on by itself on January 1, 2027.
- Whether big email companies slow people down for sending many of these. That is one reason for five a day.
