# Worked example: a 30-page site moves to a new host

Invented company: a regional bakery chain with a 30-page marketing site, a contact form and a newsletter.

1. **Intake.** Sitemap gives 30 URLs. Search data shows 8 pages earn most visits. DNS has 14 records, 6 of them email.
2. **Lock.** The main lock goes on both laptops that push.
3. **Values.** 9 build values and 4 runtime values. One local value differs from production by hash. The production
   value is used.
4. **Parity.** Old and new run side by side. 29 pages match. The menu page differs by 0.4 percent: a font loads
   later on the new host. The owner accepts a font preload fix, and the rerun shows 30 of 30.
5. **Host defaults.** The new host serves its own robots file. It is switched off so the site's file wins.
6. **DNS.** All 14 records are created on the new DNS and match on both nameservers. Web records switch first, then
   the nameservers.
7. **Review.** The independent review finds no critical issue. One medium issue (a missing frame header on the 404
   page) is fixed the same day.
8. **Watch.** The live crawl finds 0 broken links. The newsletter test signup arrives. The old host retires after a
   week.
