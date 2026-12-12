[Back to all categories](../README.md)

# The find queue

New finds wait here before they go live. Every day at 10:23 am Vancouver time, the top find in `queue.json` gets added to its category page as its own commit. If the queue is empty, nothing happens that day.

Each find looks like this:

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
