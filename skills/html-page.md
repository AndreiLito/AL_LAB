---
name: html-page
description: >-
  Write a desk HTML page that a person can read. Use when building or
  restyling an HTML page, a market overview, a desk note, or when the
  page is one line of inline styles.
---

# HTML page

A page is a document. Mail can keep inline styles, because a mail client drops a stylesheet. A file that a person opens uses one stylesheet and no inline styles.

## Document

1. Pretty-print the HTML. One tag group per line.
2. Put the stylesheet in `<style>`. On this Mac the source is `desk/page.css`. Do not repeat a style on each cell.
3. Use `header`, `main`, and `section`. Each section has an `h2`. A long page has a skip link and a nav of section links.
4. A table has a `thead` and a `tbody`. Wrap it in `<div class="scroll">`. The header row stays put while the table scrolls.
5. Numbers use `tabular-nums` and sit on the right. Buy, sell, hold, and storm use a labelled tag, not colour alone.
6. Put the lead figures in a fact strip: VIX, storm count, buys, commodity buys.
7. A path or a long name wraps. It does not stretch the page.
8. On a narrow screen the table scrolls sideways. The text stays readable.
9. Keep the facts that were already on the page. Do not invent a figure.
10. Print hides the nav and lets the table run down the page.

## Check

Open the file. Read the title, the fact strip, and one table. A page that is still one line has not been written.
