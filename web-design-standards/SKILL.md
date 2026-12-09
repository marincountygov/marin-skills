# Web Design Standards Skill

Use this skill when creating or reviewing page chrome for MarinOS web apps and documentation: the MarinOS banner, the app/document header, and the site favicon.

This skill covers page-structure and navigation conventions only. It does not cover County visual identity (colors, type, logo use — see `design-review`) or resident task-flow design (see `digital-service-design`).

## When to use this skill

- Adding or reviewing a header on a MarinOS app or documentation page.
- Adding pages below the home page to a multi-page site (for example, a documentation collection with a landing page, a collection index, and individual documents).
- Adding or changing a favicon.
- Deciding where a utility link (view source, download, share, edit) should live on a page.

## Header contents

A header holds navigation only: the identity mark, the app name, and primary navigation links (`app-nav`). It does not hold one-off utility or action links such as "View JSON-LD," "Download," "Edit this page," or "Copy link."

Put utility and document actions in the page body, near the content they act on — for example the page's `<marin-actions context="page">` group (Copy, Download, Share, Bookmark, Print) rather than in the header bar. On a results page it sits with Sort in the toolbar above the results; a home page with a search box has none; on every other page it is directly under the title. This keeps the header's contents predictable across every page: a user should always be able to look at the header and see only "where am I and where can I go," never a mix of navigation and one-off actions.

## Header on pages below the home page

Every page of an app, however deep, draws the same shared header as the home page: `<marin-app-header app-name="...">` (with `title-heading="false"` when the page has its own title, which is then its one `h1`), and `data-app-root` on `<body>` (`../` one folder down, `../../` two) so the app name links to the app's home page. There is no breadcrumb: the app name is the way home, tabs or a document set's left navigation show the place, and links to a page's parents are part of its content (a "Part of" or "Service area" row). A script that generates pages writes the same header, never a hand-built one. `vendor/marinos/audit-header.py` lists a page or generator that does not.

- Do not add a `breadcrumb-nav`, a `site-header` or a trail of links to a header; those classes are retired.
- A single decorative icon sits in the header's `<template data-icon>`, and it is the app's icon on every page.

## MarinOS identity mark

The MarinOS banner and the site favicon both use the same shared MarinOS icon (the four-square mark defined in `marin-ui`), not a separate logo file or unrelated glyph.

- In the banner, place the icon immediately before the word "MarinOS" and color it with `currentColor` so it always matches the banner text color.
- Use the same icon as the favicon via the inline SVG data URI documented in [`marin-ui/docs/app-shell.md`](https://github.com/marincountygov/marin-ui/blob/main/docs/app-shell.md). Do not add a separate `.ico` or PNG favicon file — this keeps the identity mark self-contained and versioned with the rest of the shared bundle.

## Structured data (JSON-LD)

Every MarinDocs document page embeds a `<script type="application/ld+json">` block describing the document (schema.org `HowTo`/`DigitalDocument`, extended with the `marin:` vocabulary for fields schema.org doesn't cover — responsible roles, decision branches, workflow metadata). This is not optional metadata bolted on for SEO: it is load-bearing content that the page's own JavaScript reads at runtime —

- the **JSON** item in the page group's Download menu serializes this exact block;
- the **Flow view**, where present, is rendered entirely from this block (section/step names, ordering, and branching), not from separate data;
- any future machine consumer (search, another MarinOS app, a data export) should be able to read one canonical structured block instead of scraping the rendered HTML.

Keep the JSON-LD in sync with the visible page: a heading, step name, or section title that changes in the HTML must change in the JSON-LD `name` field too, or the Flow view and the Download JSON output will drift from what the reader sees in Text view. See `marin-docs/sop/*.html` for the current reference implementation and `marin-docs/docs/sop-workflow-schema.md` for the schema's `marin:` extensions.

## Interface copy and component conventions

- Use sentence case for interface copy: buttons, form labels, and navigation-item labels. Do not use stylized all-caps text (`text-transform: uppercase`, or typing labels/headings in all capitals) unless a request specifically calls for it — all-caps is not a default emphasis or wayfinding device in this system. (Heading *case* specifically — AP-style sentence case — is a `marin-digital-standards/content-design/interface-writing.md` rule, not this skill's.)
- On directory cards, make the heading the destination link; do not add a duplicate "Open" link.
- A card holds a linked name, then one description or one or two figures. A small line (a date and source, a class code) shows only when the name cannot tell two cards apart, and a badge only for a status. No counts, section totals or "Updated" line. Everything else belongs on the page the card opens. In a MarinOS app, `marinCard` draws it.
- Bare `<nav>` elements do not use Pico's default `justify-content: space-between` — `marin-ui` resets it sitewide (`nav { justify-content: flex-start; }`) so nav content groups together by default; a component that needs its items spread apart sets `justify-content` explicitly for that one case.
- **Only the designated buttons share the row.** A toolbar holds Sort, a choice of layout, the action buttons and a tool's own buttons, and nothing else: no dropdown, checkbox, search box, count, label or other text. Anything else goes on its own line below the buttons.
- Action buttons (Copy, Download, Share, Bookmark, Print, RSS, Expand) come from the shell's `<marin-actions>`, in that order, spaced 8 pixels apart at 44 pixels square; `vendor/marinos/audit-actions.py . --fail` runs in every app's `scripts/check.sh`. Sort buttons come from `<marin-sort>` (icons only, first in the toolbar, the order kept in the address and said to screen readers), and table headers are sorted by the shell. Any other choice with several options uses the shared `.menu` disclosure-button component rather than a row of separate always-visible buttons. A menu closes when focus leaves it (WCAG 2.2 AAA, 2.4.12), and its focused or hovered item uses `--app-tint` behind `--app-accent-on-tint` (7:1). See [`marin-ui/docs/components.md`](https://github.com/marincountygov/marin-ui/blob/main/docs/components.md) for the component markup.
- Do not add external font, CSS framework, icon, or JavaScript CDN references to page chrome. Use the local files the Marin App Shell installs; body/UI text comes from local Open Sans and heading/display text from local Jost when the bundle supplies those tokens.

## Links say what they do

The App Shell (2.20.0 and later) gives every link an icon and words that say what it does, with no app code: phone, text message, email, file (type and size), calendar, feed, map, or another site. Write only the link text and, for a file, `data-link-size` when the data has the size. See `marin-ui/docs/components.md` ("Link context").

- Do not write "(opens in a new tab)", "(external link)", a file type or a hand-drawn icon on a plain link; the shell adds them.
- Outside links open in the same tab. Only a feed or a map keeps `target="_blank"`; in app code, end that line with `audit-links: allow`.
- MarinOS apps and marincounty.gov are this site: no outside-site icon.
- Set `data-link-kind` when the address hides the kind (`download?id=4` is `data-link-kind="pdf"`), and `data-link-context="off"` only where an icon would be wrong.
- `vendor/marinos/audit-links.py . --fail` runs in every app's `scripts/check.sh`.
- Code or a test that compares a link's text leaves out what the shell adds (`.link-context-type`, `.visually-hidden[data-link-context-part]`), or uses the full name: "Story 200 (external site)". Marin Mentions redrew its first cards, and tests in ten apps failed, until they did.

## Boundaries

`marin-ui` is the implementation source of truth for the exact markup, CSS classes, and favicon data URI referenced above — cross-link to it instead of duplicating markup here. Use `design-review` for County color, typography, and logo-use rules, and `digital-service-design` for resident-facing task flows. This skill does not perform accessibility conformance review; hand off contrast, keyboard, and screen-reader questions to `accessibility-review`.
