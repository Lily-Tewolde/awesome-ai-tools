[Back to all categories](../README.md)

# The find queue

New finds wait in a private queue before they go live, so nobody sees them early. Every day, the top find gets added to its category page here as its own commit. The job tries at 8:17 am, 12:17 pm, 4:17 pm and 8:17 pm Vancouver time, and only publishes once a day, so a late or skipped run gets caught by the next one. If the queue is empty, nothing happens that day.

Each find in the queue looks like this:

```json
{
  "name": "Realtime Colors",
  "url": "https://www.realtimecolors.com",
  "note": "Try a color palette and fonts on a real website layout before you commit to them.",
  "level": "Beginner",
  "good_to_know": null,
  "categories": ["design"]
}
```

1. **level** is only for tools. Leave it as `null` for websites.
2. **good_to_know** is for things like a paid plan after a free trial. Leave it as `null` if there's nothing to flag.
3. **categories** uses the page names from `categories.json`. A find can go in more than one.

To add a new category, add it to `categories.json`. Its page and its row on the front page get made with its first find.

You can also publish the next find right away from the Actions tab: open "Publish a find" and click "Run workflow".
