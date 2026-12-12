[Back to tools to build apps](../categories/build-apps.md) · [All categories](../README.md)

# How I built my budget app in one night

**Can I afford this?** is a budget app prototype I built for iPhone in one evening. I tried the budgeting apps everyone recommends, and none of them fit how I actually spend, so I made my own and filmed it for a short video. You ask it before you buy something, and it checks your bank balance and the bills coming up. Everything in it is made-up demo data, and the smart parts are simulated for now. It's not financial advice.

**Tools in this build:**

- Claude Cowork for the plan and the mocks
- Claude Code for the build
- Expo and Expo Go to run it on my iPhone
- Apple's SF Symbols for icons

**How I usually build:** I brainstorm in Claude Cowork, do the design specs in Claude Design, then build in Claude Code. Depending on the build, I'll skip a step. For this one, Cowork handled both the plan and the mocks.

## Part 1: the plan, in Cowork

1. **I started with what the video had to show.** Four moments:

   - Can I afford this?
   - sinking funds (money split into pots that carry over)
   - what's due on each card
   - a monthly check-in

   Everything else is built around those four.

2. **I wrote the spec with Claude in Cowork.** It's a `CLAUDE.md` file that Claude Code reads every time it starts, so I never re-explain the app. It covers:

   - the scope
   - the stack
   - every screen
   - the colours and type
   - the copy rules
   - the answer logic
   - the build order

   It more than doubled in size over a few rewrites before any code got written.

3. **I designed the screens in the same place.** Nine phone frames in one `mocks.html` file, over seven rounds. I wanted it soft and calm, not like a bank app:

   - cream, white cards, black text and a honey accent
   - Apple's text styles
   - fonts I already use
   - my own spacing system

   My rule for Claude: the mocks win for looks and the spec wins for logic.

4. **I switched from a web app to a real iPhone app.** The first spec was a phone-first web app with Next.js and real Claude API calls. Right before building, I changed it to a native iPhone app with Expo, React Native and TypeScript, because I wanted more practice building iPhone apps and I'm planning to connect real banks later. Running it in Expo Go meant no Apple developer account, and it gave me the real iOS details: Liquid Glass, native sheets, SF Symbols and haptics.

5. **I set the rules before any code.** Made-up data only, with numbers high enough that nobody mistakes them for mine. No API key in this version, so every smart moment plays a loading skeleton and returns a canned result. Each one is marked in the code so it can be swapped for the real thing later.

## Part 2: the build, in Claude Code

6. **One session, eight steps.**

   1. Foundations
   2. Home and Can I afford this?
   3. Funds
   4. Cards
   5. Check-in and Settings
   6. The simulated smart features
   7. Product link reading
   8. A polish pass for filming

   About five and a half hours start to finish.

7. **I checked every step on my phone.** `npx expo start` on the Mac shows a QR code, I scan it with my iPhone, and the app opens in Expo Go with edits reloading live. After each step I gave feedback out loud before moving on. Some of what changed:

   - Marking a card as paid now slides to the next card with a green tick.
   - Sales tax got its own page.
   - Net became "More in than out" after two wordings I didn't like.

8. **Polish took the longest.** About two hours of reviewing on my phone. The hardest bug was a white flash on sheets that only happened on my iPhone, never in the simulator. It turned out iOS 26 lights up Liquid Glass when you touch a short sheet, so I let the glass show with a cream tint.

**Where it's at now:** all eight steps are done, and every screen works:

- Home
- Can I afford this?
- Funds
- Cards
- Check-in
- Settings

Reading screenshots, links and statements, plus the written check-in summary, are simulated in this version. Next, I'm rolling it out on TestFlight to a small group of testers before it goes to the App Store.

## Part 3: fast follows

If you're building your own, here's how to take the prototype the rest of the way.

### Smart features with the Claude API

1. **Add a small server.** Your API key can't live in the app, because anyone can pull it out of an app file. Expo Router can run API routes (files ending in `+api.ts`) next to your app, and `eas deploy` puts them on EAS Hosting. Keep the key in an environment variable only the server reads. Never start its name with `EXPO_PUBLIC_`, because those get built into the app.
2. **Swap one fake at a time.** Each simulated moment already sits behind one function. Change that function to call your server instead of returning the canned result, and keep the loading skeleton as it is.
3. **Send Claude what it needs to see.** Screenshots go in as images and statements go in as PDFs, and Claude reads both. For a product link, have your server fetch the page and send Claude the text. Some stores block that, so check if they have a product API.
4. **Ask for the exact fields back.** Tell Claude to return JSON with the fields your form needs, like name, price, currency and fund, so the app fills in the same way the fake did. The Claude API's structured outputs can hold it to that shape.
5. **Keep a demo mode.** Leave the canned results behind a switch so you can still film without your own numbers on screen.

### Bank connections

1. **Pick a provider.** You don't connect to each bank yourself. A provider like Plaid (US and Canada) or Flinks (Canada) handles the banks, and your app talks to them.
2. **Move off Expo Go.** Plaid's React Native SDK has native code, so it won't run in Expo Go. You'll need a development build, which is the same kind of build you put on TestFlight.
3. **Start in the sandbox.** Providers give you test banks and test logins, so you can build the whole flow before any account is connected.
4. **Keep tokens on your server.** Your server creates the link token, the app opens the provider's sign-in screen, and your server trades the result for an access token and stores it. The app only ever asks your server for balances and transactions.
5. **Swap the demo data for the feed.** Point "Connect an account" at the provider's sign-in, and have the check-in read the transactions that come back instead of the canned ones.
6. **Apply for production access.** Once it works in the sandbox, apply to go live. Providers review your app first, and pricing depends on the provider.

⚠️ **This is money data.** Read your provider's security requirements before you invite testers to connect their accounts.

💡 **Write the plan before you open Claude Code.** Put as much detail in it as you can, so there's less to fix later.

💡 **Test on your real phone, not just the simulator.** The two bugs that took the longest only showed up on my iPhone.

💡 **Put it on GitHub and work in pull requests.** Create a repository, then have Claude Code open a pull request for each step. You get a clean history of what changed and why, and it's good practice for how real teams ship.

💡 **Give your agent a notes file.** Mine is `AGENTS.md`: what we decided, what I liked and what to watch for. When the session ran out of room halfway through, Claude Code picked up right where it left off.

⚠️ **Keep code projects off an iCloud Desktop.** iCloud moved files out of `node_modules` and the app froze on "Starting project". Moving it to a folder iCloud doesn't sync fixed it straight away.

⚠️ **Expo changes fast.** Tell your agent to check the docs for your Expo version instead of trusting what it remembers.

---

[Back to tools to build apps](../categories/build-apps.md) · [All categories](../README.md)
