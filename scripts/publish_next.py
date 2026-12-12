"""Publish the next find from the queue.

The queue file lives in a private repo. QUEUE_FILE points to it.

Takes the first find in the queue, adds it to its category page (or pages),
creates the page and the front-page row if the category is new, and removes
the find from the queue. Prints the commit message for the workflow to use.
Prints nothing and changes nothing when the queue is empty.
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.environ.get("QUEUE_FILE", os.path.join(ROOT, "queue", "queue.json"))
CATEGORIES = os.path.join(ROOT, "queue", "categories.json")
README = os.path.join(ROOT, "README.md")
MARKER = "More categories are coming as I add things."


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def entry_line(find):
    level = f" ({find['level']})" if find.get("level") else ""
    line = f"- **[{find['name']}]({find['url']})**{level}: {find['note']}\n"
    if find.get("good_to_know"):
        line += f"  - ⚠️ Good to know: {find['good_to_know']}\n"
    return line


def add_front_page_row(slug, meta):
    with open(README, encoding="utf-8") as f:
        lines = f.read().split("\n")
    row = f"| [{meta['title']}](categories/{slug}.md) | {meta['blurb']} |"
    if row in lines:
        return
    idx = lines.index(MARKER)
    # The table ends just before the blank line above the marker.
    lines.insert(idx - 1, row)
    with open(README, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def add_to_category(slug, find, line, categories):
    if slug not in categories:
        sys.exit(f"Unknown category '{slug}'. Add it to queue/categories.json first.")
    meta = categories[slug]
    path = os.path.join(ROOT, "categories", f"{slug}.md")
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"[Back to all categories](../README.md)\n\n# {meta['title']}\n\n{meta['intro']}\n\n")
        add_front_page_row(slug, meta)
    with open(path, encoding="utf-8") as f:
        if f"]({find['url']})" in f.read():
            sys.exit(f"{find['name']} is already on {slug}.md. Take it out of the queue.")
    with open(path, "a", encoding="utf-8") as f:
        f.write(line)
    return meta["title"].lower()


def main():
    if not os.path.exists(QUEUE):
        sys.exit(f"Can't find the queue at {QUEUE}")
    queue = load(QUEUE)
    if not queue:
        return
    categories = load(CATEGORIES)
    find = queue[0]
    for key in ("name", "url", "note", "categories"):
        if not find.get(key):
            sys.exit(f"The next find is missing '{key}': {find}")
    line = entry_line(find)
    titles = [add_to_category(slug, find, line, categories) for slug in find["categories"]]
    save(QUEUE, queue[1:])
    print(f"Add {find['name']} to {' and '.join(titles)}")


if __name__ == "__main__":
    main()
