# How the lookup works

The order numbers, row positions and split at 40 are invented. The two levels illustrate routing. Each group of three numbers represents one leaf page. The highlighted path shows a lookup that needs a table row. No query was timed.

- [PostgreSQL index introduction](https://www.postgresql.org/docs/current/indexes-intro.html) explains why a planner might choose a scan, how an index can narrow a search and why writes require extra work.
- [B-tree structure](https://www.postgresql.org/docs/current/btree.html#BTREE-STRUCTURE) explains internal pages, leaf pages and pointers to table rows.
- [Index-only scans](https://www.postgresql.org/docs/current/indexes-index-only-scans.html) describes when the database can avoid visiting the table. The animation assumes the order details are outside the index.
