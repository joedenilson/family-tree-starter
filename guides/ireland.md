# Irish records

Checked December 2026. Sites change, so confirm before relying on anything here.

## Start here (free)

| Source | What you get |
|---|---|
| [irishgenealogy.ie](https://www.irishgenealogy.ie/) | Civil register images: births from 1864, marriages from 1845 (Catholic from 1864), deaths from 1864. Roughly the last 100, 75 and 50 years are held back. Also some church records |
| [National Archives census](https://nationalarchives.ie/collections/search-the-census/) | 1901, 1911 and 1926, plus scraps from earlier. 1926 is good for filling in missing children |
| [registers.nli.ie](https://registers.nli.ie/) | Images of Catholic parish registers, mostly up to about 1880. No name search |
| [FamilySearch](https://www.familysearch.org/) | Free account. Indexes to the above, and a **full-text search** that reads handwriting in deeds, court books and some registers |
| [Griffith's Valuation](https://www.askaboutireland.ie/griffith-valuation/) | Who held which land, about 1847-64 |
| [irishgraveyards.ie](https://irishgraveyards.ie/) and [Find a Grave](https://www.findagrave.com/) | Headstones, and who shares a plot |
| [rip.ie](https://rip.ie/) | Recent death notices, which name families |
| [GRONI](https://www.nidirect.gov.uk/services/go-groni-online) | Northern Ireland certificates (pay per record) |

Paid: Irish Newspaper Archives is the best value for obituaries and local news.
Ancestry has a name index to the Catholic registers, which tells you which page to read on the free site.

**RootsIreland bans AI assistants, and accounts have been closed. rip.ie bars them too.** Use those two yourself, not through an AI:
save the pages as an ordinary visitor and let the AI read your copies.

## Order that works

1. Civil death, then marriage, then birth. The marriage names both fathers.
2. The 1901, 1911 and 1926 censuses for the household.
3. Births of **all** the children, for the mother's maiden name and the townlands.
4. Parish registers before 1864. Griffith's for the land.

## Traps

- **The townland is everything.** Find the family's, and its civil parish and registration district.
  [townlands.ie](https://www.townlands.ie/) helps.
- The Catholic parish, civil parish and registration district have different names and borders.
- Before 1864 there is usually no civil birth. Look for a baptism.
- A registered birth date can be later than the real one, because of fines for registering late. Baptism before "birth" is normal.
- Mc, Mac and O' come and go. Search with and without them.
- Most 19th-century census returns were destroyed. Old-age pension applications from 1909 on, which searched the 1841
  and 1851 censuses, can name **both parents**. Try them for anyone alive and over 70 after 1909.
- The Valuation Office's revision books follow a farm from holder to holder after Griffith's. Some are on FamilySearch.

Stuck? See [side avenues](side-avenues.md): newspapers, probate, dog licences, court books and more.

## For an AI or a programmer

The census has a public search service that returns data directly:
[1901 and 1911 documentation](https://api-census.nationalarchives.ie/census/docs). 1926 is separate:
`https://c26-api.nationalarchives.ie/api/census/query_c26a?surname__icontains=NAME&county=COUNTY&limit=50`.
Each result names its form (`aform_name`), and the picture of it
is at `https://c26-api.nationalarchives.ie/api/census/image_c26/` plus that name (follow the redirect). Forms give children's
ages in months, which the index leaves out. Leave 2-3 seconds between requests. Error 429 means slow down, not "no results". Old
`census.nationalarchives.ie/pages/...` links have stopped working.
