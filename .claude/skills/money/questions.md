# Campaign questions and the categories they belong to

Load this file when: a price question comes up at the table, a new kind of thing needs a price, or you are adding rows
or consistency rules.

The GM (2026-10-18): not a list of everything made up front, but each new thing or category researched as it comes up,
and *"these things should make sense relative to each other"*. Each category below has a **recipe** (how to derive a
new item in it) and the **consistency rules** (`webapp/l7r/money/data/rules.jsonl`) that keep it in line with the rest.
Answered prices are a synthesis: source rows may disagree (place, period, debased coin, a different koku) and keep
their reasons, but what the skill answers with satisfies every rule; a note never exempts a row.

Every first answer below is an **estimate** derived from named rows, until the research marked "requested" comes back
([diagram#3](https://github.com/EliAndrewC/diagram/issues/3), [diagram#4](https://github.com/EliAndrewC/diagram/issues/4)).
The yardstick throughout is the unskilled laborer's day, ~12.5 sen (12-13).

## Wages

**Recipe.** One wage sets a floor on another (the GM: *"if you can earn more money doing a different thing that is
unskilled labor ... people will tend to move to the more lucrative profession"*). Unskilled ~12.5 sen a day is the floor;
a skilled craftsman 17-34 sen (1.3-2.6x the unskilled day: Osaka carpenters ~1.8x their helpers, a village carpenter 2.6x the farm rate, Beijing ~2x; diagram 0275); a household servant is paid less in coin because board and lodging come with the
post. A price made by labor is at least the labor-days in it times the wage. Live-in posts by the year, with board (diagram 0307): a
servant ~3 koku (a samurai house's 1828 contract, 3 ryo 2 bu), a rice-cooking manservant 2.3-2.6, a merchant clerk 2.6-4.7 by
seniority (Mitsui, 160-330 monme), a shop manager up to ~45. A scribe by the day, a guard and a trained cook are unrecorded.
**Household service by rank** (diagram 0361-0364, 2026-12-15; ryo converted through the laborer's day, 12.5 sen):
- a samurai house's manservant (chugen or komono, who also carries the sandals and leads the horse): **1.6-2.9 koku**
  with food and lodging (`wage-manservant`); a maid (gejo) **1.6-2.5** (`wage-maid`); a town house's upper maid
  **1.65-2.1** (`wage-maid-upper`); a townsman's woman servant ~0.8. Women got a little less than men by law (Tsuyama).
- a bannerman's steward (yonin, Ikeda, 3,000 koku): 19-25 koku of RICE and rations, ~2% of the house's tax rice.
- the shape above that: a great lord's inner quarters (Fukui, 1869) ran from the lowest drudge (1x) through attendant
  (1.6x), third-room (2.5x), scribe (3.3x), lady-in-waiting (5.7x) to the elder (11.7x), with allowances.
- SILENT, so still estimated wherever needed: the sandal-bearer, the groom and the wakato apart from the chugen (one man
  often did all three); the reception roles; a merchant head clerk's own pay; tips; raises with years.
- Besides the coin: clothes (a coat at New Year, two pieces a year); a placement house takes an eighth.
- The `lead:` Kanazawa menial row (0.7-1 koku) is 2-4x below 0361 and is not used: the household-service rows are.
- Narrowed by diagram's follow-up (2026-12-22): the manservant and maid wages are ATTESTED ONLY FOR a few cases each,
  and Tsuyama's 1843 figures are a legal limit, not what a house paid. A wet-nurse in Kyoto or Osaka ~2,400-2,600 sen a
  year with clothes (`wage-wet-nurse-year`); the shogun's own women from 4 koku, a ration and 2 ryo up to 12 koku, four
  rations and 40 ryo (`wage-palace-lady-year`), a palace scale. A banto's pay stays SILENT (the 6-9 ryo was a third
  clerk's; Mitsui's managers 1,800-3,240 monme are the nearest).
**Living in and out, brokers** (diagram 0380-0382, 0407-0408, 2026-12-22): the share living in is SILENT; servants
were ~10% of a castle town's townsmen about 1700 and 17.6% of Osaka's (1689), registers counting live-in servants only.
Living out was for senior clerks: Konoike's married senior clerk **~33 koku a year** (1732), an Edo pawnbroker's third
clerk **3.75-5.6 koku**. A day's food in cash **3-7 sen** (a meal ~25 mon to farm hands, 1829; `board-money-day`); fed
or unfed pay for one post only at Fuzhou 1865, ~3 dollars a month apart. Hired through brokers (Edo 1842): an attendant
**13-29 sen a day**, a palanquin bearer **17-42**, by the year **3.9-7.5 koku** with rations; hired men were 95% of one
castle gate's guard and 35% of Kaga's 1827 train. A house's everyday share hired short-term: SILENT.
Calibration (2026-12-15): wage guesses now run ~2x low (n=9), mostly these servants, anchored on that lead. Price a
live-in place at 130-230 laborer days, keep on top.
**Trades by grade** (diagram 0365-0368, 2026-12-22): a village carpenter (Kiso 1861) **21-24 sen a day**, master and
journeyman alike (`wage-carpenter-journeyman-day`), the master's year from his trade ~8.4-9.4 koku with rice, his gain on
contracts besides; an apprentice put down at about a laborer's day and paid half (`wage-carpenter-apprentice-day`),
ten years to craftsman, a live-in apprentice's money SILENT. A great city's carpenter for hire ran far higher by one
Edo table, **41-53 sen** plus meal money (`wage-carpenter-edo-day`), against 0275's Edo 1.75-2x: sources disagree.
A writing-school teacher with ~50 pupils **2.5-3.75 koku a year** (`wage-terakoya-teacher`); a pupil's fees and gifts
**1.5-5.6 bu a year** (`terakoya-fee-year`). SILENT, so still estimated: a groom or cartwright for hire, a household
tutor, an embroiderer, a fletcher's day (domain arrow-makers had three man rations, ~5.4 koku of rice).
**Incomes by trade** (diagram 0424-0427, 0445, 2026-12-23; SILENTs provisional until its archive search runs): an
Edo vegetable peddler kept **400-580 mon a day** (17-24 sen by the building laborer, 50-73 by the merchant house's;
`peddler-day-kept`); his year, a small shop's year and Edo's peddler license fee are SILENT. Fishing: a village net
hand's shares **480-875 sen a year** as a side income (`fishing-net-hand-share-year`), a hired herring hand **~4,100 sen**
for six months with food; a household living by fishing alone SILENT. Sailors: a coaster's hand **~1-2 koku a year**,
food aboard, captain ~3.6 (`wage-sailor-coaster-year`), the crew's cargo cut often worth more than the wage. Mines: a
hewer **19-41 sen a day** (Sado's ~6), a pit helper **7-18**, a hewer's year **3.1-6.5 koku** (`wage-miner-hewer-year`), a
coal miner 10-24. A woodcutter **12-24 sen a day** with food; a sawyer about a carpenter. An ironworks' charcoal burner
~11 koku a year in pay and rice (likely a household's keep); a free burner SILENT. Women: silk reeling **7-10 sen a day**
for the house; a hired farm day 29-100% of a man's (Osaka 60-67%); cotton spinning and weaving for pay SILENT in Japan
(Qing estimates 2-7 sen, comparative). The canon puts miners and charcoal burners among the hinin laborers and gives no
wage for any of these trades. Calibration: the peddler's day ran low up to 4x by the merchant reading; the miner's year
was about right, a little low at the top.
**Rules**: skilled >= unskilled. Every craft good's price >= its labor share. A hewer >= a pit helper; a hewer's year
>= a laborer's year.

## Lodging

**Q2. An inn night, room and board, and stabling a horse.**
- Imperial Road inn, supper and breakfast: **8-20 sen** (diagram 0259: a Tokaido *hatago* 120-200 mon, about one
  laborer-day). Cheap lodging, floor space only, bring your own rice and pay for firewood: **2-5 sen** (a *kichin-yado*,
  ~50 mon or less, a fifth of a hatago). Waystations host officials on business, not paying travelers.
- County town: **8-13 sen** (Tsu, 1790: 130 mon). Provincial or capital city: **9-17 sen** (Morisada, 1837-53: Edo ~248 mon with two meals, Kyoto's lesser inns
  200-250 mon, first-class 3 monme 5 bu; diagram 0259), more at a great house's inn by the castle.
- **Mon in sen**: the research quotes mon; convert through the laborer's day (132-200 mon, Kazusa 1842 and Edo), so
  **1 sen is 10-15 mon**. Cross-checked by diagram 0277: on the Osaka market a monme of silver fetched 105-110 mon
  (1787-1854; ~95 in the later 1850s; the law's rate was ~67 from 1700), so Kazusa's 132-mon day is ~1.26 monme, beside
  Kyoto's 0.92-1.08 monme laborer's day. Silver monme convert through the same day (~12 sen a monme in 1851). Edo's own market (Oishi, 1781-1842; diagram 0277) ran ~5,900-6,900 mon a ryo, beside Osaka's.
- Stabling a horse: **12-20 sen** a night - its hay alone is ~10 sen (20 lb at 1 koku a ton), so a horse costs about as
  much to keep as a laborer earns. That is historically right, and why horses mark wealth.

**Recipe**: rice and food at local prices, plus the innkeeper's labor and rent. **Rules**: an inn >= the rice in its
meals and >= cheap lodging; a city inn >= a road inn; stabling >= the horse's feed.

## Transport

**Q6. Hiring a horse, cart and driver for a few days**: **35-55 sen a day** (driver 13-20, feed 10-15, wear and the
owner's profit), and you pay the driver's days home as well. A three-day trip is about 2-3 bu with the return. A
day hire is SILENT (0260). Post stations charged per stage: a pack horse ~27-30 mon a ri in 1665, ~67 with the 1820s
surcharges (**about 4-7 sen a ri**), a porter ~13 mon (**about 1 sen**); private fares ran about twice the official.
**Freight** (goods, not a traveler's hire) ran well under those fares: a tax-rice pack horse beyond 5 ri paid 24 mon a ri
for two bales (0281), and a Qing pack mule comes to ~2 sen a horse-load a ri (Cheng, 0280): **about 1.3-2.4 sen a
horse-load (~120 kg) a ri**. Per 100 kg over 100 km (Cheng, late 1600s): river ~4-5 sen, cart ~17, pack mule ~46, porter
~345; water ran about a tenth of pack carriage. Cheap heavy goods stay home (the Han rule: firewood is not sold beyond
100 li, grain not beyond 1,000; 0281); a costly light good goes far, carriage adding a third (Wuyi tea to Canton, 0283)
and the price 2.5-4x at the far end (brick tea at Lhasa, 0282).
**Horses** (diagram 0369-0372, 2026-12-22): the canon's market value **about 2 koku**, varying wildly
(`horse-market-value`); no ordinary Japanese horse's price was found to test it, and a breeding district's colt ran
~1-2 koku. A samurai's ordinary riding horse **~7.6 koku** (Hagi 1843, 10 ryo; `horse-riding-samurai`); a fine horse
bought at the breeding district for a great lord **4-9 koku**, far more at a town auction (`horse-fine-breeding`). A
year's keep with bought grain and stabling **5-9 koku** (canon ~8; `horse-keep-year`), little with one's own pasture.
A healthy ox **~3.6 koku** (`ox-healthy`). SILENT: farm horse, packhorse, a year's keep in Japan, years worked, an old
horse's price (sick oxen fetched 5-18% of a healthy one). Calibration: the warhorse guess (15-50 koku) ran 2-6.5x high.
**Carriers, letters and ferries** (diagram 0383-0386, 0409-0410, 0418-0419, 2026-12-23; its SILENTs provisional until its
archive search runs): a city porter or day hand **6-18 sen a day** (Edo 1843, 140 mon); an errand runner **3-10 sen a
ri**. A street palanquin **11-45 sen a ri** (Edo ~350-370 mon a ri), a long day's ride (Hakone to Edo) **2-6 bu**; a
mansion's bearer kept by the year **4-8 koku** with rice; buying a palanquin **1.25-4 koku**. An ordinary letter between
great cities **1-10 sen** (8-9 days in the 1700s, 15-16 by the 1860s), a fast one in a shared bag **~1 bu**, a courier
for one letter in four to seven days **0.6-3 koku**; a letter within the city **1-12 sen**. A great unbridged river on a
carrier's shoulders **4-11 sen**, on a platform **22-63**; a short sea passage **3-8**; city ferries 1-3 mon. A ferry
boatman's year ~5-7 koku with food. SILENT: a private porter's year, a street palanquin's price, a boat and boatman by
the day. Calibration: palanquin and ferry guesses ran 2-6x low; letters and porters about right.
**Recipe**: driver's wage + the animal's keep + wear + return trip. **Rule**: >= driver's wage + horse feed.
**No springs** (GM 2026-12-22): Rokugan's carts and carriages have no spring suspension. Use only figures from
unsprung vehicles (Japanese and Chinese carts, ox-carts, early European wagons) for cart speed, loads, comfort and
passenger travel. Sprung coaches and stagecoaches (Europe from the late 1600s, Regency England's equipage) are
comparative at most: a passenger rode in a palanquin or on a horse, and a cart was for goods.

**Pilgrimage** (diagram 0531, 0532, 0539-0543, 2026-12-24; Edo's bands span its two wages). **A day on the road** at
inns with supper and breakfast 16-69 sen (Edo-area pilgrims 373-526 mon, 1831-1855; a rich party 715); the cheap way, a
bare bed and rice bought apart, 4-13 a night. **The Ise round** from near Edo with its detours ran 57-86 days and
1,500-6,760 sen (a farmer's own total, 35,771 mon, 1845); a month without them is SILENT. Fuji and home, 13 days,
325-1,005. **At Ise** a guide's house took about 2 bu a head for three nights (135-417), a small sacred dance 12 monme
(54-167), a great one ten times that and a grand one a whole club's 100 ryo; charms 1-8 sen. **Clubs**: a due of 4-91 sen
a year, the traveler chosen by lot from 6-30 members and given 2 bu to 1 ryo 3 bu; parting gifts paid about a third.
**Tolls**: some domain barriers charged travelers 10-200 mon in history, but the setting outlaws tolls on the Imperial
roads (budgets.md), so none is priced. Calibration: the day (E0415) fits by the building wage; the month (E0416, 1,000-2,500)
fits the 57-86-day rounds by the building wage only; the guide's house (E0417) fits; club dues (E0418, 10-50) hold
Nagano and Nara, Okusawa and Owari above.

## Arrows

**Q1. A good arrow; a hundred; retrieving them.** An ordinary war arrow with a forged iron head: **5-12 sen**; a fine
samurai arrow (selected bamboo, crane or eagle feathers, lacquer): **17-52 sen**; **a hundred war arrows: 7-12 bu**,
55-90 laborer-days - about 8-13% of a Rank 3 samurai's 9-koku stipend (diagram 0263: Qing official prices, 1650-1736;
Japan's are SILENT). Each arrow is half a laborer's day or more: worth picking up after a fight when it is safe, not
worth risking anything for. No source says arrows or heads were gathered after battle; the Qing made every arrow bear
its owner's name and charged soldiers for arms lost outside battle.
**Recipe** (weapons): material + skilled labor-days + the smith's iron; samurai-grade goods add status premium.
**Feathers are a main cost**: the 1727 ruling priced war arrows by their fletching (eagle 8 taels the hundred, goose 5).
**Rule**: fine >= ordinary.
Adjusted 2026-10-19: arrows priced at about half to one laborer-day each, with feathers as a main input, because
calibration showed weapons guesses running 1.56x low (n=3, diagram 0263).

**Q. A nice bow; a nice bowstring** (GM 2026-12-07). An ordinary war bow (laminated bamboo and wood): **1-1.6 bu**,
8-13 laborer-days (`bow-war`, extrapolated: diagram 0360, a 1615 lot of bows with their arrows at 8.6 laborer-days a bow,
and Beijing's 1736 list at 12.8); a fine bow from a named bowyer: **1-2.5 koku**, 80-200 laborer-days (still estimated:
SILENT in Japan and China; China's large-horn bows cost twice the small), so a samurai pays it in gold and it marks them as
someone who spends on their archery. An ordinary hemp bowstring: **4-10 sen**; a fine one: **15-40 sen**, about a fine
arrow, still estimated (SILENT). Estimates E0242-E0245: a bowyer's skilled days plus seasoned bamboo, glue, binding and
lacquer; the string is the consumable, the bow lasts years. Adjusted 2026-12-15: the ordinary bow from 3-8 bu, and its
rule from eight skilled days to three, because the whole Qing bow with its materials was 6.2 craftsman days.
**Rules**: fine >= ordinary, for both; a bow >= its string.

## Swords and armor

Diagram 0373-0376 (2026-12-22), laborer-days at 12.5 sen. A plain mounted katana **5.5-10 bu, about a ryo**
(`sword-katana-plain`); a plain mounted wakizashi **~5 bu** (`sword-wakizashi-plain`), well under the 2017 working figure
of 1.5 koku, which no ordinary samurai's wakizashi price settles. A new blade by a named smith **1.6-7 koku** before
mountings (`sword-named-smith-new`); an old famous-school blade **11-36 koku** (`sword-old-famous`). Polishing **1.25-2.25
bu**; scabbard and hilt **0.5-2.3 bu**; guard maker and smith-days SILENT. Fine armor made to order **39-134 koku**, a
quote and a boast, not sales (`armor-fine`); an ordinary suit and Edo munitions armor SILENT, Qing soldiers' armor
**3.6-4.4 bu** (`armor-soldier-qing`, comparative). Second-hand: under half the cost in one forced sale (Katsu Kokichi,
1843); a pawn loan SILENT (1622 pledges: a third of the appraisal to the pawnbroker). Calibration: sword guesses ran
2-6x high, the fine sword far higher.
**Rules**: katana >= wakizashi; a named smith's blade >= a plain katana.

**Martial training and sword care** (diagram 0553, 0554, 0564, 0565, 2026-12-24; Edo's two days, 12.5 sen each). A city
hall's entrance gift **37-112 sen** (2 shu, 1820s Edo; `dojo-entry-city`), a famous master's **137-437** (`dojo-entry-famous`),
a domain school about **a day** (`dojo-entry-domain`). No monthly tuition anywhere: **seasonal gifts, 75-450 a year**
(`dojo-gifts-year`). Licenses: a hall's four grades **562-2,437** paid one by one (`dojo-license-grades`), a domain's
full transmission **575-1,800** by rank (`dojo-license-full-domain`), the scroll and box **37-125**; a gunnery license
**1,187-3,875** (1809). A polish **100-150** at an Edo shop (`sword-polish-edo-shop`), a small wakizashi 35-73; a
lacquered scabbard **88-212**, a pair of hilts wrapped **45-75**; a fine guard **1,355-7,180** (1860s); cheap swords sold
complete at Edo 1860, katana **203-1,690**, wakizashi 115-359. Armor: relacing and relacquering SILENT; a lord's repair
gift 20 ryo (`armor-repair-lord-gift`); repairs every **5-10 years** (`armor-repair-interval`). A pair's refit
(hilt fittings, cord, wrapping, guard rims) **187-575** (Edo 1828, `sword-refit-pair-edo-1828`). Calibration: entry fits; a month's tuition NOT ATTESTED as a fee (gifts, ~6-38 a month spread); the
full license guessed 2,000-10,000 starts where most of the history ends (562-2,437); a polish fits its lower half.
**Rules**: a famous hall >= a city hall; full transmission >= its scroll; a cheap katana >= a cheap wakizashi.

## Posters

**Q3. Wanted posters.** A large sheet of ordinary paper: **1-3 sen**; a poster with ink and paste, written by the PCs:
**2-4 sen**; a set of ten, **2-4 zeni** (a sheet of Qing placard paper was 0.01 tael, ~1-2 sen, diagram 0264; Edo paper
SILENT). Ink is a stick that lasts months. **Paper or a board?** Edo official notices were wooden plaques (cypress, plum
or similar) written in ink with title, text, date and issuing authority, put up by the shogunate or by the lord; re-inking
needed permission (diagram 0190). Paper notices pasted up are attested at one 1857 lost-child pillar, set up with the
town magistrate's leave. A magistrate's wanted notice would be a plaque; PCs pasting paper would need leave. What was
posted on a village board, and whether anyone but the lord could post: SILENT.
**Recipe** (paper and writing): paper by sheet and quality; labor of a calligrapher if hired (a skilled day writes many).
**Rule**: a poster >= its paper.

## Writing and printing

Diagram 0555, 0556, 0558-0560, 0563, 0571 (2026-12-24; Edo's two days, 12.5 sen each). Brushes **1-8 sen a pair**
(`brush-writing-pair`), an ink stick **3-13** (`ink-stick-ordinary`), a plain inkstone **~19** (`inkstone-plain`); China's
best ink ten days or more (comparative). A wooden name seal **8-25** (`seal-wood-name`), horn **14-56**, a business seal
**19-65**; stone and ivory SILENT in Japan (China 4-11 days, comparative). A woodblock leaf carved **44-94**
(`woodblock-leaf-carve`), its fair copy **16-19**; a thirty-leaf book's blocks **2,060-3,370** (`woodblock-blocks-30-leaves`);
a copy printed and bound **4-13** (`book-print-copy-30-leaves`). A copyist **1-8 a thousand characters** (`copy-1000-characters`;
a Chinese city 38-50, comparative), a volume **25-69** paper extra (Edo 1831); **1,300-2,300 characters a day** (927).
Calibration: ink, brush and seal stand; the blocks' low end stands (Edo 1730s ~2,600-3,100); copying stands between the cases.
**Rules**: thirty leaves' blocks >= thirty carved leaves; a volume copied >= a thousand characters.

## Apples

**Q4. Apples in season from a cart**: **2-6 sen for three** (about 1-2 sen an apple). No Japanese apple price survives
(diagram 0272); a persimmon cost 6 mon in Kanto villages (~0.5 sen, so two for a sen), and the Qing court paid nearly
four times as much for an apple as for a persimmon. Dearer out of season or in a capital. Japan's native apples were
small and scarce; persimmons, pears and citrus were the common fruit.
**Street food and fruit** (diagram 0377-0379, 2026-12-22; Edo 1837-53, nearly all Morisada): night-stand soba
**16 mon** in all three cities, 24-32 with something added (**1-2 sen**); eel on a skewer 16 mon in Edo, 6 in the west;
buns, dango, taro or tofu skewers **4 mon** each (**five for a sen**); sushi ~4 mon, finer ~8; a cheap eating-house meal
(tea over rice) **36-72 mon, 2-3 sen**, over twice a bowl of rice. A pear 8 mon (Edo 1860, **three for a sen**). A fixed
market stall **6-13 sen a day**; an Edo vegetable peddler kept **17-24 sen** a day. Edo mon go through the building
laborer's 300 mon a day; the merchant house's laborer would read every one about three times dearer. SILENT: a rice
ball alone, other fish skewers, a food stall's takings or bowls a night, town persimmons, mandarins.
**Recipe** (food): staple rice at ~1 sen a meal is the anchor; fresh produce in season is cheap, prepared food adds
labor; anything carried far or out of season costs more.

## Offerings

**Q5. Otsuki's salt bag** (undyed hemp, lined with shrine paper, filled with salt): **3-5 sen** - a cup of salt 1
(0.5-0.9 sen at inland prices, 4-7 sen a sho; diagram 0273; the Imperial salt monopoly keeps salt above its cost), a small hemp bag 1-2, a sheet of shrine paper about 1, often
given rather than sold (no price for hemp by the *tan* or for one amulet survives, diagram 0274: an Ise priest's 1813 round
took ~0.02 ryo a household for the talisman, the calendar and gifts together). He is out about a third of a laborer's day per bag: nothing to a monk with a temple behind him
for one, real money if he hands out dozens.
**Recipe** (religious goods): materials and labor, plus a donation that is customary rather than priced.
**Rule**: the bag >= its salt, bag and paper.

## Funerals and the dead

Diagram 0387-0390 and 0416 (2026-12-22; its SILENTs are provisional until its archive search runs), laborer-days at
12.5 sen. A townsman's funeral **~4 koku** (a scholar's house, Osaka 1785, item by item: mourning clothes 23%, coffin
18%, hired men 13%, temple 11%; `funeral-townsman`); a rich merchant's with the later rites **~22 koku** (Edo 1765,
second hand); a modest samurai house's **3-11 koku**, about a quarter of a year's income, with mourners' gifts meeting
a fifth to three quarters (`funeral-samurai-modest`). A poor household's whole funeral SILENT; the temple's fee at the
plainest **25-38 sen**. A coffin **~6 bu**; a temple grave plot **1.6-9.4 bu**; digging **~1-2 bu**; a wooden marker
**5 sen**; a cut gravestone SILENT. Posthumous names: plain **40-440 sen**, a lay title **0.8-1.3 koku**, a cloister
title **2.25-4.1 koku**, rising with the house's standing. An anniversary offering **12-225 sen** and rice, by standing;
a village household's yearly temple dues **6-76 sen**. A mourner's gift ~200 mon (`funeral-mourner-gift`).
**Canon**: cremation is Rokugan's funeral custom (`RokuganHistory.md`); in Japan it was regional, and the Osaka house
buried its dead, so a Rokugani funeral swaps digging and lime for the cremator (an outcast trade, `l7r.md`).
**Rules**: cloister title >= lay title >= plain name; a funeral >= its coffin.

## Weddings, rites and prayers

Diagram 0391-0394, 0417 and 0428 (2026-12-23; its SILENTs are provisional until its archive search runs), laborer-days
at 12.5 sen. A rich farmer's wedding **3.4-8.9 koku** (Kofu 1829, ~10 ryo); a great merchant house's **87-325 koku**
(clothes half of it); a poor commoner's or a domain samurai's whole wedding SILENT, and no fee to marry anywhere. A
go-between **1.6 bu to 5.75 koku**; a commoner's betrothal gift **1.4-4.1 bu** by custom (~2 bu, rich or poor); a
bannerman's **0.65-2 koku**. A bannerman's daughter's dowry **7.9-25 koku** (30 ryo usual); commoners rarely gave money
with a bride (held a disgrace), but an upper farmer's bride-clothes took **7.5-13 koku**, 12-16% of the farm's cash
income. Qing bride-price **1.5-2.75 koku** (comparative; the Moto pay dowry for a wife). A household prayer **3-9 sen**;
a great rain prayer for ten villages **~5.9 koku**; a shrine talisman **~1 sen**, the offering to a talisman-bearer at
the door **3-25 sen**; a street diviner **1-3 sen**, a noted one **16-100**; a fox-spirit swindler took ~12 sen a
client. A lord's child's first shrine visit ~50 sen. The midwife's fee is diagram#38's.
**Rules**: dowry >= betrothal gift; great merchant's wedding >= rich farmer's; noted diviner >= street diviner.

**Diviners, go-betweens and brokers** (diagram 0550-0552, 2026-12-24; Edo's bands span its two wages). A street reading in
Edo 24-100 mon (hearsay and a play, 1850s), 1-13 sen; two noted diviners 1-2 shu a reading. A diviner choosing a
building's days and direction got a gift of about 40 sen (Kyoto 1835, one case); for a wedding or a move SILENT.
Geomancy in Japan is SILENT in money; a first-class Chinese master took 350-870 sen a visit to the hills (1885). A
go-between's **tenth of the dowry** is custom and story, never seen paid; single matches 3-8 ryo, a bannerman's dried
bonito. An Edo broker took two charges from the servant: **placing 3-4%** of the year's wage, and a **seal fee** for surety
a twelfth to a seventh; masters paid small fixed sums (4-26 sen). Calibration: the reading (E0443) and the day for a
building (E0444) fit; the dowry share (E0445) holds its middle; the broker's 5-15% (E0446) fits the seal fee, not placing.

## Rentals

**Q7. A remote riverside warehouse, empty, off season, for a week**: **10-30 sen** (a storehouse worth 10-30 koku
letting at 3-6% a year; remote and off season, the low end; a short let carries a premium. Storehouses were let in
Edo, rate SILENT).
**Q12. Renting in a domain capital** (research requested: Edo row-house rents, townhouse and estate rents):
- One room in a tenement: **20-60 sen a month** (Edo back tenements 300-600 mon a month, diagram 0265, from a popular
  page; the GM notes give 2 bu per tenant for really poor housing).
- A small standalone house: **1-2 bu a month** (an Edo carpenter's household paid 10 monme a month, ~1.2-1.4 bu).
- A modest city estate, walled, several rooms and a garden: **4-17 bu a month** (5-20 koku a year).
- Household staff separately, see Wages: a manservant or maid ~1.6-2.9 koku a year plus board (`wage-manservant`, `wage-maid`; the Kanazawa 0.7-1 koku lead is not used).
**Recipe** (land and buildings): rent is **3-6% of a property's value a year** (Edo lots, 0265; Mitsui ~4.8% gross,
~2.4% net of the rebuilding fund). Adjusted 2026-10-19 from 8-12%, because 0265 attests 3-6%; sale price against rent against yield
(diagram#1 Q1). **Rules**: estate >= small house >= room.

## Clothing

**Q8. Ten plain kimono for low-to-mid ranking samurai**, simply dyed in clan colors, no mon or embroidery:
- Cotton, the cloth alone: **65-145 sen a kimono** - one *tan* (~36 cm by ~10 m) cost 4-9 monme of silver in Ako,
  1781-90, 5-11 laborer-days (diagram 0261). Dyed and sewn: **80-190 sen** (revised 2026-12-23 by Sakai's dyeing and sewing, 0485; it was 110-290). **Ten: 0.8-1.9 koku.** (The first answer,
  3.5-4.5 koku, used Bassino and Ma's Osaka 1840s cloth price, 2-5x Ako's.)
- Plain silk, as a mid-rank samurai would wear: **4.5-10.5 bu each; ten: 4.5-10.5 koku.** Silk ran ~3-7x cotton; the
  one Japanese price is from fiction (habutae 45 monme a tan, 1692).
- Against a Rank 3 stipend of 9 koku, ten cotton kimono are one to two and a half months of it: clothing is expensive, as the GM
  remembers. Most commoners and poor samurai bought used clothes (below).

**Q9. Silk sheets**: **0.85-2 koku a set** (about two kimono lengths of silk). Worth a thief's trouble and a magistrate's
attention.
**Recipe** (cloth and clothing): fiber -> cloth by the *tan* -> dyeing -> sewing. Silk is several times cotton; hemp
below cotton. **Rules**: a kimono >= its cloth (the GM's example); silk >= cotton; sheets >= their silk.

**Which cotton** (GM 2026-11-09): Rokugan's cotton is the Asian kind only (*Gossypium arboreum* and *G. herbaceum*), not
the American species (*G. hirsutum*, upland, and *G. barbadense*). These are different species, and only the American
ones came with the Columbian exchange, so cotton is not treated like tomatoes or potatoes, whose place in Rokugan follows
how far East Asia adopted them. Asian cotton was grown in India by about 2500 BCE, was common in the lower Yangzi by
1285 and was grown in Japan by about 1500 ([diagram 0321](https://github.com/EliAndrewC/diagram/blob/main/research/questions/0321-which-cottons-grew-in-asia-before-1492-and-when-did-the-american-kinds-come.html)).
The cotton prices above are already Asian cotton: Ako 1781-90 and Osaka in the 1840s, before Japan's ports opened in
1859, with no American cotton recorded as planted in Japan in the period. They assume cotton is a settled local crop; a
cold region that buys it in pays more, or wears more hemp and used clothes ([diagram 0318](https://github.com/EliAndrewC/diagram/blob/main/research/questions/0318-when-did-cotton-become-ordinary-clothing-in-japan.html)).

**Clothing care and used clothes** (diagram 0476, 0477, 0483, 0485-0487, 0489, 2026-12-23; SILENTs provisional).
Sewing was cheap against the cloth: at Sakai in 1842 a plain robe from the customer's cloth was **5-8 sen** (0.4-0.6
of a laborer's day), a hakama 8-25, a kamishimo 14-45; a garment-sewer earned 14-41 sen a day at Edo, less than a
carpenter. **Mending has no price in Japan** (no trade mending a customer's clothes was found; a hem, a lining or a
collar is SILENT in both countries); in China poor women mended in the street, a tear 5-8 sen in a story of 1849 - so
a Rokugani mend is the household's own work or a few sen to such a woman, and either is the GM's to set. Arai-hari (taken
apart, washed, stretched and resewn) **9-13 sen** a robe; washing one length 4; re-dyeing a faded robe plain 11-34; dyeing
a length blue 8-35 (light to dark). A used cotton robe **86-124 sen**, about half of new (43-72%); the poorest rank in
Suo's villages, ~80% of inhabitants, wore only bought used clothes; a dealer kept 5-18% before costs. Calibration:
sewing and mending guessed several times high (E0390, E0391), arai-hari about right, re-dyeing a little high, the used
share a little low.

## Eating out

Diagram 0526, 0527, 0535-0538 (2026-12-24; not-founds provisional; Edo's bands span its two wages). **A bowl of soba** was
16 mon from the 1770s to the 1850s, 1-2 sen. **A set meal** at an eating house (rice, soup, a side, pickles) about 100 mon,
4-13 sen. **An ordinary restaurant** in Edo 5-8 monme a head, 23-111 sen, with tea and sweets, dishes to drink by, rice,
a bath and leftovers boxed (sake perhaps not in it); Kyoto and Osaka dearer, 59-209 in a party. **A fine restaurant**
about 10 monme a head, 45-209 sen. **A geisha** 1 bu a sitting of about two hours, 68-209 sen, and a tip of as much again;
no bill shows a banquet's cost a guest, which diagram reckons at 135-650 sen. Calibration: soba (E0410) and the fine
meal (E0413) fit; the set meal (E0411) fits only by Mitsui's wage; the ordinary restaurant (E0412, 8-25) ran low, a day or
two being the cheapest riverside house's price; the banquet (E0414, 200-1,000) is supported in its lower half.

## Drink

**Q10. Sake.** Ordinary sake from a brewer or shop: **1-3 sen a cup** (one *go*, 180 ml; diagram 0262: Kazusa 1842,
100 mon a sho of local sake against a man's day of 132 mon); in a tavern, warmed: **2-4 sen** (Edo 8-24 mon, a soba shop
40); a flask of two or three cups, **5-10 sen**; good sake 2-3x. A night for six with snacks, ~15-20 cups: **4-8
zeni**. The tavern markup is ~1.5-2x, not a modern bar's 4-5x, because labor and rent are cheap (Japan's markup is
SILENT; Qing bought wine ran ~2x home-brew).
**Recipe**: retail price + the tavern's labor, warming and rent. **Rules**: tavern >= retail; an evening >= its cups.

## Entertainment

**Q11. Seeing a play, and other entertainers.** First answers by venue:
- Peasants, street or temple-front performers: watch free, **a sen or a handful of rice** in the hat. Temple-fair
  performances were often fund-raising for the temple (*kanjin*).
- County township: a festival play was mostly the village's own young men, at the shrine festival, a rain prayer or Bon;
  a bought-in local troupe cost **~1.7-3.3 koku** for three days (a Kaifeng village troupe; 0266), free to watch. A big
  troupe for a market town's festival took far more (Hamanoichi, 1690-1737: tens of koku a run, 43 players).
- Provincial or capital playhouse: one act from the back **1-2 sen**, a pit place **9-13 sen** (about a laborer's day),
  a box **5-7 zeni** a head, about 5-12 zeni with the teahouse's food (Edo kabuki 1801-04: 16 mon, 132 mon, 25-35 monme a
  box of seven; diagram 0266). Sumo was priced like the theater. A private performance for a lord: koku.
- Troupes: in Tokugawa Japan, kabuki and noh troupes were actors and their own musicians; jugglers, acrobats,
  storytellers and performing animals were separate street acts, gathered in variety shows at temple fairs. The mixed
  traveling troupe is an L5R convention as much as a historical one (research requested). The "pass the hat before the
  ending" story about Shakespeare-era players is NOT ATTESTED (diagram 0267, comparative): money was taken at the door, even while the play went on (Norwich 1583), a penny to stand, another to sit, a third for a cushion (Platter 1599); what went round mid-play was food and drink for sale.
- Other entertainers: street acts (jugglers, acrobats, storytellers, performing monkeys) are paid like street plays,
  a sen or less a head into the hat; a musician hired for a party or a banquet, **1-3 zeni** for an evening plus food;
  a well-known performer for a lord's banquet, bu to koku.
**Recipe**: who pays (the audience, a patron, a temple, the village) decides the price more than the act does. Price a
seat in laborer-days: one act ~0.1, the pit ~1, a box ~4-5 a head. Troupes were actors with their own or the theater's
musicians (kabuki troupes ~43 players, puppet troupes ~26); acrobats formed their own troupes.
Adjusted 2026-10-25: a performer's pay scales with the house's takings, and those with its city: Edo's stars took
700-1,000 ryo (diagram 0308), so a domain capital of ~12,000 pays its star about a hundredth of that, ~8-11 koku, not a
flat guess; touring troupes were hired by the visit (Shima, 18-20 players, ~2-4 ryo with board). Because calibration
showed entertainment's typical miss at 3.23x (n=6): the star actor had been guessed at 20-100 koku without a scale.
Adjusted 2026-10-19: city seats priced against the laborer's day, because calibration showed entertainment guesses
running 1.98x high (n=5, typical miss 3.2x; diagram 0266) - the first answers priced the theater as a samurai luxury.
**Rules**: box >= pit >= standing.

**Gambling and the pleasure trade** (diagram 0529, 0530, 0546, 0547, 2026-12-24; Edo's bands span its two wages). A
commoner's throw at dice was 1-26 sen (Edo 100-200 mon, Kyoto's rigged games 10-50); a house's cut on record once in
Japan, **2%** at cards (China 5-10%), with a lender's 3-4% beside it. **The pleasure trade is outlawed in Rokugan** (by
Imperial decree, honored more in breach than observance), so the licensed quarters' figures are **comparative history**,
off the price sheets: an evening at the middle ranks 135-510 sen by the lists (no bill survives); a post-town woman
21-65; a buy-out 40-500 ryo in Edo, 25-27 in a post town; a family's advance 1,750-5,875 sen for each year of a
daughter's term, the term stretched by debts. What an outlawed house adds for the risk is the setting's to choose.
Calibration: the stake (E0424) fits; the cut (E0425, 5-10%) is China's, Japan's 2%; the evening (E0426) sits on its
floor; the buy-out (E0427) holds the post town, below the Yoshiwara; the indenture (E0428, 1,500-6,000 for ten years) is
low by about tenfold, a year's advance being 140-470 days.

**Arts and learning** (diagram 0548, 0549, 0561, 0562, 2026-12-24; Edo's bands span its two wages). **No month's fee**
for any art is on record: pupils gave thanks-money at the festivals, a shamisen pupil up to about 1 bu (68-209 sen) each
time, and 1-3 sen a month for strings; tea, flowers and poetry lessons are SILENT. **Licenses**: a flower school's
first certificate 2 bu (313 sen, 1708); courtly kickball 1.5 ryo to enter (1,088) up to 6 ryo (4,325) for a commoner;
tea's grades unpriced; the head's share SILENT. **Commissions**: a famous painter's single picture about 2 bu, 135-417
sen; a lesser painter's large screen 2 shu, 34-104; a known scholar's sheet of calligraphy about 90. **Mounting** a
scroll 34-104 sen in paper, 47-146 in silk; papering a two-panel screen 90-278. Calibration: tea lessons (E0434) SILENT,
the shamisen's 0.9-7 days a month holding the guess; the flower certificate fits E0435, kickball's entry twice its top;
E0436's 500-5,000 for a known local painter runs high, even famous painters' single pictures sitting below its floor;
mounting (E0437) fits in paper, silk runs above.

## Construction

**Shrines** (the shrine builder, feature 216; Shizu's memorial hermitage for Shoda, 2026-10-18). The builder prices at
1 ryo = 1 koku from Tama-district village ledgers (AIJ paper No. 420), which agrees with this skill's wages: a
craftsman at ~1 koku per 30-40 days is 25-33 sen a day, inside the skilled range, and carpenters at 2.6-4.7x the
unskilled wage (diagram 0250). Its first, hand-set prices (E0035-E0051) were withdrawn - they were not this
model's - and the whole catalog was re-estimated with this recipe on 2026-10-18 (`shrine catalog ...` estimates; the
builder's prices are the midpoints of the ledger's `shrine/...` synthesis rows that began as those estimates, enforced by a test; research moves the rows, never the estimates). Shizu's design: 60 koku before, ~25 after (foot trail), ~30 once diagram 0255 re-priced the sanctuary, ~31 once 0269 raised the site line (2026-10-19).
Research: [diagram#6](https://github.com/EliAndrewC/diagram/issues/6) (her lines, priority),
[#7](https://github.com/EliAndrewC/diagram/issues/7) (the rest). A LOAD of porterage is ~400 kg, ten porter trips.
**Recipe**: craftsman-days x the skilled day + materials + workers' rice + rites, scaled from the nearest ledger;
roof work scales with roof AREA (the square of the bay), not the bay's width; stone and earth add porter loads at the
remoteness rate. **Check every line in labor-days**: a line that buys more craftsman-days than the work could take is
too high, whatever its ledger ancestry. Diagram 0255 (2026-10-19) settled the
small sanctuary: a new 6-shaku decorated one cost over 30 ryo in 1841 (~2,000 laborer-days), so a 4.2-shaku plain one is
12.7-18.2 koku (~300-770 craftsman-days), up from the first estimate's 4.9-16.2; the other forms moved in proportion.
0256-0258 found no price for the bark roof, tannin, wooden torii, stone posts, stepping stones, mound, the monk's
dedication, the ground rite or the furnishings, so those stay as estimated. A parent shrine's installation fee
(Fushimi Inari, 0258) is not a monk's dedication. Diagram 0268-0271 (2026-10-19): a pair of stone lanterns 4 ryo 3 bu
(~4 koku), a village worship hall 11 ryo 2 bu to its carpenter (scaled like the sanctuary, ~5.85 for the pavilion),
relief panels 3 ryo each, base stones at least ~2 ryo 2 bu for a 6-shaku sanctuary (the site line now 1.5-2.6). A ryo is
~0.85 koku through the laborer's day (60 monme, 0.92 monme a day). Every other form, finish, metal furnishing and rite:
SILENT.
Diagram#10 (feature 408, 2026-10-21) asked the 48 small lines: Japan is SILENT or has only a nearest figure for all
but the swept path (a 1704 road-sweeping crew, 7 laborer-days as reckoned, not paid, inside 39-160 sen), so no shrine price moved. A
woodcarver earned 3.6 monme a day, 1.4-2.4x a carpenter (row `wage-carver-day`, 45-80 sen). The Qing porter rates
(0278) bracket the trail's 10 porter-days a load, so porterage stands.

**Repairs and upkeep** (diagram 0441-0444, 0451, 0460, 2026-12-23; SILENTs provisional). Nearly every bill is an
official building, shrine or temple; a lord's town estate, a retainer's or a family's own house is SILENT, so price
estate work from these neighbors. Helper days come from each bill's own laborer, ~3x Mitsui's wage. Carpentry: the 1751
standard's **20 carpenter-days a tsubo** (6 more for the roof), a repair **28-35%** of building new (`repair-carpentry-tsubo`,
442-884 sen a tsubo in labor); a small gate's roof ~2,300 sen, a boathouse's general repair 12,000-14,600, a temple hall
after an earthquake ~24,000. Gardens: a tree gardener **25-44 sen a day**; a front garden remade with stones ~18,000; a great
garden's weeding ~7,000 a year; a great pond re-dug **18,000-21,000** (relining SILENT). Walls: a 2-ken granary wall rebuilt
**~450 sen a ken** (a courtyard wall SILENT, presumably less); plaster 15-58 sen a tsubo; a plasterer **17-19 sen** a day,
a third over a helper; tile roof relaid 83-125 sen a tsubo; thatch, bark or shingle by area SILENT. Upkeep: a tatami
re-covered **14-89 sen**, a shoji re-papered 4-12; an Edo rental lot spent ~13 ryo a year, a tenth of its income; shops
~2% of expenses; upkeep as a share of a building's value SILENT. The carpenter's coin day rose from ~3 monme (1657-1729)
to 4.2 (1790s) and 17.5 (1867), mostly debasement. Calibration: estate repair guesses ran low, the wall and pond far
low for large official work; the gardener ran low. **Rules**: gardener and plasterer >= laborer.

**Building materials** (diagram 0458, 0464, 0470-0472, 0484, 0512, 2026-12-23; SILENTs provisional). **Stone has no
price in Japan** - no block, slab or load, in any century (castle stone was a daimyo's duty); a mason earned 22-27 sen a
day, about two laborers' (Sakai 1842, Tottori 1649). China's offices priced stone by the 'squared zhang' (~880 kg), 2.7
taels for small blocks of good stone at Beijing (~15 craftsman's days); a paving slab is SILENT in both. **Brick**: Japan
used it only in two ironworks of the 1850s, so a Rokugani brick building is unusual; Qing allowed 0.6-3.5 taels a
thousand small bricks (188-788 sen, comparative). **Roof tiles**: a thousand pantiles in Edo 460-1,670 sen in quiet times,
up to 2.5x after a great fire; Osaka bulk 475-740. **Lime**: a bale 7-31 sen in Edo, 9 at a kiln; ready plaster 45-210 a
cask. **Timber**: a 5-sun cedar post 2 ken long 21-125 sen in Edo, 15-70 near the forest (no matched ratio); cypress
27-210; floating and shipping were a fifth to three fifths of the landed cost. Wherever the band spans Edo's two wages,
the low end is the tobi's and the high the Mitsui house's. Calibration: a mason's day, lime and roof tiles about right;
timber's band wider than guessed; stone and paving SILENT (E0366-E0368); bricks graded on China.

## Tools

**Q13. A set of chef's knives given to a peasant cook out of respect for the craft** (GM 2026-10-19). An ordinary
kitchen knife: **10-45 sen** (Edo's knife wholesalers, 1851: a vegetable knife, a deba or a low-grade blade 0.7-2.75
monme of silver, 8-33 sen, before a shop's margin; diagram 0276). A fine knife, the top grade, laminated and polished:
**1.7-3 bu** (top-grade thin-bladed and sashimi knives 14-19 monme wholesale, 170-230 sen). A set of three fine ones
(fish, vegetable, slicing): **5-9 bu**, 40-70 laborer-days - months of a cook's wages, so the cook could never have
bought it, and a samurai's gift at the scale of *consideration* (bu). An ordinary set: 0.3-1.4 bu. No price by a noted
maker (Sakai, Seki, Takefu, Tosa) survives.
**Recipe** (worked metal): smith-days at the skilled rate + iron and steel + grinding and polish; a maker's name adds a
premium. **Rules**: a knife >= half a skilled day; fine >= ordinary and >= two skilled days; a set >= its knives.
Adjusted 2026-10-25: a plain farm tool is priced from its iron and a short forging, not from the kitchen knife; its iron
is about a quarter of its price (a Beijing sickle 0.07 tael, ~10 sen, against 0.0225-0.027 tael a jin of iron; diagram
0306), and in the itinerant smith's trade the farmer brought the charcoal. Because calibration showed tools guesses
running 1.68x high (n=4, typical miss 1.89x): the sickle had been priced like a knife, 15-35 sen against ~10.

## Furnishings and footwear

(diagram 0517, 0518, 0522, 0523, 2026-12-23; SILENTs provisional; Edo's bands span its two wages.) A **new plain
tatami** 29-104 sen (Edo 6.5-7.5 monme), a fine one 90-278; a facing alone 7-47, and a re-covering paid near Edo in 1856
about a laborer's day; how often a townsman re-covered is SILENT (a Kyoto priest's house every 5-7 1/2 years). **One
cotton futon** 100-250 sen; a set's shop price is SILENT; bedding hired 1-5 sen a night. A new shoji 27-113; re-papering
one ~1 monme. **A tansu** 383-861 sen (Sakai 1842, the only price), a long chest 102-191. **Umbrellas**: common 9-40,
snake's eye 28-121, the cheapest 5-15. **Straw sandals 1-2 sen a pair, lasting a day to a day and a half on the road**
(under 2 sen a day of travel); straw slippers 1-3; paulownia clogs 7-52, chestnut 2-5. Calibration: mats, sandals and
umbrellas between the two wages (about right); re-covering a little low; the futon set SILENT, one futon alone near
the guess for a set. Later (2026-12-24): a jail mat by its parts 4.4 monme (1867), guard posts re-faced
yearly; a militia's futon 440-1,373 (1868); a small hand chest 62-187 (1842); an umbrella 120 mon (1851), China's ~37
(comparative); sandals and clogs as bought. The 1838 hospital's 36 1/2 ryo was washing alone, not mending.

## Small metal goods

(diagram 0492-0494, 0499, 0507, 0513-0515, 2026-12-23; SILENTs provisional; Edo's bands span its two wages.) **A hundred
large nails** (~6.5 cm) 10-32 sen, small ones 2-7; heavy nails 36-110 a kan, about twice bar iron. **A plain lock with
its key** 15-44 sen (Kyoto, 1-2 days commonly), a lock mended 6-50; door hinges 2-5. **Ten needles** 1-2 sen; scissors
3-34 (wholesale). **A family's iron pot** 25-138 sen (2-11 days by size and place), dearer than a kitchen knife; a tea
boiler 25-188. **The tinker**: a Japanese household's mending is SILENT; China's street tinker took a quarter to a
third of a porter's day (3-4 sen comparative). Calibration: nails fit the low wage, locks and needles fit, the pot fits,
mending SILENT.

## Light and heat

Diagram 0490, 0491, 0501, 0506, 0519, 0520, 0525, 0528 (2026-12-23; SILENTs provisional; Edo's bands span its two wages).
**Lamp oil** ("water oil", rapeseed in the narrow sense) was 18-75 sen a sho in a town shop (Edo 420-620 mon in 1841-47,
famine years dearer); fish oil by the cask two thirds to three quarters of that, 14-42; sesame oil dearer still and not
called a lamp oil. **A sho lasted** some 300-700 hours in a dish lamp of one or two wicks (no period text counts them;
an Edo guard post burned a sho a month), 125-150 in a fuller lamp of a great house; the light was dim. **Candles** were
sold by weight: a small one 1 sen, a medium 1-7, a large (143 g) 4-13. An hour of candle cost 10-20 times an hour of one
thin oil wick; lords, pleasure houses and guard posts burned them, and whether a poor household did is SILENT. **Lanterns**:
a plain paper hand lantern 5-21 sen, a fine box lantern 32-285; a small andon 31-45, a large 56-70 (Sakai); a small stone
garden lantern SILENT. **Heat and fire**: a small clay brazier 1-2 sen, a wooden box brazier 10-60 (offices and an embassy;
no shop's price); steel, flint, tinder and kindling together 2-3. Calibration: the oil (E0400, E0401), candle (E0403) and
lantern (E0404) estimates fit; E0402's 50-150 hours a sho ran low for an ordinary dish lamp. The basket's lamp-oil line
(25-45 sen) sits inside the shop band.

## Pottery

**Q. What does a teapot cost?** (GM 2026-11-24, after an omen about a teapot breaking at the Ubame kiln works.)
Diagram 0359 (2026-12-15) found no price that states a grade, so the two lower grades are **extrapolated**. A plain
pot bought near the kilns: **2-3 sen**, a fifth of a laborer's day (a village dealer by Tokoname bought one maker's kyusu
at 19.2 mon and sold it at 26, 1.35x). A moderately good stoneware pot from a known kiln district: **7-19 sen** (Edo,
1842: 1-sho dobin of Soma, Seto and Kyoto ware, 108-186 mon, 1.2-2 laborer-days). A fine pot from a noted workshop is
SILENT and stays **estimated** at **1-5 bu**, 8-40 laborer-days, the
scale of a samurai's *consideration* gift. A famous master's or an heirloom piece is open-ended above that, because
collectors set the price, not the potter. A county works like Ubame's fires coarse ware and tile, so it makes the
plain grade only; finer stoneware comes from a kiln district.
**Recipe**: pieces thrown per skilled day, plus clay, glaze and a share of the firing, then carriage and a shop's
margin; a workshop's name multiplies the labor. **Rules**: plain >= 1/20 skilled day; moderate >= plain and >= 1/3
skilled day; fine >= moderate and >= two skilled days.

## Fuel

**Q14. Charcoal, ordinary and shrine-grade** (GM 2026-10-21; estimates E0159-E0166; diagram 0279, feature 410).

| | small bag (~1 kg) | 10 lb | bale (~15 kg) | ox-cart (~500 kg, wholesale) |
|---|---|---|---|---|
| ordinary black | 1-2 sen | 5-8 sen | 1.5-2 zeni (1.1-1.6 laborer-days) | 4.5-7 bu |
| Fox white, near the kilns | 2-5 sen | 1.1-2 zeni | 3.5-6 zeni | 1.1-1.9 koku |
| Fox white, neighboring clans (Kakita, Etsuko) | 5 sen-1 zeni | 2-4 zeni | 6 zeni-1.1 bu | 2-3.5 koku |
| Fox white, Ryoko Owari (~205 ri overland) | 1-2 zeni | 4-8 zeni | 1-2.1 bu (5-14x black) | not carried |

Black rests on Edo's 1842 bale prices (342-466 mon by grade) and Beijing's 1736 official list, which agree on a bale at
1.1-1.6 laborer-days. Shrine-grade is 2-3x black: generic white ran ~2x black (Beijing), a famous white (Kumano, 1716)
2.2-2.5x a local white; no Japanese black-against-white price survives. First guesses ran high (white 3-4x).
Fox white is the Kumano of Rokugan (a famous white from a special oak, sold far away): in neighboring clans ~4-6x
local black, as Kumano in Edo; carriage is ~0.15-0.3 sen a bale a ri by pack horse (Transport, freight), plus one 15%
tariff at the city of sale (tariffs are point-of-sale, never per border crossed; charcoal is no exception, GM
2026-11-23) and a merchant's margin, so at Ryoko Owari (~205 ri overland) a bale is 1-2.1 bu, 3-3.5x the kiln price. Ordinary charcoal is burned locally
everywhere; only a temple's few bales travel that far (GM 2026-10-22; E0167-E0168, asked in diagram#12).
A household brazier burns about a small bag a day or two; a bale lasts it two to four weeks of winter.
A cartload of white charcoal is paid in gold by a merchant or a great shrine (the Fox Road footpads took one).
**The bale itself** (GM 2026-11-17; E0219): charcoal is sold in its woven straw or grass bale, so every bale and
cartload price above already includes it. Bought empty, to repack or to bale loose charcoal: **1-2 sen a bale**
(extrapolated, diagram 0335-0337: no Edo price for an empty charcoal bale survives; Edo's empty bales of unstated kind
ran a twentieth to a thirteenth of a laborer's pay, and baling 3-10% of a full bale's price in 1914). The burners' own
women wove them of kaya grass (Nippara, 1814). A cartload takes ~33, ~3-7 zeni. A **straw mat** is 4-6 sen (0337).
**Rules**: an empty bale >= a twentieth of a laborer-day; a full black bale >= its empty bale; a straw mat >= a fifth
of a laborer-day.
Adjusted 2026-12-13: the empty bale from 2-4 to 1-2 sen, because diagram 0335 found the nearest Edo empty bales at
0.6-1 sen (E0219 itself SILENT).
**Canon**: shrine-grade white charcoal is a Fox Clan specialty from sacred oak under the Fox Ministry of Rites (ordinary
charcoal under Revenue), odorless and nearly smokeless, at a premium throughout the Empire and worth counterfeiting
(l7r.md, "The Fox Clan's economy"; the Kitsune Denhei bounty). Near Fox kilns, less; far away, add carriage.
**Recipe** (black): laborer-days for cutting, a 3-5 day burn and baling (~0.6-1.1 a bale, the wood ~5x the charcoal's
weight) + a day's carriage to town (3-7 sen a bale) + a dealer's 1.2-1.5x. **White**: a stone kiln gives about a tenth of an
earth kiln's bales a firing (0279), sold at 2-3x. A cartload is 33 bales at the kiln price plus cart hire, no shop
margin. **Rules**: white >= 2x black by the bale; 10 lb >= a quarter bale; a cartload >= 20 bales; a bale >= 0.6
laborer-days.
**`carry` against these rows** (feature 233, FR-012, 2026-12-13; typical tariff, `margin-long-haul` 1.3-1.5 to Ryoko
Owari, 1.3 to the neighbors at 20-60 ri): the bale reproduces both tiers (Ryoko Owari 100-210 sen exactly; neighbors
58-120 against the row's 60-110, within a tenth). The small sizes come out lower than their rows - Ryoko Owari bag 6-16
sen against 10-20, 10 lb 31-67 against 40-80; neighbors' bag 3-9 against 5-10, 10 lb 18-39 against 20-40 - because
the rows add a shop's small-sale margin on top of the carriage model, and the neighbors' cartload (1.4-2.9 koku at
margin 1.0 against 2-3.5) because the cart rows are anchored on Kumano's 4-6x local black, a brand premium the cost
model does not hold. The rows stand; the differences are recorded here.
Adjusted 2026-10-22: the white premium cut from 3-4x to 2-3x black, and black's dealer margin read as the low end, because
calibration showed "other: n=8, guesses run 1.57x high" (all eight are the charcoal estimates; white ran 2.2-2.6x high,
black 1.3-1.6x high except the cartload, 0.76x).
Adjusted 2026-10-22: long-haul carriage cut from 0.5-1 to 0.15-0.3 sen a bale a ri and the Ryoko Owari tier from 2.5-6
bu to 1.1-3.2 bu a bale, because diagram 0280-0283 (feature 411) gave freight rates (tax rice 24 mon a horse-load a ri,
Qing mule ~2 sen) a third to a sixth of the post-station fares the guess used; E0167-E0168 themselves are SILENT.
Adjusted 2026-11-23: the Ryoko Owari tier from 1.1-3.2 bu to 1-2.1 bu a bale (bag 1-2 zeni, 10 lb 4-8 zeni), because it
charged a 15% tariff at every border crossed (two to four) where canon charges one, at the city of sale (GM: "charcoal is
no exception to the general rule").

## Trade

**Q16. What a good costs far from where it is made** (GM 2026-11-23, the Many-Colored Yasuki's cargoes; estimates
E0220-E0238; diagram#24, answered by 0339-0345 and 0352-0358, feature 454). Use `carry` (`trade.md`).

The model is the charcoal recipe's: the price where the good is made + freight (`freight-land` 25-50, `freight-river`
5-7, `freight-sea` 5-20 sen per 100 kg per 100 km) + a merchant's margin (`margin-long-haul`, 1.3-1.5x, estimated)
+ ONE tariff, a share of the sale at the city of sale (typical 15%; 20% with no arrangement; 10% when the local
daimyo waives; 5% when the Family and Clan above the gate have negotiated their layers to zero; nothing in transit).

What history measured, city over producer: Japan **1.0-1.4x** with freight inside (raw silk Kyoto over Maebashi and
Fukushima 1.01-1.43, iron Osaka over a Harima works 1.14-1.15, rice Osaka over Fukui 1.1-1.25, safflower 0.92-1.33);
China's export tea **1.7-2.75x** (mostly carriage, duty and interest); sugar 1.44-1.77 (Nagasaki 1692, Takow to
Yokohama 1871). Japanese wholesalers took 1-3% commission; the Mitsui buying store netted ~2.8% of sales; one Iwami
ship netted ~2% a round voyage. Freight by sea was about as cheap as by river, a fifth or less of a pack horse.

**Rokugan follows China's margins, not Japan's** (GM 2026-12-13: Rokugan is closer to China in size): one 15% tariff
and the 1.3-1.5x margin make ~1.5-1.75x before freight, in line with China's export tea (1.7-2.75x) and above Japan's
1.0-1.4x. `margin-long-haul` is extrapolated from China on that ruling.

**Ships** (0357): a coastal trader carried 250-1,800 koku of burthen (a weight, ~150 kg, not the canon's koku of
rice), 1,000 typical by 1800; 5 hands on 330 koku, 16 on 1,000; a hand 0.36-0.77 koku of rice a month, food apart;
built for ~1,000 ryo (600-760 koku in Rokugan's coin) for 1,000 koku; 20-30 years with repairs; Osaka-Edo 12-32 days.
Hired by freight, not by the month (charter SILENT).

**Producing places in the ledger**: tea in Sparrow lands (`tea-sparrow`, 1-3 zeni a kg, carried over from the Wuyi
hills); Fox white charcoal at the kilns. Others need the GM's word on where a good is grown before a row goes in.
Adjusted 2026-12-13, because calibration showed food guesses for tea and sugar 2-10x high (E0221 tea at the producer
20-60 sen a kg against 9-28; E0223 brown sugar 15-40 against 2-4) and raw silk about 2x low (E0225, 300-700 against
850-990): price a processed cash crop at the producer from research, not as "a few times rice".

**How far a good went** (diagram 0459, 0467, 0469, 0473-0475, 2026-12-23; SILENTs provisional). No source, in Japan
or China, states a share of the price at which carriage ended a trade, so `carry` keeps no percent cutoff (none can be
cited). The nearest to a real limit is **fresh sea fish: about a night or a day of travel** (Wakasa to Kyoto ~72 km, a
day and a night), up to two days with a boat for part of the way, less in summer; raw bonito never reached Kyoto
(1690s); past that it went salted or dried, and inland a yellowtail cost 62-175 sen (Kofu 1829). Edo's vegetables came
from within ~15 km, later 30-50 by boat; a litchi kept four or five days. Stone: ordinary stone by water 100-200 li, by
land 29-81 km to Beijing (official works); where builders of houses gave stone up is SILENT; castle stone was a
daimyo's duty, ~100-125 sen a stone in freight alone. Light goods: the finest aloeswood 40x its source price in Japan
(1620), ginseng 3-6x, needles 33x; incense inside either country SILENT. Proverb: 100 li for firewood, 1,000 for grain;
von Thunen's model (comparative) had grain to ~235 km and firewood ~60. Canon: `budgets.md` has water carriage 5-30
times cheaper than land, `RokuganHistory.md` sea trade dearer than caravans; diagram's history (0280) sides with
budgets.md, and so does the GM (2026-12-23: sea trade is cheaper than caravans; the history file's line is older
and theirs to revise). Calibration: the fish distance a little low, ordinary stone low (official
works), the preserved-fish ratio, the Izu stone and incense's margin SILENT.

**European money** (diagram 0456, 0457, 0466, 0468, 0508-0510, 2026-12-23; SILENTs provisional). London's building
laborer had **36 pence a day** in the 1820s, so by the wage **a pound is 83 sen** (southern England's 32 pence, 94); the
English rows now convert so, and the Austen sheet's 145 is retired. A London cottage-class year: the basket that matches
Kyoto's basket A cost one man 158 1/2 shillings (53 days), a laborer's cottage GBP 3-6 a year (249-498 sen). A Florentine
florin was **~7 laborer-days in the 1350s and 16+ before the plague** (88-200 sen): no flat rate holds, and Marseille has
no wage or basket. Of Allen's ten other cities only Amsterdam has basket, day and coin at 1500, 1650, 1750 and 1820. A
price index is sound only from ~1914 (Britain, the US); for Edo and Qing, use the basket. Calibration: the London day at
145 sen a pound about right (19-22 sen), the pound itself guessed high (120-200 against 83-94), the florin a little low.

## Fees, law and dues

Diagram 0403-0406, 0415, 0421-0423, 0430-0432 (2026-12-23; SILENTs provisional). **Travel**: a temple's pass rice and
~100 mon (5-13 sen); a headman's or domain's pass SILENT; barrier payments and bridge tolls small change (a bridge 0-1 sen
a person), a gift to Hakone's searcher 8-362. The setting's no-road-tolls rule is a knowing choice. **Law**: a village's
petition or a magistrate's hearing **275-1,100 sen**; a long examination in Edo **65,000-196,000** (241 ryo; one great case
1,500 ryo); each side paid its own, a village by assessed yield; claims under 1 bu not heard at Edo (from 1822); scribes',
suit inns' and officials' fees SILENT (China's are priced: `lawsuit-fees-qing`). **Shares and dues**: an Edo bathhouse
share **42,500-584,000** (50-700 ryo), a barbers' round 10,900-32,500, a rice-pounder, brewer or stipend broker 23,750-437,500;
shares were rented at ~7% a year. Yearly dues a share **8-11,500 sen**, most Osaka trades under 70 monme; an Edo smith or
cooper ~21-25 sen (the canon leaves small artisans unlicensed: Edo's paid a small due). **Fines**: minor **162-1,000 sen**
(3 or 5 kanmon), heavy 525-1,990 (10 kanmon). **Service in coin**: a man-day **7-31 sen**. A town lot's ward levies
**325-3,100 sen a year**, 8-22% of its rents; a province levy 190-5,600 sen per 100 koku. Calibration: the pass, fine, man-day
and dues guesses were right; the share right at the low end; the suit at the capital ran 2-13x low. **Rules**: heavy fine
>= minor; an Edo examination >= a petition; a bathhouse share >= a barbers' round.

**Town services and borrowing** (diagram 0495-0498, 0511, 0516, 0521, 2026-12-23; SILENTs provisional; Edo's bands span its
two wages). **Doctors mostly named no fee** and were thanked twice a year; what had a price was the medicine, a packet of
herbs 2-4 sen. A doctor of Dutch medicine examined for 63-413 sen (1850s). A midwife at a poor Edo birth 14-43 sen. A man's
shave and hairdressing 1-4 sen, a woman's hairdresser 1-6, a bath 1 (by the month 6-19), a full massage 2-6, moxa 1-3; a
letter written for hire is SILENT in Japan. **Interest**: a pawnbroker took 2-4% a month on the smallest pledges, 1-2% on
larger; a townsman's ordinary loan 12-20% a year (the law's 15, 12 from 1842; 60 was shocking); a villager's 8-18; a
retainer's from a rice broker 6-18, far more with the brokers' tricks. China (comparative): the cap 3% a month, villages
12-48% a year. **Canon** (GM 2013: "15-20% a year in cities, ~25% in the countryside including fees"): the cities fit;
Japan's villages ran no dearer than its towns, so the GM set **the countryside at ~20%, varying a little** (2026-12-23;
it was ~25%, which fits China's villages better). The setting's moneylending temples are Ebisu's and Fukurokujin's in Fox lands only. Calibration: every
estimate fits (hair, bath, massage, pledge, loan); the doctor's fee SILENT.

**Medicines and remedies** (diagram 0533, 0534, 0544, 0545, 0557, 2026-12-24; Edo's bands span its two wages). A packet
of a common patent medicine, from a peddler or a town shop, 1-13 sen; a dear shop remedy 13-39. One village house's
medicine from one peddler ran 13-45 sen a year (all of a household's medicine is SILENT). **Korean ginseng** was 9-16
monme of silver a momme in 1707-1731, 41-222 sen, though only 3.4-13 times its weight in pure silver; Chinese ginseng
32-202 (1735); musk 167-542 a momme, licorice and rhubarb a few sen. **Moxa** at a city shop 1-3 sen a sitting;
**acupuncture** at a domain's set price 1-3 a call, a round at the shogunate's academy 34-104; a massage 2-6 (above). **A
week of a physician's medicine**, unpriced in any source, works out at 28-146 sen (21 packets), 13-39 at relief rates.
Calibration: the packet (E0419), moxa (E0421) and massage fit; ginseng (E0420, 300-1,500) runs high, the one year with a
wage beside it giving about five days; acupuncture (E0422) is unsettled; a week's course (E0423, 10-40) runs low by the
Mitsui wage.

**Debt** (diagram 0478-0482, 0498, 0500, 0502-0505, 0511, 0566-0568, 2026-12-24). The shogunate's cap **20% to 1736, 15%
from 1736, 12% from 1842** (`interest-cap-japan`); China's 3% a month and never more interest than the principal
(comparative). Osaka's great houses to lords **12.5% falling to 5-7%** (`loan-osaka-to-lord-year`); a town house pledged
**3.6-8%**; unpledged **8.4-14%** (Osaka 1740), the pleasure quarter's 36%; Edo's pawn scale of 1701 **8-50% by size**;
blind lenders' notes 11% that cost the whole sum a year; temples **10-12%**; before 1700 **10-60%** (`loan-before-1700-year`;
Goldsmith's chapter unread). Collecting: placards at samurai gates forbidden (1730), crowding and shouting banned again and
again, hired collectors punished (1797, 1802); guarantors liable by local custom; an Edo court's installments **1-12 years**
(`debt-court-installments`). A daughter's two years' service against **~1,250-1,375 sen** of debt, seldom clearing it. A
failed townsman's creditors got **1-20%** in the one real case (`debt-recovered-japan`; China 37-80). Cancellations: 1789
(the brokers lost 1,187,808 ryo), 1843-44 interest taken off, medieval tokusei. Domains owed **2.5-50 years** of income
(`domain-debt-years`). Calibration: the late cap guessed 15-20 is high (15, then 12); a village lender's 20-35 high (10-18);
Osaka to domains 8-15 roughly right (5-12.5); share of samurai in debt SILENT.

**Rewards, ransoms and the watch** (diagram 0569, 0570, 0573-0575, 2026-12-24; laborer-days at 12.5 sen, Edo's two
wages spanned). Rewards: a village's for leading a thief's capture **412-1,912** (Mikawa 1819); Edo's constables
**1,220-3,803** a burglar, **2,032-6,338** robbers breaking in (1865), **1,375-4,500** a man for a murderer (1813); an
arsonist **~18,750** (30 pieces of silver, 1722, information paid the same), the dearest in Japan; word of hidden guns
~3,125 (a quarter of capture), a gambling house ~12,500, a lottery's head 813-4,225. Word of a thief or murderer as
information alone SILENT. China (comparative): a robber 3,125-3,875 and a thief 1,562-1,937 by law, an arsonist ~11,375,
a murderer 2,125-26,750 as county offers, informants a third to a half of the capture. Who paid: fines in the villages,
the treasury in Edo. **Ransoms** (China, comparative; no source sorts by class): a poor family **1,625-2,375**, a townsman
**10,625-16,250**, a merchant **37,500-42,500**, a licentiate ~212,500; an official 80-100 laborer's years (1805). Japan
outside war SILENT. **The watch**: a watchman's month **87-487** in Edo (`wage-watchman-month-edo`), 137-350 in Osaka; a
ward's watch house **200-387 a house lot** a year (never per head); a renter's share **50-75** in Edo, a village
household's **5-19**. **Thief-takers**: a paid okappiki's month **75-1,325** (Edo 1867, 69 of 159 unpaid), funded by
the pleasure quarters' 1,000 ryo a year; Hakata's appointed man 2,917-4,375 a year; squeeze on wards 75-437 to move a
prisoner, a geisha's levy 50-75 a month. Calibration: a murderer's capture 1,000-10,000 stands (Edo 1,375-4,500); the
thief's informant SILENT; the watchman 200-400 fits by the Kyoto wage, high by the Mitsui one; the household's 5-20
fits a village, a city renter paid 3-4x. The canon's tithe to an informant is below every share found (a quarter in
Japan, a third to a half in China). **Rules**: robbers >= burglars; an arsonist >= a murderer; ransoms rise poor <
townsman < merchant.

## Boats and river trade

Diagram 0395-0402 (2026-12-23; its SILENTs provisional until its archive search runs). Day counts are diagram's, mostly
by the Edo shop laborer (~66 days a ryo); the building laborer would give a third as many. **Boats, hull alone**: a
one-scull boat **4,500-7,500 sen** (Edo refuse boats held at 8-9 ryo for seventy years), a village tender ~1 ryo, a
line-fishing boat **8,100-9,000**, a fish-carrier **16,000-19,000**, a bonito boat **22,000-31,000**, a river freight boat
**17,500-32,500**, a harbor lighter ~5,200, a ferry ~12,000, a city flood boat 32,000-46,000. A small boat lasts **11-20
years**, a great repair costs half a new one or more. **Gear**: a scull 825 sen (small) to 1,600-2,400 (bonito boat); a
fishing sail **600-1,450**; a 1,500-koku ship's mainsail ~72 koku (1844; hull 44% of the ship, sails 7%, cables 10%,
anchors 12%); fine hemp ~410 sen a kan; a net alone SILENT. A **shipwright 21-33 sen a day**, a house carpenter's rate
or a little more; city boats went by lowest bid with five years' warranty. **River work**: a Mogami hand's year **~1,200
sen** for four voyages, paid ahead as a loan, fed; a day's pay SILENT. **Fares**, the Yodo's nine ri: down **1-10 sen**, up
**2-23**, about twice; fares were posted and often broken. **Licenses**: counts of licensed boats, no license price; a
Kizu ferry share ~200 monme. **Dues** **56-375 sen a year** a boat around Edo, a guild's dues, a cut of the fare (12-15%)
and tolls at posts (4-44 sen a run). The canon's tariffs are point-of-sale on roads and name no river; history's boats did
pay at posts. Calibration: boat guesses ran 2-6x low, sails about right, the shipwright right, river fares a little high,
yearly dues 2-3x high. **Rules**: bonito boat and fish-carrier >= line-fishing boat; a boat >= its scull; up >= down;
shipwright >= laborer.

## Farm inputs

Diagram 0577, 0578, 0581-0585 (2026-12-25; days mostly Kyoto's, Edo's two wages spanned, 12.5 sen a day). **Bought
fertilizer** on a tan of cotton **400-1,987 sen** a year (`fertilizer-cotton-tan-year`); on a tan of rice **412-1,000** near
the great cities, **62-487** where hill grass was to hand (Suo, Kii), and Kii's mountain villages bought none; a quarter
of a rice tan's costs on the Tokaido, 30-40% in Kaga's 1700s budgets. An oil cake **50-69**; sardine bales 190-275 where
used. **Night soil**: an Edo household's year **87-175** in the 1700s, ~437 by 1867; Osaka **50-62**, Kanazawa ~487 in rice
for seven to ten; a lord's mansion 1,750-14,787; a boatload **450-887**, a horse-load 12-62. Farmers paid the building's
manager or landlord, in advance, and carried it themselves. **Seed rice** for a tan **25-37** (in rice; no ordinary sale in
coin found); cotton seed **19-25**. **An ox and driver** a day **~37** by days, **60** at the canon's koku (Kii, 6 sho of rice; no plowing hire in coin found); a
horse for the season ~262. Calibration: sardines on cotton (200-600) LOW against all bought fertilizer; a townsman's night
soil (10-40) LOW (Osaka a little above, Edo 2-4 1/2x); seed rice (10-30) a little low; the ox (20-40) at the top by days, above it (60) at the canon's koku.
The setting's caste notes have town night soil sold as fertilizer; the history fits both kinds of village by place
(Kii's mountain villages bought none, Osaka's country a month or more of pay a tan). **Rules**: city fertilizer >= remote; a boatload >= a horse-load.

## Animals

Diagram 0582, 0586-0588 (2026-12-25; days at 12.5 sen, Edo's two wages spanned). **A plow ox** around Osaka **2,812-5,875
sen** (1743-1846; 2 1/2-4 1/2 koku in rice; `ox-plow-osaka`), bulls dearer, five or six working years; its bought keep
**~625 a year** (Kii); China 1,437-5,687, a buffalo 2,500-3,125 (comparative). Dearer than the canon's ordinary horse
(about 2 koku), and an ox ate 0.36-2 koku of barley a year against a horse's 4-5. **Eggs** **4-20 sen a dozen** (1821,
1854), Kokura 1865 40-50; a boiled egg in Edo's street 1-3; China 8-9 (comparative). **A laying hen** SILENT; fowls sold to
foreigners **12-50**, China 7-31. **Dogs**: a guard or hunting dog SILENT; an ordinary dog bought as hawk's meat **250-375**
(Aizu 1655); the shogunate paid villages **212-312** a year to board a stray; lapdogs asked of foreigners 23,750-31,250
(not paid). **Hawks**: a fine wild hawk where caught **4,625-25,875** (Matsumae 1717); a trained bird SILENT; a falconer
**~10 koku a year**, three laborer's years; who might hunt was ruled by rank (Kaga 1729 by income). Calibration: ox and
eggs hold; the hen and the hunting dog SILENT; the trained hawk (5,000-50,000) has its lower half filled by wild birds,
nothing reaching the upper half. **Rules**: an ox >= its year's bought keep; a lapdog asked >= an ordinary dog.

## Fish and fisheries

Diagram 0411-0414, 0420 and 0429 (2026-12-23; its SILENTs provisional until its archive search runs), ryo at ~50
laborer-days. A new great seine net's season outfit **525-612 koku** (net, three boats, ~45 hands' wages and food,
1790s); a seine house's gross takings **470-1,060 koku a season**, the owner's profit SILENT. A whaling group's season
**~3,000 koku** (Ojika 1856: wages 28%, rice 23%, hemp 15%), one season in two at a loss; a whale **68-172 koku**;
whale oil **25-34 sen a sho**. Dried sardine fertilizer **37-125 sen a bale** where made, **190-275** at the farm;
herring lees ~7 bu a koku in Ezo (1821), doubling by 1849. In towns: a dozen sardines ~10 sen, a sea bream **22-70 sen**
(stormy Edo 160-375), a salted salmon **28-42**, an abalone ~12, a dried bonito **12-40**. Salted salmon ran two to three
times its fishery price in the towns. European and American whaling (0429) is comparative only and not converted.
Calibration: the seine outfit guess ran 3-10x low; sardines 3-10x low; sea bream about right.
**Rules**: fertilizer where used >= where made; a net's outfit >= its hemp.

**A fisherman's living** (diagram 0437-0440, 2026-12-23; one Choshu survey of 1841 for most of it, SILENTs
provisional): a shore fisherman's year **2,100-3,600 sen** (170-290 Kyoto days), and in two of three villages the boat
still to pay for; a fishing house had **0.7-0.9 of a farm house**; a boat's year of takings **8,900-14,750**, boat and
tackle ~330-460 days a boat a year; a new island boat **4,250-8,400**, one in eight rebuilt a year. Men went away for half
a year to salt beaches, breweries and whalers (1,000-4,750). Seasons filled most of the year where several fish were
taken (Ijika), but some places had a dead season (Koshika's autumn); days at sea a year, losses at sea and any one
woman's earnings are SILENT. Of 599 fishing houses on five north-coast shores 18% also farmed (all in two places, none in
three). Women: divers (80 beside 74 fishermen at Ijika, 1681), abalone 8-21 sen by size where landed, a diver's due 30
monme a head; home weaving ~5-16 sen a day by arithmetic. Debts to buyers ran on for a century in Shima. Calibration: the
share fisherman's year was right; the fishing-against-farm ratio and the share who also farmed ran high.
**Rules**: a boat's year >= a fisherman's; a fisherman's year >= two thirds of a laborer's.

**Fishing villages, rights and quarrels** (diagram 0433-0436, 0446, 2026-12-23; SILENTs provisional): a village
that mainly fished ran **18-350 houses** (eastern Izu 1799, Bizen ~1790s), as big as a farming neighbor on a fraction of
the land, with some fields always; **7-43 boats** a village (Nada 182), two to three houses a boat. No province's share of
fishing houses: on eastern Izu's shore the four fishing villages held 662 of 1,480 houses; Suo's islands 28%. Boats
needed a strand to haul up on. The shore went with the village in front of it, the open sea was common (1742); a
neighbor's water cost a net **4,250-10,000 sen** (Sanuki), a line fisherman 100-210; a great river leased whole ~467 ryo a
year. A village's suit over an inland water **182 ryo**; mediation came first. Most limits at sea protected other
fishermen, not the fish; a closed-day fine 2 bu and 40 octopuses. Canon: `setting/demographics.md` calls the rural
population "essentially pure farmers" and names no fishing village, a gap and no contradiction; the setting's magistrate
mediating first fits. Calibration: the village size and boat guesses were about right; the province share SILENT.
**Rule**: a net's right >= a line fisherman's.

**How fishermen were taxed** (diagram 0447-0450, 0452, 2026-12-23; SILENTs provisional): the GM's picture holds.
A lord took a share of the catch or its sale (**a hundredth to a fifth** by domain), often turned into a fixed yearly sum,
or a fixed silver tax on the village's sea, rice in place of boatmen's service, a boat tax (12-325 sen a year), or a due on
the compulsory auction. The burden as a share of the catch's value: **6.5%** in two dues alone (Habu ~1841) to **~15.6%**
by the Izu rule of 1750. The wholesaler took **4-12%** commission, advanced rice, gear and boats, and in several places
paid the lord himself (1,100-16,600 sen a year), the fisherman taxed only through him; Esaki held back 34% of a sale. Fish
slipped past (beach sales, sales at sea, gifts to clerks), and officials knew it; how much is SILENT. China's share of a
catch is SILENT; Taiwan's nets paid fixed taxes. Canon: the notes' coastal "small assessments" and merchant "business
license fees" both have matches. Calibration: the Japanese share and the commission were right; China SILENT.
**Rule**: a net's due >= a boat's yearly tax.

## Household work (time, not money)

**Q15. How much unpaid work a household did, by task** (GM 2026-10-26; estimates E0194-E0218 in hours, days, percent
and count; diagram#21, questions 0311-0317; the `/money/household` page, feature 231). Few tasks have a time in any
source; what has one: a tan of cotton is **4 days from ginned cotton** (spin 2, prepare 1, weave 1; Niikawa, mid-1800s),
a household of five's own cloth **12.8 tan, about 51 days a year**; on one 1.2-hectare Iyo farm of 1629-1654, **fuel
120 days a year**, oxen and horses 120, fertilizer grass 40, house repairs, ditches and silkworms 20 each; China's bolt
about 7 days with hand-spun yarn. Cooking, water, sewing, mending, straw goods per piece and care: SILENT.
**Recipe**: days per unit from the researched rates above; a day is a working day (convert to hours at 8-12 only
when a question asks hours, and say so); the household's share of cloth made at home about half (Akita 1808-10: 47%).
Adjusted 2026-10-26: textile work runs at a quarter to a third of the first guesses (a tan of cotton is days, not weeks:
spinning 16-24 hours, not 60-120), while fuel runs about three times higher (120 days a year, not 25-60) and a household
weaves more cloth (12.8 tan, not 3-8), because calibration showed household guesses running 1.64x high with a typical
miss of 2.82x (n=7).
