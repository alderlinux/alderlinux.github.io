---
title: Contributing
summary: Where to report, propose and help. Issues are the only intake channel, and RFCs record the decisions that are costly to reverse.
---

Alder is a personal, opinionated distribution, built for its maintainer’s hardware and use. You are welcome to use it and to report what you find, but there is no hardware support list and no promise that a request will be taken. This page is the way in. The how-to is [CONTRIBUTING.md]({{repo}}/blob/main/CONTRIBUTING.md), and who decides what is in [GOVERNANCE.md]({{repo}}/blob/main/GOVERNANCE.md).

> **Suspected vulnerability?** Report it privately by following the [security policy]({{repo}}/security/policy). Do not put security details in a public issue.

## Start in the right place

| I want to | Go to |
| --- | --- |
| Report something broken, wrong or regressed | a [bug report]({{repo}}/issues/new?template=bug_report.yml) |
| Propose a capability or a change in behaviour | a [feature or design proposal]({{repo}}/issues/new?template=feature_request.yml) |
| Implement something | a pull request that links an `accepted` issue or an accepted [RFC]({{rfcs}}/README.md) |
| Report a problem in KWin, Plasma, GTK, Fedora or an app | that project's tracker. Alder fixes upstream first. |

## How work is decided

1. Search the [issues]({{issues}}) and the [RFC registry]({{rfcs}}/README.md). New issues get `needs-triage`.
2. Describe a concrete outcome, and wait for `accepted` before starting substantial work. A typo or a broken link may go straight to a pull request.
3. If the issue is labelled `needs-rfc`, the design is written and accepted first. Anyone may draft an RFC; only the owner accepts or rejects it.

## Improve this website

The site is in [alderlinux.github.io](https://github.com/alderlinux/alderlinux.github.io). Docs pages are Markdown files in `content/docs/`, and every page has an "Edit this page" link. Website work is tracked in the [Website milestone]({{repo}}/milestone/5).

## Ground rules

- The design [mockups]({{repo}}/tree/main/design/mockups) are the contract. A surface that has one meets its parity points.
- Decision logic states its claims first: a proof, a model or a property test. See [verification]({{docsrc}}/verification.md).
- Show what you exercised and what happened. Say what you did not run.
