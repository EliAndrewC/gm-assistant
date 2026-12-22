# Research requests to the diagram repository

Load this file when: asking the diagram repository a money question, or taking in its answer.

Research is done in diagram, not here: its record has the search pass, the source archive, verbatim citations and the
checking agents, and diagram feature 389 gave it a "Money and prices" section. Never copy its agents or scripts here
(they depend on ~35 diagram scripts and would drift). The skill CITES its question files.

## Asking

0. **Estimate every figure the request asks for, and log it, before writing the request** (`calibration.md`; time,
   shares and counts take `--unit`). Name the ids in the request file's `**Estimates logged before filing**:` line
   (the gate checks it), and `link` them to the issue once it exists. The values stay out of the issue body.
1. Write the body in `requests/NNNN-<slug>.md` (first line is the title, bolded). Per question, four things:
   - **Question** - what history should answer.
   - **Figure needed** - the number the ledger needs back, and its unit.
   - **Canon beside it** - the `setting/l7r.md` / `setting/budgets.md` figure it must sit beside, quoted.
   - **Region order** - Japan-first (Tokugawa series are the richest for prices and wages) or China-first (geography,
     transport, settlement - the project's usual order), or both.
   A diagram page session writes at most four questions at a time; bundle up to four per issue.
   A question touching wheeled travel says the setting's carts and carriages are UNSPRUNG (no spring suspension, GM
   2026-12-22), so a sprung coach's figures come back labeled comparative.
2. Open and watch it, from the repository root (the token is in the gitignored `webapp/development-secrets.ini`):
   ```
   cd /gm-assistant && tail -n +3 .claude/skills/money/requests/NNNN-<slug>.md > <scratch>/body.md \
     && python3 ~/.claude/hooks/issue_watch.py open EliAndrewC/diagram "Money research: <title>" < <scratch>/body.md
   ```
   `open` also starts the watch. A running diagram session only sees issues it already watches, so point it at a new
   one by commenting on an issue it watches (or the GM pastes the link there). Since 2026-10-18 the GM pre-approves on
   the diagram side any money request he asked to be filed; it starts without a separate approval.
3. Add the issue to the table below.

## Taking in an answer

The answer names, per question, the fragment FILE (`research/questions/NNNN-<slug>.html`), a verdict per figure, and
what is still open.

1. Read the file on diagram's `main` (GitHub contents API with `Accept: application/vnd.github.raw` and main's
   `[github] push_pat`). Check the figure is in the file's findings as quoted, not only in the issue comment.
2. Update the ledger rows it bears on: `source` becomes
   `https://github.com/EliAndrewC/diagram/blob/main/research/questions/NNNN-<slug>.html`, and the label follows the
   verdict:

   | Verdict | Label |
   |---|---|
   | ATTESTED | `historical` |
   | ATTESTED ONLY FOR (a place, period or class) | `historical`, with the scope in `notes`; a Rokugani row carried beyond it is `extrapolated` |
   | NOT ATTESTED / SILENT | `estimated`, or `extrapolated` if it carries a researched relative's price (keep the lead; note the diagram file as searched) |

3. If the history contradicts the canon, change nothing in the canon: put both to the GM. If the GM keeps the canon,
   the row becomes `deviation` with the diagram file as its source.
4. If an answer changes a basket input or the laborer's year, follow `updating.md`.
5. Record a finding for each logged estimate the answer grades (`calibration.md` step 4).
6. Run `check`, commit, push; then post a short verification note and close the issue
   (`python3 ~/.claude/hooks/issue_watch.py close EliAndrewC/diagram#N "what was verified"`). The asker closes.

## Requests

| Issue | Questions | Status |
|---|---|---|
| [EliAndrewC/diagram#1](https://github.com/EliAndrewC/diagram/issues/1) | land price in years of yield; unskilled day wages; the koku of rice; the Kyoto basket (`requests/0001-foundations.md`) | closed, answered by 0248-0251 |
| [EliAndrewC/diagram#2](https://github.com/EliAndrewC/diagram/issues/2) | The Complete Servant (1825): archive it, check the servant wages already extracted into the ledger, add provision prices (`requests/0002-complete-servant.md`; `sources.md`) | closed 2026-10-19 |
| [EliAndrewC/diagram#3](https://github.com/EliAndrewC/diagram/issues/3) | campaign costs I: inns and stabling, hired transport, cloth and kimono, sake (`requests/0003-...`; `questions.md`) | answered 2026-10-19 by 0259-0262: 11 graded or SILENT, E0014 withdrawn (units slip); inns, cheap lodging, cloth, kimono, silk and sake rows moved; copper-to-silver rate asked as a new question; closed |
| [EliAndrewC/diagram#4](https://github.com/EliAndrewC/diagram/issues/4) | campaign costs II: arrows, notice boards and paper, rents, plays and entertainers (`requests/0004-...`; `questions.md`) | answered 2026-10-19 by 0263-0267 and 0190: 16 findings; weapons and entertainment recipes adjusted; rent at 3-6% of value; closed |
| [EliAndrewC/diagram#5](https://github.com/EliAndrewC/diagram/issues/5) | campaign costs III: fruit, salt and small offerings, skilled day wages (`requests/0005-...`) | closed 2026-10-19 by 0272-0275: 3 graded (apples from a Qing court price), the salt bag SILENT; skilled day 17-34 sen |
| [EliAndrewC/diagram#6](https://github.com/EliAndrewC/diagram/issues/6) | PRIORITY: what a small forest shrine cost to build (`requests/0006-...`; estimates E0035-E0051) | answered 2026-10-19 by 0255-0258: E0052 graded (1.46x low), 15 SILENT; sanctuary re-priced; closed |
| [EliAndrewC/diagram#7](https://github.com/EliAndrewC/diagram/issues/7) | the rest of the shrine builder's options (`requests/0007-...`; 84 `shrine catalog` estimates) | answered 2026-10-19 by 0268-0271: 3 graded, 28 SILENT; lanterns, pavilion, tall lantern and site line re-priced; reference 62.7, budget 80; closed |
| [EliAndrewC/diagram#8](https://github.com/EliAndrewC/diagram/issues/8) | kitchen knives (E0156-E0158) and the copper-to-silver rate (`requests/0008-...`) | closed 2026-10-19 (0276-0277) |
| [EliAndrewC/diagram#10](https://github.com/EliAndrewC/diagram/issues/10) | the shrine builder's small lines #6 and #7 never asked (48 estimates; `requests/0009-...`) | closed 2026-10-21 (feature 408; new question 0278) |
| [EliAndrewC/diagram#11](https://github.com/EliAndrewC/diagram/issues/11) | charcoal, ordinary black and fine white (E0159-E0166; `requests/0010-charcoal.md`) | closed 2026-10-22 (feature 410, question 0279) |
| [EliAndrewC/diagram#12](https://github.com/EliAndrewC/diagram/issues/12) | how far goods traveled and what distance did to price: freight by land and water, haul limits, tea caravans, a famous good far from home (E0167-E0168; `requests/0011-charcoal-far-markets.md`) | closed 2026-10-22 (feature 411, questions 0280-0283; E0167-E0168 SILENT) |
| [EliAndrewC/diagram#13](https://github.com/EliAndrewC/diagram/issues/13) | the standard basket in every era: salt, fuel and a room in Kyoto 1745-54; basket cost, unskilled wage and coin rates per era and place (feature 222; `requests/0012-standard-basket-eras.md`) | open |
| [EliAndrewC/diagram#14](https://github.com/EliAndrewC/diagram/issues/14) | the research site's money tooltip, reading gm-assistant's `conversions.json` (feature 222; `requests/0013-money-tooltip.md`) | open |
| [EliAndrewC/diagram#15](https://github.com/EliAndrewC/diagram/issues/15) | price stability by time scale (within a day to a century) and by good, place-to-place spread, and a researched closeness rule for borrowed conversions (`requests/0014-price-stability.md`) | answered 2026-10-25 by 0290-0294: swing notes in `data/swings.jsonl`, the closeness rule in SKILL.md; England's series: GM yes, as comparative sources in "Comparative money: other societies" |
| [EliAndrewC/diagram#16](https://github.com/EliAndrewC/diagram/issues/16) | gold, silver and copper as separate monies: legal against market rates, who paid in what, coin-dependent and sticky copper prices, who lost when rates moved (`requests/0015-three-metals.md`) | answered (0295, 0296); GM 2026-10-25: the ladder stays fixed, a premium by coin is negotiated in play |
| [EliAndrewC/diagram#17](https://github.com/EliAndrewC/diagram/issues/17) | the goods-dollar koku as an index: like-for-like modern goods, housing, era coverage, which mean (`requests/0016-index-basis.md`) | answered (feature 420); applied in 223-224; closed 2026-10-25 |
| [EliAndrewC/diagram#18](https://github.com/EliAndrewC/diagram/issues/18) | miso and soy sauce, and which goods the opening changed (`requests/0017-miso-and-the-opening.md`) | answered (0303, 0304); applied in 224; closed 2026-10-25 |
| [EliAndrewC/diagram#19](https://github.com/EliAndrewC/diagram/issues/19) | books (buying, borrowing, copying), skilled wages (clerk, armed guard, cook, lady's maid), a smith's inputs, sales and income, entertainers' incomes, troupe size, costumes and instruments (`requests/0018-...`; E0169-E0193) | answered 2026-10-26 by 0305-0308: 8 graded, 17 SILENT; tools and entertainment recipes adjusted; closed |

| [EliAndrewC/diagram#20](https://github.com/EliAndrewC/diagram/issues/20) | days worked a year by kind of worker, engaged by the job or the year, how often players performed (`requests/0019-...`; no estimates: filed before the rule) | answered 2026-10-26 by 0307, 0309-0311: farm servants 310-330 days; the 250 stays a labeled convention; closed |
| [EliAndrewC/diagram#21](https://github.com/EliAndrewC/diagram/issues/21) | a household's unpaid work: the year by member, the tasks and their time, the fiber chain, city households, the proverb, why women's work went unrecorded (`requests/0020-...`; E0194-E0218, in hours, days, percent and count) | answered 2026-10-26 by 0311-0317: 7 graded, 17 SILENT; household recipe adjusted; four city prices in the ledger; the `/money/household` page (feature 231); closed |
| [EliAndrewC/diagram#22](https://github.com/EliAndrewC/diagram/issues/22) | when cotton became ordinary clothing in Japan and China, cotton's species and India and Korea, the spread of tomatoes, potatoes and tobacco, what set the speed of a crop's spread (`requests/0021-cotton-and-crop-diffusion.md`; no estimates: every figure is a date) | answered 2026-11-09 by 0318-0321 and 0323-0329 (0322 unused): cotton was Old World in Asia, commoners in cotton by the 1400s in China and the 1600s-1700s in Japan (labeled guesses); no ledger row moved; how common cotton is in Rokugan is with the GM; closed |
| [EliAndrewC/diagram#23](https://github.com/EliAndrewC/diagram/issues/23) | empty charcoal bales (tawara) bought on their own: price, who made them, labor, share of a full bale (`requests/0022-empty-charcoal-bales.md`; E0219) | answered 2026-11-24 by 0335-0337: E0219 SILENT, nearest Edo bales ~0.6-1 sen; empty bale cut to 1-2 sen (extrapolated); straw mat row added (4-6 sen); closed |
| [EliAndrewC/diagram#24](https://github.com/EliAndrewC/diagram/issues/24) | what distance did to price: producer-to-market price ratios (tea, sugar, raw silk, iron), coastal sea freight, wholesalers' and shipowner-traders' margins, coastal ships' size, crew and cost (`requests/0023-producer-to-market-price-spread.md`; E0220-E0238) | answered 2026-12-08 by 0339-0345, 0352-0358: 17 graded, 2 SILENT (E0230, E0238); freight, margin, spread, both-end and ship rows in the ledger; `carry` (feature 233); `questions.md` Trade; closed |
| [EliAndrewC/diagram#25](https://github.com/EliAndrewC/diagram/issues/25) | teapots at three grades: plain earthenware, moderately good stoneware, fine (`requests/0024-teapots.md`; E0239-E0241) | answered 2026-12-15 by 0359: 2 graded (ATTESTED ONLY FOR), 1 SILENT (the fine pot); closed |
| [EliAndrewC/diagram#26](https://github.com/EliAndrewC/diagram/issues/26) | bows and bowstrings, ordinary and fine (`requests/0025-bows-and-bowstrings.md`; E0242-E0245) | answered 2026-12-15 by 0360: 1 graded (the ordinary bow, 2-5x high), 3 SILENT (fine bow, both strings); closed |
| [EliAndrewC/diagram#27](https://github.com/EliAndrewC/diagram/issues/27) | the ranks of household service: menservants (komono, chugen, groom, wakato), women from kitchen maid to the inner quarters, the steward and head clerk who spoke for the house, perquisites and raises (`requests/0026-ranks-of-household-service.md`; E0246-E0256) | answered 2026-12-15 by 0361-0364: 5 graded (chugen/komono, maid, upper maid, the yonin in rice), 6 SILENT (groom, wakato, inner quarters before 1869, banto, tips, raises); closed |
| [EliAndrewC/diagram#28](https://github.com/EliAndrewC/diagram/issues/28) | the trades by grade: carpenters apprentice to master builder, grooms and cartwrights for hire, terakoya teachers and household tutors, embroiderers and fletchers (`requests/0027-trades-by-grade.md`; E0257-E0268) | answered 2026-12-22 by 0365-0368 (on diagram's develop): 6 graded (carpenter grades, teacher's year, fees, pupils), 6 SILENT (apprentice's money, groom, cartwright, tutor, embroiderer, fletcher); carpenter and teacher rows added; closed |
| [EliAndrewC/diagram#29](https://github.com/EliAndrewC/diagram/issues/29) | horses: farm horse and packhorse, warhorse, a horse's keep and working life (`requests/0028-horses.md`; E0269-E0273) | answered 2026-12-22 by 0369-0372 (on diagram's staging): 1 graded (the warhorse, 2-6.5x high), 4 SILENT (farm horse, packhorse, a year's keep, working life); canon price and keep rows, riding, fine-horse and ox rows added; closed |
| [EliAndrewC/diagram#30](https://github.com/EliAndrewC/diagram/issues/30) | swords plain and fine, the work in a sword, armor munitions to fine, second-hand and pawned arms (`requests/0029-swords-and-armor.md`; E0274-E0280) | answered 2026-12-22 by 0373-0376 (on diagram's staging): 5 graded (plain katana and wakizashi 2-6x high, named-smith blade far high, polish in range, fine armor), 2 SILENT (smith-days, munitions armor); sword, fittings and armor rows added; fine kitchen knife row corrected to eight to ten days; closed |
| [EliAndrewC/diagram#31](https://github.com/EliAndrewC/diagram/issues/31) | street food from stalls, the stall keeper's trade, fruit from carts, peddlers and greengrocers (`requests/0030-street-food-and-fruit.md`; E0281-E0286) | answered 2026-12-22 by 0377-0379 (on diagram's staging): 3 graded (noodles, eel skewer, pear), 3 SILENT (rice balls, a stall's takings, mandarins); topped soba, eel, street snack, eating-house meal, pear, stall rent and peddler rows added; closed |
| [EliAndrewC/diagram#32](https://github.com/EliAndrewC/diagram/issues/32) | live-in and live-out servants: the share living in, servants' share of a town, live-out and board-wage pay, broker and short-term hires (`requests/0031-live-in-and-live-out-service.md`; E0287-E0292) | taken up 2026-12-22 by diagram feature 504 (with #33, #39); search passes under way |
| [EliAndrewC/diagram#33](https://github.com/EliAndrewC/diagram/issues/33) | hired carriers: private porters, palanquins (kago, norimono), couriers and letters, ferries; carriers' incomes (`requests/0032-hired-transport-and-carriers.md`; E0293-E0299) | taken up 2026-12-22 by diagram feature 504 (with #32, #39); search passes under way |
| [EliAndrewC/diagram#34](https://github.com/EliAndrewC/diagram/issues/34) | funerals by class, graves and gravestones, posthumous names and memorial services, a household's yearly temple dues (`requests/0033-funerals-and-the-dead.md`; E0300-E0305) | queued 2026-12-22: one diagram feature with #35, after 504 |
| [EliAndrewC/diagram#35](https://github.com/EliAndrewC/diagram/issues/35) | weddings by class, trousseau and dowry, birth and coming-of-age rites, prayers, amulets, exorcism and divination (`requests/0034-weddings-and-religious-services.md`; E0306-E0311) | queued 2026-12-22: one diagram feature with #34, after 504 |
| [EliAndrewC/diagram#36](https://github.com/EliAndrewC/diagram/issues/36) | travel passes and barriers, lawsuits, guild shares and trade dues, fines, commuted labor service and ward levies (`requests/0035-government-fees-and-dues.md`; E0312-E0317) | queued 2026-12-22: one diagram feature with #37, #38, after #34-#35 |
| [EliAndrewC/diagram#37](https://github.com/EliAndrewC/diagram/issues/37) | repairs on a city estate: carpentry on pavilions, gardens and ponds, walls, plaster and roofs, yearly upkeep (`requests/0036-estate-repairs-and-upkeep.md`; E0318-E0323) | queued 2026-12-22: one diagram feature with #36, #38, after #34-#35 |
| [EliAndrewC/diagram#38](https://github.com/EliAndrewC/diagram/issues/38) | town services: physicians and midwives, barbers and baths, masseurs, letter-writers and menders, pawnbroker and moneylender interest (`requests/0037-town-services.md`; E0324-E0329) | queued 2026-12-22: one diagram feature with #36, #37, after #34-#35 |
| [EliAndrewC/diagram#39](https://github.com/EliAndrewC/diagram/issues/39) | yearly incomes: peddlers and small shopkeepers, fishermen and sailors, miners and woodcutters, women's piecework (`requests/0038-incomes-by-occupation.md`; E0330-E0334) | taken up 2026-12-22 by diagram feature 504 (with #32, #33); search passes under way |
| [EliAndrewC/diagram#40](https://github.com/EliAndrewC/diagram/issues/40) | boat prices: rowboats and fishing boats, river barges and passenger boats, sails, nets and rigging, shipwrights (`requests/0039-boats-sails-and-nets.md`; E0335-E0343) | queued 2026-12-22: one diagram feature on boats and fishing (#40-#45), after #36-#38 |
| [EliAndrewC/diagram#41](https://github.com/EliAndrewC/diagram/issues/41) | boatmen's pay, river fares up and down stream, licensed boats and guilds, dues on boats (`requests/0040-boatmen-and-river-fares.md`; E0344-E0348) | queued 2026-12-22: one diagram feature on boats and fishing (#40-#45), after #36-#38 |
| [EliAndrewC/diagram#42](https://github.com/EliAndrewC/diagram/issues/42) | a fisherman's living: income against a farmer's, the fishing year, good and bad years and losses, women's work (`requests/0041-a-fishermans-living.md`; E0349-E0353) | queued 2026-12-22: one diagram feature on boats and fishing (#40-#45), after #36-#38 |
| [EliAndrewC/diagram#43](https://github.com/EliAndrewC/diagram/issues/43) | fishing villages: size and number, the right to fish and licenses, overfishing and its rules, quarrels over grounds (`requests/0042-fishing-villages-rights-and-overfishing.md`; E0354-E0356) | queued 2026-12-22: one diagram feature on boats and fishing (#40-#45), after #36-#38 |
| [EliAndrewC/diagram#44](https://github.com/EliAndrewC/diagram/issues/44) | how fishermen were taxed: Japan, China, the wholesaler's cut, evasion and payment in kind (`requests/0043-how-fishermen-were-taxed.md`; E0357-E0359) | queued 2026-12-22: one diagram feature on boats and fishing (#40-#45), after #36-#38 |
| [EliAndrewC/diagram#45](https://github.com/EliAndrewC/diagram/issues/45) | fisheries as businesses: the great nets, whaling, processing and fish fertilizer, fish prices (`requests/0044-fisheries-and-fish-prices.md`; E0360-E0365) | queued 2026-12-22: one diagram feature on boats and fishing (#40-#45), after #36-#38 |
| [EliAndrewC/diagram#46](https://github.com/EliAndrewC/diagram/issues/46) | building materials: stone at the quarry (wall stone, dressed blocks, paving slabs), bricks and roof tiles, lime and plaster, timber by species and size (`requests/0045-building-materials.md`; E0366-E0373) | queued 2026-12-22: #46 and #47 together, last in the queue (after #40-#45) |
| [EliAndrewC/diagram#47](https://github.com/EliAndrewC/diagram/issues/47) | how far each kind of good was traded: goods that spoil (fresh fish), goods too heavy for their value (stone, firewood), light costly goods (incense), a stated rule of reach (`requests/0046-how-far-goods-were-traded.md`; E0374-E0378) | queued 2026-12-22: #46 and #47 together, last in the queue (after #40-#45) |
| [EliAndrewC/diagram#48](https://github.com/EliAndrewC/diagram/issues/48) | European money by era: London 1820s, medieval Tuscany and Provence, Allen's other cities, where the method holds and where a modern index takes over (`requests/0047-european-money-by-era.md`; E0379-E0381) | queued 2026-12-22, last (after #29-#47) |
| [EliAndrewC/diagram#49](https://github.com/EliAndrewC/diagram/issues/49) | The Complete Servant, second pass: London fares and tariffs (sedan chairs, porters, watermen, post), pay beyond the wage and the law of service, household quantities, an estate's accounts and the indenture (`requests/0048-complete-servant-second-pass.md`; leads in `complete-servant-leads.md`; no estimates: an extraction check) | queued 2026-12-22 beside #48 (the pound's era); diagram quotes the archived book, not the leads file |
| [EliAndrewC/diagram#50](https://github.com/EliAndrewC/diagram/issues/50) | debt: interest by lender and period (checking Goldsmith), collecting a debt, default, bankruptcy and cancellation, who was in debt and how deep (`requests/0049-debt-and-debt-collection.md`; E0382-E0389) | queued 2026-12-22, last (after #29-#49) |
| [EliAndrewC/diagram#51](https://github.com/EliAndrewC/diagram/issues/51) | clothing care: sewing from the customer's cloth, mending and patching, washing-and-resewing and re-dyeing, the secondhand clothes trade (`requests/0050-clothing-care-and-secondhand-clothes.md`; E0390-E0394) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#52](https://github.com/EliAndrewC/diagram/issues/52) | small metal goods: nails by size, hinges, locks and keys, needles and scissors, iron pots and kettles, the tinker's mending (`requests/0051-small-metal-goods.md`; E0395-E0399) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#53](https://github.com/EliAndrewC/diagram/issues/53) | light and heat: lamp oil (rapeseed, fish) and the hours it bought, candles, paper and stone lanterns, braziers, flint and tinder (`requests/0052-lamp-oil-candles-and-braziers.md`; E0400-E0404) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#54](https://github.com/EliAndrewC/diagram/issues/54) | furnishings and footwear: tatami new and re-covered, futons and bedding, shoji paper, chests, paper umbrellas, straw sandals and geta (`requests/0053-furnishings-and-footwear.md`; E0405-E0409) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#55](https://github.com/EliAndrewC/diagram/issues/55) | eating out by grade: noodle shops and cheap eating houses, ordinary and fine restaurants, a banquet with entertainers (`requests/0054-eating-out-by-grade.md`; E0410-E0414) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#56](https://github.com/EliAndrewC/diagram/issues/56) | pilgrimage and travel budgets: a commoner pilgrim's day on the road, a whole trip's cost, the shrine's charges and guides, pilgrimage clubs (ko) (`requests/0055-pilgrimage-and-travel-budgets.md`; E0415-E0418) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#57](https://github.com/EliAndrewC/diagram/issues/57) | medicines and remedies: patent medicines, ginseng and imported drugs, moxa and acupuncture treatments, a course of a physician's medicine (`requests/0056-medicines-and-remedies.md`; E0419-E0423) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#58](https://github.com/EliAndrewC/diagram/issues/58) | gambling and the pleasure quarters: stakes and the house's cut, courtesans' fees by rank, buying out a contract, the price of a daughter's indenture (`requests/0057-gambling-and-the-pleasure-quarters.md`; E0424-E0428) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#59](https://github.com/EliAndrewC/diagram/issues/59) | martial training and sword care: dojo entrance fees and tuition, what each license grade cost, polishing and mounting a sword, armor repair (`requests/0058-martial-training-and-sword-care.md`; E0429-E0433) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#60](https://github.com/EliAndrewC/diagram/issues/60) | arts and learning: lessons in tea, poetry, music and calligraphy, the head schools' license fees, commissioning a painting or calligraphy, mounting a scroll (`requests/0059-arts-and-learning.md`; E0434-E0437) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#61](https://github.com/EliAndrewC/diagram/issues/61) | writing and printing: ink sticks, brushes and inkstones, carving a personal seal, a woodblock edition (carving and each copy), copying fees by the thousand characters (`requests/0060-writing-and-printing.md`; E0438-E0442) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#62](https://github.com/EliAndrewC/diagram/issues/62) | diviners, go-betweens and brokers: fortune-tellers' and yin-yang diviners' fees, marriage go-betweens' gifts, the brokers who placed servants and laborers (`requests/0061-diviners-go-betweens-and-brokers.md`; E0443-E0446) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#63](https://github.com/EliAndrewC/diagram/issues/63) | rewards, bounties and the watch: official rewards for information and capture, ransoms, the night watchman's pay and the ward's watch box (`requests/0062-rewards-bounties-and-the-watch.md`; E0447-E0450) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#64](https://github.com/EliAndrewC/diagram/issues/64) | farm inputs: fertilizer (dried sardines, oil cake, night soil) and what it cost a field, seed, hiring an ox for plowing (`requests/0063-farm-inputs.md`; E0451-E0454) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |
| [EliAndrewC/diagram#65](https://github.com/EliAndrewC/diagram/issues/65) | animals besides horses: oxen, chickens and eggs, dogs (guard, hunting, pet), hunting hawks and the cost of falconry (`requests/0064-animals-besides-horses.md`; E0455-E0459) | queued 2026-12-22, after #50 (daily-life batch #51-#65) |

## Next candidates (not yet asked)

- After diagram#48 is answered: give European comparative rows era files (London 1820s, Lucca/Marseille 1300s) and convert
  each row through its era, retiring the flat 145 sen a pound and the florin's 8 zeni (GM 2026-12-22).
- After diagram#47 is answered: give `carry` a reach (a good's keeping days, or the share of its price freight may
  take) so past it the answer is "not traded here; people use X instead" rather than a price (GM 2026-12-22).
- The flagged recipes first (weapons, food, entertainment, household, other: `calibration`), then whatever the table
  asks for.
