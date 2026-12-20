---
name: html-page
description: >-
  Write a desk HTML page that a person can read. Use when building or
  restyling an HTML page, a market overview, a desk note, or when the
  page is one line of inline styles.
---

# HTML page

A page is a document. Mail can keep inline styles, because a mail client drops a stylesheet. A file that a person opens uses one stylesheet and no inline styles.

Sources checked 20 December 2026: [MDN structuring documents](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents), [MDN HTML accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML), [Chrome HTML guidance](https://developer.chrome.com/docs/modern-web-guidance/guides/html/html), [WHATWG HTML](https://html.spec.whatwg.org/).

## Document

1. Start with `<!DOCTYPE html>` and `<html lang="en">`.
2. In `<head>` put charset, viewport `width=device-width, initial-scale=1`, a title, and one stylesheet.
3. Pretty-print the HTML. One tag group per line.
4. Use landmarks: `header`, `nav`, `main`, `section`, `footer`. Use `main` once. Put it directly in `body`.
5. One `h1` names the page. Headings do not skip a level. Each `section` starts with an `h2`.
6. A long page has a skip link to `main` and a nav of section links.
7. Use `button` for an action and `a` for a link. Do not fake either with a `div`.
8. A table has a `caption`, a `thead`, and a `tbody`. Header cells are `th`. Wrap the table so a narrow screen can scroll it.
9. Numbers use `tabular-nums` and sit on the right. Buy, sell, hold, and storm use a labelled tag, not colour alone.
10. Put the lead figures in a fact strip.
11. A path or a long name wraps. It does not stretch the page.
12. An image that carries meaning has alt text. A decorative image has `alt=""`.
13. A form control has a `label`.
14. Keep the facts that were already on the page. Do not invent a figure.
15. Print hides the nav and lets the table run down the page.
16. On this Mac the stylesheet source is `desk/page.css`. Drive pages embed that stylesheet, because Drive preview may not load a sibling file.

## Check

Open the file. Read the title, the `h1`, the first section, and one table. A page that is still one line, or that uses a `div` where a landmark belongs, has not been written.
