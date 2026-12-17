# Naming and web UI conventions

## Files, folders, and URLs

- Use a leading underscore for working and generated folders that don't belong in the final deliverable, such as `_site/`. Explicitly ignore build output in Git and exclude it from packaging as needed. A leading underscore does not make Git exclude anything. Required Quarto files such as `_quarto.yml` are source, not output.
- Prefer underscores in new source filenames, for example `net_work_and_friction.qmd`, so a filename can be selected as a word in editors that treat underscores as word characters. Don't rename existing files just to enforce this convention.
- Prefer hyphens for distinct public URL slugs, for example `/net-work-and-friction/`, when filenames and URLs can be configured separately. [Google Search Central's URL guidance](https://developers.google.com/search/docs/crawling-indexing/url-structure) recommends hyphens in URLs; it doesn't require changing source filenames.

## Python examples and launchers

- Use an importable module name for reusable code. Keep class names in PascalCase. A directly run teaching launcher can use `PascalCase-role.py` or `PascalCase-role_detail.py`, such as `Clock-test.py`; use an importable `test_clock.py` when a test runner needs to discover the module. Keep prompts and demo output behind an entry-point guard.
- Use `Clock-test.py` and `click/chronocurrents/dev/Clock.py` as the launcher/class pair. Keep the original TVShows example as a reference for reading records into objects and lists. Its annotations and comments are useful context; the temporary resource paths aren't a convention.
- Keep non-code assets intended for a packaged application separate from modules. The existing `src/main/resources/` is a staging location for such assets, not a guarantee that Python will find or bundle them. Treat machine-specific settings and generated logs as external inputs or outputs, not packaged fixtures. File I/O is a useful learning example, especially when no console is visible. Keep the concept without copying environment dumps or personal paths into logs.

## Headings and navigation

- Use one H1 per rendered page. In Quarto the YAML page title supplies the H1; start body headings at `##`, then nest them logically. This is a project convention for clarity, not a Google crawl requirement. [Google's title-link guidance](https://developers.google.com/search/docs/appearance/title-link) recommends making the main title visually distinct.
- Aim to make common tasks reachable in three to four clicks or fewer. Use labels that say what people can do. Test real routes and keyboard navigation rather than counting every possible click.

## Touch, readability, and feedback

- Aim for a clickable area of at least 44 by 44 CSS pixels, even when an icon is smaller. This is the project's preference and matches the [WCAG enhanced target-size criterion](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html); WCAG 2.2 AA has a [separate 24-pixel minimum with exceptions](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- Over images or varied backgrounds, try light text with a dark shadow, or dark text with a light shadow. If a shadow isn't enough everywhere the text appears, use a tinted overlay or solid backing. Check [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
- Make a click visibly register. A restrained movement, border, or shadow change can indicate the pressed state without taking the place of keyboard focus. Respect reduced motion.
- Show when the app is working, buffering, or streaming; report completion and errors. Use real progress when known, otherwise show an honest loading status. Make important status updates available without moving keyboard focus. [WCAG status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
