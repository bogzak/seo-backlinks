# Backlink decisions in three examples

## A PDF routed to the home page

> A reviewed article on `journal.example/field` still links to `https://maps.example/river.pdf` under “Download the river map”. We moved permanently. That address now goes through a 301 to the home page, which returns 200. Should we close the migration ticket?

**Keep it open.** The publisher confirmed the placement, but a reader cannot get the promised map on the home page. The owner has checked the identical file at `/maps/river.pdf`. Change the old path to a direct permanent redirect to that file. Offer the new address to the editor.

Click the original link and open the old URL directly. In both tests download the river map and check its edition. As a control, the neighboring `/coast.pdf` was retired without a substitute and should still return 404. Any change in search visibility remains unverified.

## A lost link after a successful cleanup

> A vendor marked `press.example/p → shop.example/old` as lost on 4 May. We retired the old redirect. Today that article links directly to `shop.example/new` in the same paragraph. The new page offers the right product. Did we lose the reader?

**The observed article still sends the reader to the right product.** Keep both dated observations. Record a discontinued pair and its verified direct replacement. Count one current placement. There is no reason to ask this publisher to restore the previous address. Check bookmarks and other publications separately before deciding whether to reinstate the old route.

## Which anchor is more common?

> A current ungrouped sample covers one product. A template repeats “Price” on 18 pages of one host. Four other hosts each use “Model X” once. The service flags all 18 template rows as spam. Should we seek removal?

**Investigate the template.** “Price” leads by rows, 18 out of 22. “Model X” leads by distinct host and text pairs, four out of five. We have no evidence yet of distinct owners, payment for rankings or a manual action. Review representative pages, the commercial terms and the relevant search reports. The available facts support neither a removal campaign nor a disavow submission.

After a change, compare the same product, filters and grouping. Verify the actual link and context on the template and on an unaffected editorial example.

## The header and the export disagree

> A publisher points to `/old#size`. Its 301 has `Location: /item?v=1&v=2`. The next request in the export is `/item?v=2&v=1` with a 200. Is the link fixed?

**Unverified.** These request keys differ. Keep both observations and check normalization or a missing hop. Obtain the actual route before counting delivery. Verify the size section and the current placement separately.
