# Accessibility

Accessibility matters to **StudentPy** because every student learning Python and SQL with `sqlite3` should be able to read, copy, run, and contribute to the examples without hitting unnecessary barriers. Whether you use a screen reader, navigate by keyboard, zoom in on your screen, or work from a low-end device or mobile terminal, this repository is meant to be usable for you.

This document covers our accessibility commitments, expectations for contributors, supported environments, and how to report barriers you encounter.

## Priorities

Because StudentPy is a code and documentation repository containing Class 9–12 Python programs and SQL-with-Python (`sqlite3`) examples, our accessibility priorities focus on:

* **Readable code and documentation:** Clear formatting, descriptive variable and function names, plain-language comments, and well-structured Markdown headings so documentation works smoothly with screen readers and text-only viewers.
* **Keyboard and terminal usability:** Interactive CLI examples that accept standard keyboard input and produce clear, text-based output without relying on color, symbols alone, or complex visual layouts to convey meaning.
* **Plain-language explanations:** Keeping instructions and comments straightforward and easy to follow for Class 9–12 learners, including non-native English speakers.

While we aim to align our documentation and examples with good accessibility practices (such as clear heading structure and strong readability), we treat targets like WCAG 2.1 Level AA as an **aspirational goal** rather than a verified conformance claim. We have not conducted a formal third-party accessibility audit.

## Contributor expectations

When submitting pull requests or updating Python programs, SQL scripts, or Markdown docs, please follow these guardrails:

* **Use descriptive names and comments:** Avoid cryptic single-letter variable names where a clear name helps learners and screen reader users understand the logic.
* **Structure Markdown properly:** Use headings in sequential order (`#`, `##`, `###`), write meaningful link text instead of raw URLs or "click here," and include alt text if you ever add images or diagrams.
* **Keep CLI output clear:** Do not rely solely on emoji, ASCII art, or colored terminal text to communicate errors, menus, or results.
* **Describe user-facing changes:** In your pull request description, briefly note how you checked that your code and documentation remain easy to read and navigate using standard keyboard input.

## Reporting accessibility issues

If you run into a barrier while reading the docs, navigating the repository, or running any of the Python/`sqlite3` scripts, please open an issue on GitHub:

* **GitHub Issues:** [github.com/omharde42/StudentPy/issues](https://github.com/omharde42/StudentPy/issues)

When reporting an issue, helpful context includes:
* The task you were trying to complete and the file name or URL.
* What happened versus what you expected to happen.
* Your device, operating system, browser (or terminal/editor), and assistive technology if you use one.

Screenshots or screen recordings are optional, and you never need to disclose personal information or a disability to get help.

### Severity

Maintainers assign or confirm severity during triage—reporters do not need to:

* **High:** A barrier completely prevents you from reading a core doc, running a Class 9–12 program, or navigating the repository without a workaround.
* **Medium:** A task is still possible, but confusing formatting, missing descriptions, or awkward prompts make it significantly harder or slower.
* **Low:** Minor readability or formatting issues that do not block comprehension or usage.

### How we respond

StudentPy is maintained on a monthly update cadence alongside other open-source work:

* **Acknowledgement:** We aim to acknowledge new accessibility issues on GitHub within 7 days.
* **Status updates and workarounds:** During triage, we will share a plain-text workaround if one exists and label the issue based on severity.
* **Fixes and verification:** High-priority fixes are prioritized in the next monthly update cycle or sooner when possible. Reporters are welcome to comment on the pull request or issue to verify whether the fix resolves the barrier.

## Ownership and maintenance

**Om Harde** (`@omharde42`) is the primary maintainer responsible for accessibility in StudentPy. Responsibilities include triaging reported barriers, reviewing pull requests for readability and formatting, and reviewing this statement on a **monthly cadence** as new Python and `sqlite3` examples are added. If maintainership expands or transfers, accessibility ownership will be explicitly documented in the repository `README.md` and updated here.

## Supported environments

StudentPy consists of standard Markdown documentation and Python 3 scripts using the built-in `sqlite3` module. Because it does not ship a custom web UI or GUI framework, accessibility relies largely on standard platform tools:

* **Tested / Primary platforms:** Windows 11 (Command Prompt / VS Code), Linux terminals, and Android (Termux).
* **Browsers:** Standard desktop and mobile browsers used to view GitHub (accessibility depends on GitHub's own web interface).
* **Input methods:** Standard keyboard navigation for CLI prompts and code browsing.

We have not formally evaluated every combination of screen reader (such as NVDA, JAWS, VoiceOver, or TalkBack) across all scripts.

## Known limitations

No specific accessibility issues are currently logged in the repository issue tracker. However, because we have not performed a formal screen-reader audit, learners may encounter minor barriers such as:

* **Plain terminal output:** Long SQL query results or unformatted tables in CLI scripts may be verbose when read aloud by a screen reader.
* **GitHub platform limits:** Any navigation or contrast barriers within GitHub's web interface itself are outside this repository's direct control.

If you hit one of these or another barrier, please report it via [GitHub Issues](https://github.com/omharde42/StudentPy/issues) so we can track and fix it.

## Feedback and improvements

If you have ideas for making this `ACCESSIBILITY.md` clearer, improving our contributor guide, or making the Python and `sqlite3` examples easier to learn from, open an issue or pull request on GitHub. For active barriers blocking your use of the repository, please follow the **Reporting accessibility issues** section above.
