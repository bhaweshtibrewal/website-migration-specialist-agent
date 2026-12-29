# Host cutover kit

Use this when the same site moves to a new host or runtime. The pages should not change. Your job is to prove that.

## 1. Lock main first

Install a pre-push hook on every machine that pushes. It blocks any push that deletes main or replaces its history
by force. Normal pushes pass. During a move many branches land, and one bad force push can erase the base.

## 2. Values and secrets

- List every value the build reads and every value the running site reads. Public build-time values count.
- Compare each value on the new host with production by hash, never by eye and never by printing it. A stale local
  copy can differ from production.
- Some build tools copy local environment files into the bundle. Build from a clean folder with no local env file.

## 3. Parity, page by page

Run old and new side by side (for example two local ports, or production and a staging address).

| Check | Per URL |
|---|---|
| Status | Same code, same redirect target |
| Size | Response bytes within a small range |
| Headers | Content security policy, transport security, frame options and cache rules present and equal |
| Look | Full-page screenshots at a desktop and a phone width, animations off, random values seeded |

- Flag a page when its changed pixels pass a tolerance (default 0.1 percent; change to fit).
- The bar is zero differing pages, or a written reason for each one.

## 4. Check what the new host turns on by default

- A managed robots file that overrides yours.
- Bot modes that challenge real users, API clients or AI agents.
- Catch-all redirect rules that can become an open redirect.
- Paid logging or analytics switched on by default.
- Size caps on uploads, source maps or bundles.

## 5. DNS in a safe order

1. Export every record from the old DNS. Email records first: mail exchange, sender policy, signing keys and the
   reporting policy.
2. Create them on the new DNS. Email records stay DNS-only, never proxied.
3. Query both the old and the new nameservers and compare record by record.
4. A day before (default), lower the time to live on the web records.
5. Switch the web records, then the nameservers. Keep the old values as the rollback list.
6. For a while some resolvers still use the old nameservers. Point the old zone's web records at the new host too.

## 6. Security review after the switch

An independent reviewer reads the new deploy path: no secret baked into the bundle, headers present, no side door
build that skips the checks. A critical finding blocks the cutover or rolls it back.

## 7. Watch

- Crawl the live site the same day.
- Watch errors and form submissions for 48 hours (default).
- Keep the old host ready for rollback for 7 days (default), then retire it.
