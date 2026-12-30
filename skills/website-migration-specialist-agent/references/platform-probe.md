# Platform probe

Test each action on a scratch page or a test site. Record pass, fail and the plan that unlocks it.

| Action | Why it matters | Result | Plan needed |
|---|---|---|---|
| Create a page | one URL per page | | |
| Insert content as native elements | editors can change text later | | |
| Styles and breakpoints | the design survives | | |
| Animations | some builders drop them | | |
| Links open in a new tab | some importers strip the attribute | | |
| Forms and notifications | leads keep arriving | | |
| Custom head and footer code | analytics and structured data | | |
| CMS collections and items | blogs and listings | | |
| 301 redirects | rankings survive | | |
| A redirect from a URL with a query (`/item?id=1`) | many redirect files read only the path | | |
| Robots rules | crawl control | | |
| Publish | go live on demand | | |
| Backups and restore | undo a bad session | | |
| Activity history | see who changed what | | |

## Notes

- Some actions need the designer app open or a higher plan. Write both down.
- Selectors with more than one class, custom breakpoints and keyframes may not import. Count them in the source CSS
  before you promise a pixel match.
- A single-page prototype with a hash router must become separate pages on any real host.
