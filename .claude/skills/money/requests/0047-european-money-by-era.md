**Money research: European money through baskets and wages - London in the 1820s, medieval Tuscany and Provence, and the other cities our comparative sources come from**

**Estimates logged before filing**: E0379-E0381

Asked by the GM (2026-12-22), in his words (dictated): *"when it comes to prices in something like 'The Complete
Servant,' which is gonna be in, like, shillings ... do we have similar things in place to make sure that we're doing
our price conversions with the same level of rigor? ... doing an apples for apples comparison instead of just using
... a blind inflation adjuster calculation ... I would have the same question about francs or lira or whatever
currency was in use, pound sterling, uh from other pre-modern sources ... if we're looking at, like, a 20th-century
source, then we can probably just mostly do a modern ... inflation-adjusted number."*

The money skill converts Japanese and Chinese money through per-era files (`data/eras/*.json`: Kyoto 1745, Edo 1830,
Beijing 1736, Canton 1835 and others): each era's coins by silver or copper content (0287, 0289), the cost of the
standard basket there and then (Bassino & Ma, 0249, 0286, 0288), and its unskilled day wage (0250). European money
has no era: every English comparative row (the Complete Servant's wages, 0252-0254) uses one flat rate, 145 sen a
pound, from an old spreadsheet; a wage anchor would give ~180. Medieval Lucca and Marseille rows (Smail, *Legal
Plunder*) use "1 florin ~ 8 zeni" with no derivation. Bassino & Ma built their Asian basket on Robert Allen's
welfare-ratio method, which Allen and others applied to London, Amsterdam, Paris, Florence and more; the same data
should let a European era stand beside the Asian ones.

### 1. London (and southern England) in the 1820s

- **Question**: for London about 1820-1830, and for the southern English countryside where the Complete Servant's
  country houses stood: the cost of Allen's subsistence (and respectability) basket in pounds, shillings and pence; an
  unskilled building laborer's and a craftsman's day wage; the coins by gold and silver content after the 1816-21
  recoinage (the sovereign, the shilling); a room's or a cottage's rent.
- **Figure needed**: basket cost a year (shillings); laborer's and craftsman's day (pence); grams of silver and gold a
  shilling and a pound; rent a year.
- **Canon beside it**: the reference era Kyoto 1745-54 (`data/eras/kyoto-1745.json`) and its 12.5-sen laborer's day.
- **Region order**: England.

### 2. Medieval Tuscany and Provence

- **Question**: for Lucca and Marseille in the 1300s (Smail's *Legal Plunder*), or the nearest series (Florence, which
  Allen and Goldthwaite cover): the florin and the silver money of account (*lira*, *soldo*, *denaro*; Provence's
  *livre*, *sou*, *gros*) by metal content; a laborer's day; a basket's cost.
- **Figure needed**: silver or gold grams per coin; laborer's day in local money; basket a year.
- **Canon beside it**: the ledger's medieval rows (a horse or mule 330-2,000 sen; a common sword 7-53 sen).
- **Region order**: Italy, then France.

### 3. The other European cities a comparative source may come from

- **Question**: which cities and periods do Allen's (and successors': de Zwart, van Zanden, Malanima) basket and wage
  series cover - Amsterdam, Antwerp, Paris, Strasbourg, Madrid, Valencia, Vienna, Krakow, Florence, Naples - and give
  each one's basket cost, laborer's day and coin content at a few dates (1500, 1650, 1750, 1820), so a future
  comparative row can name its era.
- **Figure needed**: per city and date, basket a year, laborer's day, grams of silver per unit of account.
- **Canon beside it**: none.
- **Region order**: Europe.

### 4. Where the method holds, and where a modern index takes over

- **Question**: are Allen's European baskets and Bassino & Ma's Asian ones close enough to compare directly (bread or
  oats against rice by calories; cloth, fuel, lighting and rent), and what adjustment do economic historians make? From
  what date is an ordinary price index into modern money sound - the industrial era, the 1870s gold standard, the 20th
  century - and how is the switch made without a jump?
- **Figure needed**: the stated adjustment between the baskets (ratio or method); the date from which a consumer price
  index is used, with its source.
- **Canon beside it**: the skill's two dollar readings (goods dollars by the basket, wage dollars by the laborer's day)
  and the Tokyo 1882 era, the latest it holds.
- **Region order**: comparative method first, then each region.
