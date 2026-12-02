"""Procurement data for the hand-fitted parts of the stage1-iv board.

One place for everything build_workbook.py, validate_procurement.py and the
markdown reports need: what to buy (ITEMS), where it was found (OFFERS), how
each position is fitted (INSTALL). Nothing here is typed from memory: every
stock figure and price carries the page it was read from and the time, and a
figure that could not be read by a script says so in `data_status`.

Reading the offers:
  stock         integer as read, or None when no script could read it
  price_breaks  [(quantity, USD each), ...] as read; [] when not read
  data_status   starts with the kind of source: SUPPLIER PAGE (the supplier's own
                page, read by a script), AGGREGATOR SNAPSHOT (FindChips; the
                supplier's page was not read), MAKER STOCK-CHECK FEED (Vishay or
                Bel; the supplier's page was not read), or NOT VERIFIED
  price_src     "supplier" when price_breaks come from the supplier's own page;
                otherwise they are the aggregator's
  moq_verified  False when the minimum order was not read (it is then inferred)
  ref_price_breaks  a reference figure used for the cost estimate when no
                price could be read; its source is named in data_status and
                the workbook labels it "REFERENCE, NOT VERIFIED"
  role          RECOMMENDED / Alternative / Fallback (minimum order) / Not usable
"""

META = dict(
    checked_utc="2026-12-02 16:05-16:40 UTC",
    checked_note="Each row carries its own check time and method (columns 'Data status' and 'Checked (UTC)'). Stock and price "
                 "move daily: confirm on the supplier's page when you add the part to the cart. DigiKey, Mouser, TTI, Newark "
                 "and RS refuse automated reads, so their figures here come from the makers' own stock-check pages or from the "
                 "FindChips aggregator, as labelled.",
    default_boards=5,
    install_note="Coordinates are KiCad board coordinates in mm (origin top left of the sheet, y downward), as in the figures of "
                 "manual_installation_guide.md. Board outline: x 69.25 to 176.50, y 32.75 to 95.00. All twelve positions are on "
                 "the top (component) side and are soldered on the bottom side, except the jacks, which are clamped, not soldered.",
)

# Three kinds of source, named the same way everywhere (workbook "Data status", reports):
AGG = "AGGREGATOR SNAPSHOT (FindChips, read by procurement/scripts/findchips.py); supplier page not read"
FEED_VI = ("MAKER STOCK-CHECK FEED (Vishay inventory search, netCOMPONENTS, read by procurement/scripts/vishay_stock.py); "
           "supplier page not read")
FEED_BEL = "MAKER STOCK-CHECK FEED (Stock Check panel of Bel Fuse's product page, OEM Secrets); supplier page not read"
SUPPLIER = "SUPPLIER PAGE read by script"
T_FC, T_VI = AGG, FEED_VI          # older names, kept for the rows below
US_OK = ("US distributor. Shipping options, charges and any order minimum were not read (the site refuses automated "
         "reads): see them at checkout")

# ---------------------------------------------------------------------------
# ITEMS: one row per thing to buy
ITEMS = [
    dict(key="INA128P", refs="U6, U7", per_board=2, spares=1,
         desc="Instrumentation amplifier, INA128P (the P grade, not PA)", mfr="Texas Instruments", mpn="INA128P",
         package="PDIP-8 (TI package P), board footprint DIP-8_W7.62mm",
         datasheet="https://www.ti.com/lit/ds/symlink/ina128.pdf",
         drawing="https://www.ti.com/lit/ml/mpdi001a/mpdi001a.pdf",
         buy_from="ti-ina128p", status="",
         notes="Orderable names of the same device per TI: INA128P, INA128PG4, INA128P.A. NOT the INA128PA / INA128PA.A "
               "(marked 'INA128P A'; lower grade: wider offset, drift and CMRR limits). No socket. Out of stock at JLCPCB (C1348601), which "
               "is why JLCPCB does not fit it.",
         inspect="Marking INA128P (no A after the P). Tube or ESD bag unopened; leads straight and bright; handle at an ESD-safe "
                 "bench."),
    dict(key="PTC", refs="F1, F2", per_board=2, spares=4,
         desc="PTC resettable fuse, 100 mA hold / 200 mA trip, radial", mfr="Bel Fuse", mpn="0ZRM0010FF1E",
         package="Radial leaded, 5.1 mm lead spacing, 0.51 mm leads; board footprint Fuse_Bourns_MF-RG300",
         datasheet="https://www.belfuse.com/resources/datasheets/circuitprotection/ds-cp-0zrm-series.pdf",
         drawing="https://www.belfuse.com/resources/datasheets/circuitprotection/ds-cp-0zrm-series.pdf",
         buy_from="mouser-ptc", status="LIMITED: one distributor has stock.",
         notes="Bel Fuse, not Bourns (only the footprint name is Bourns). The design needs this exact part: minimum resistance "
               "3.0 ohm; the Bourns MF-R010, Bel 0ZRR/0ZRC and similar 100 mA parts are 2.5 ohm and are NOT equivalent. The taped "
               "version 0ZRM0010FF2C is the same device (no stock anywhere). Spares: a PTC that has tripped during bring-up reads "
               "higher afterwards.",
         inspect="Marking 'bel' or 'b', the hold-current code and 'RM'. Measure each before fitting: 3.0 to 7.5 ohm. If the "
                 "taped code 0ZRM0010FF2C was bought, check the lead form against Bel's Fig. 1."),
    dict(key="J1", refs="J1", per_board=1, spares=1,
         desc="PCB terminal block, 4-way, 5.08 mm, screw (MKDS 1,5/ 4-5,08)", mfr="Phoenix Contact", mpn="1715747",
         package="Through-hole, 4 pins on 5.08 mm, 1.3 mm holes; footprint TerminalBlock_Phoenix_MKDS-1,5-4-5.08",
         datasheet="https://www.phoenixcontact.com/us/products/1715747",
         drawing="https://www.phoenixcontact.com/us/products/1715747",
         buy_from="sager-j1", status="",
         notes="Stocked by JLCPCB (C5443561) but deliberately not assembled: the bring-up checklist fits it after the wash.",
         inspect="Green, four positions, marking MKDS 1,5; screws present and turning freely; pins straight."),
    dict(key="JACK", refs="J4, J5, J6, J7", per_board=4, spares=2,
         desc="4 mm banana socket BU 10, bare metal, M6 x 0.75 thread; two nuts drawn by the maker (inclusion not stated in "
              "words: confirm on the listing)", mfr="Hirschmann Test & Measurement",
         mpn="930147000",
         package="Panel socket clamped in the 6.1 mm plated hole; board footprint Banana_Jack_1Pin (10.16 mm pad)",
         datasheet="https://www.farnell.com/datasheets/4799193.pdf",
         drawing="https://www.farnell.com/datasheets/4799193.pdf",
         buy_from="rs-jack", status="",
         notes="Model name BU 10; also listed under the Altech label with the same number. Fits the board as built, with NO "
               "washers: collar 7.5 mm, nuts 8 mm across flats (9.24 mm across corners), both inside the 10.16 mm pad. Do not "
               "add an M6 washer (12 mm: it would bridge to the ground pour). Mounting instruction BA403 "
               "(https://www.hirschmann-testmeasurement.com/tum.download_betriebsanleitung/BA403): 6.0 mm drill, AF 8, 0.6 N.m "
               "max. If the listing has no nuts, do not use ordinary M6 nuts (1.0 mm pitch): the thread is M6 x 0.75. NOT "
               "INCLUDED: hardware for a front panel (a third nut or a spacer per jack); the panel arrangement is not designed "
               "yet. The gold-plated BU 10 Au (930147700) has the same drawing.",
         inspect="Count two nuts per socket. With a caliper: collar 7.5 mm, nuts 8.0 mm across flats, thread enters the board "
                 "hole freely. Reject nuts wider than 8.6 mm across flats."),
    dict(key="R10", refs="R10", per_board=1, spares=1,
         desc="Wirewound resistor 10.00 ohm 0.1 % 3 W, axial (RS-2B)", mfr="Vishay Dale", mpn="RS02B10R00BE12",
         package="Axial, body 14.22 x 4.75 mm nominal, 0.81 mm leads; footprint R_Axial_DIN0614, 20.32 mm pitch",
         datasheet="https://www.vishay.com/docs/30204/rsns.pdf",
         drawing="https://www.vishay.com/docs/30204/rsns.pdf",
         buy_from="mouser-r10", status="",
         notes="Must be the B tolerance (0.1 %): RS02B10R00FE12 (1 %) is widely stocked and is NOT the part. Not in JLCPCB's "
               "library.",
         inspect="Body marking DALE, RS-2B, 3 W, 10 ohm, 0.1 %. Measure by four-wire if you can: 9.99 to 10.01 ohm."),
    dict(key="R30", refs="R30", per_board=1, spares=4,
         desc="Power metal film resistor 100 ohm 1 % 2 W, copper leads (PR02)", mfr="Vishay BCcomponents",
         mpn="PR02000201000FA100",
         package="Axial, body 10.0 x 3.9 mm max, 0.78 mm copper leads; footprint R_Axial_DIN0411, 12.70 mm pitch",
         datasheet="https://www.vishay.com/docs/28729/pr010203.pdf",
         drawing="https://www.vishay.com/docs/28729/pr010203.pdf",
         buy_from="mouser-r30",
         status="PACKAGING VARIANT: order as PR02000201000FR500. MINIMUM ORDER AT MOUSER NOT VERIFIED.",
         order_code="PR02000201000FR500",
         notes="The design's order code ...FA100 (ammo pack of 1000) is out of stock everywhere and is a 1000-piece back-order. "
               "PR02000201000FR500 is the same resistor on a reel (Vishay's ordering table: only the packaging field differs, "
               "A1 ammo 1000 / R5 reel 5000; same Cu 0.78 mm wire, same F = 1 %). It is NOT a substitution, but it is a different "
               "order code, so it is recorded here. Confirm on Mouser's page that ...FR500 is sold in pieces (cut tape), not only as "
               "a full 5000-piece reel; if not, the path is the 1000-piece back-order of ...FA100 (about USD 104). Never the 5 % "
               "part (...JA100, ...JR500), which the design forbids, and never an FeCu-lead PR02. Spares cover parts whose "
               "lacquer cracks during lead forming.",
         inspect="Label reads PR02000201000FR500 (reel code of the design's ...FA100): accept. Colour code ending in a BROWN "
                 "(1 %) band: five bands brown-black-black-black-brown or four bands brown-black-brown-brown; a GOLD last band "
                 "is the forbidden 5 % part. Leads copper: a magnet must not attract them. Lead diameter 0.78 mm. Measure 99 to "
                 "101 ohm."),
    dict(key="SW1", refs="SW1", per_board=1, spares=2,
         desc="Tactile switch 6 x 6 mm, 4.3 mm high, through-hole (B3F-1000)", mfr="Omron (now sold as Aratas)",
         mpn="B3F-1000",
         package="Through-hole, 4 pins on a 6.5 x 4.5 mm grid, 1.1 mm holes; footprint SW_PUSH_6mm",
         datasheet="https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf",
         drawing="https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf",
         buy_from="sager-sw1", status="",
         notes="Distributors now list the maker as Aratas (the former Omron components business); the part number is unchanged. "
               "Not sealed: the maker says 'Washing: Not possible', so it goes on after the wash. Stocked by JLCPCB (C93157) but "
               "deliberately not assembled.",
         inspect="Flat round plunger, 6 x 6 mm body, four pins. Clicks when pressed; pins not bent inward."),
]

# ---------------------------------------------------------------------------
# OFFERS: every source looked at. Order within an item: recommended first.
OFFERS = [
    # ---- INA128P
    dict(id="ti-ina128p", item="INA128P", supplier="Texas Instruments (ti.com store)", role="RECOMMENDED",
         mpn_listed="INA128P (TI: 'Same as: INA128P.A, INA128PG4')",
         authorized="Yes: the manufacturer", stock=4664,
         price_breaks=[(1, 22.267), (100, 19.45), (250, 14.997), (1000, 13.414)], moq=1, multiple=1,
         pack="Single pieces from a tube (package quantity 50, carrier TUBE)",
         shipping="TI ships to US addresses; an account (myTI log-in) is needed to order and the page states a purchase limit "
                  "per part. Shipping cost is shown at checkout",
         url="https://www.ti.com/product/INA128/part-details/INA128P",
         pros_cons="+ the maker itself, status ACTIVE, single pieces, price read from the page. - needs a TI account; the "
                   "inventory figure is shown on the page only after log-in (the 4664 was read from TI's store inventory "
                   "service); a purchase limit applies.",
         data_status=SUPPLIER + ": the price table of TI's part page and TI's store inventory service", price_src="supplier",
         checked="2026-12-02 16:19"),
    dict(id="rochester-ina128p", item="INA128P", supplier="Rochester Electronics", role="Alternative (minimum order 25)",
         mpn_listed="INA128P", authorized="Yes, with conditions: flagged authorized by FindChips; TI lists Rochester 'for obsolete or surplus TI "
                    "semiconductor products' and says 'Different TI warranty terms may apply'",
         stock=58673, price_breaks=[(25, 13.58), (100, 12.90), (500, 12.22), (1000, 11.54)], moq=25, multiple=1,
         pack="Tube; minimum order 25", shipping=US_OK + ". Rochester states a USD 250 minimum order value",
         url="https://www.rocelec.com/part/01t4w00000PPAbwAAH-INA128P",
         pros_cons="+ very large stock, lower unit price. - minimum order 25 pieces (USD 339.50; the site also states a USD 250 "
                   "minimum order value): cheaper than TI only above about 15 pieces. TI names Rochester for 'obsolete or surplus "
                   "TI semiconductor products' with possibly different warranty terms.",
         data_status=AGG + ". Rochester's own page was also read, in a headless browser: 58,659 in stock at 16:25",
         checked="2026-12-02 16:25"),
    dict(id="digikey-ina128p", moq_verified=False, item="INA128P", supplier="DigiKey", role="Alternative (stock and price not verified)",
         mpn_listed="INA128P", authorized="Yes: named on TI's list of authorized distributors (ti.com/distributors)",
         stock=None, stock_text="NOT VERIFIED", price_breaks=[], price_text="NOT VERIFIED", moq=1, multiple=1,
         pack="Tube / single pieces", shipping=US_OK,
         url="https://www.digikey.com/en/products/detail/texas-instruments/INA128P/251085",
         pros_cons="+ authorized, single pieces, and could carry J1 and SW1 in the same cart. - nothing could be read by script; "
                   "the .com link is assumed from the product path a web search returned for digikey.ca/.co.uk/.de; not opened.",
         data_status="NOT VERIFIED: digikey.com refuses automated reads", checked="2026-12-02 16:25"),
    dict(id="mouser-ina128p", moq_verified=False, item="INA128P", supplier="Mouser Electronics", role="Alternative (stock and price not verified)",
         mpn_listed="INA128P (Mouser no. 595-INA128P per a search snippet)",
         authorized="Yes: named on TI's list of authorized distributors (ti.com/distributors)",
         stock=None, stock_text="NOT VERIFIED", price_breaks=[], price_text="NOT VERIFIED", moq=1, multiple=1,
         pack="Tube / single pieces", shipping=US_OK, url="https://www.mouser.com/c/?q=INA128P",
         pros_cons="+ authorized; would join the Mouser cart of R10, R30 and F1/F2 and save one order. - nothing could be read "
                   "by script; the link is Mouser's search for the part number, not a product page.",
         data_status="NOT VERIFIED: mouser.com refuses automated reads", checked="2026-12-02 16:25"),
    dict(id="tme-ina128p", item="INA128P", supplier="TME", role="Not usable (no stock)", mpn_listed="INA128P",
         authorized="Yes: flagged authorized by FindChips", stock=0,
         price_breaks=[(1, 21.78), (5, 19.31), (10, 17.89), (25, 16.25)], moq=1, multiple=1, pack="Single pieces",
         shipping="Ships from Poland", url="https://www.tme.eu/en/details/ina128p/tht-operational-amplifiers/texas-instruments/",
         pros_cons="- zero stock.", data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="lcsc-ina128p", item="INA128P", supplier="LCSC (C1348601) / JLCPCB parts library", role="Not usable (no stock)",
         mpn_listed="INA128P", authorized="LCSC is a stocking distributor; authorization for TI not established", stock=0,
         price_breaks=[], price_text="none shown at zero stock", moq=1, multiple=1, pack="",
         shipping="Ships from China", url="https://www.lcsc.com/product-detail/C1348601.html",
         pros_cons="- zero stock in the JLCPCB library (the reason JLCPCB does not fit U6 and U7).",
         data_status=SUPPLIER + ": jlcpcb.com part page", checked="2026-12-02 16:19"),
    # ---- 0ZRM0010FF1E
    dict(id="mouser-ptc", item="PTC", supplier="Mouser Electronics", role="RECOMMENDED", mpn_listed="0ZRM0010FF1E",
         authorized="Yes: listed under Distributors in the Stock Check on Bel's own product page",
         stock=3733, price_breaks=[], ref_price_breaks=[(1, 0.65)], moq_verified=False,
         price_text="NOT VERIFIED (Bel's stock-check price list starts at USD 0.65; the pairing with Mouser and the quantity "
                    "are not stated)",
         moq=1, multiple=1, pack="Loose (bulk); factory box is 3000",
         shipping=US_OK,
         url="https://www.mouser.com/en/ProductDetail/Bel-Fuse/0ZRM0010FF1E?qs=MvPYbBWWJytN2D0%252BVsJnFg%3D%3D",
         pros_cons="+ the only distributor with stock; same cart as R10 and R30. - price and minimum quantity not readable by "
                   "script (3733 in stock is not a multiple of the 3000 box, so pieces are probably sold; confirm).",
         data_status=FEED_BEL + ". PRICE AND MINIMUM ORDER NOT VERIFIED: the minimum of 1 is inferred; the USD 0.65 used for "
                     "the estimate is the first figure of that panel's price list (pairing with Mouser inferred)",
         checked="2026-12-02 16:11"),
    dict(id="digikey-ptc", moq_verified=False, item="PTC", supplier="DigiKey", role="Not usable (no stock when checked)", mpn_listed="0ZRM0010FF1E",
         authorized="Yes: listed in Bel's Stock Check", stock=0, price_breaks=[],
         price_text="NOT VERIFIED", moq=1, multiple=1, pack="Loose (bulk)", shipping=US_OK,
         url="https://www.digikey.com/en/products/detail/bel-fuse-inc/0ZRM0010FF1E/1965819",
         pros_cons="- 'No Stock' in Bel's Stock Check.",
         data_status=FEED_BEL + " ('No Stock'); price not read",
         checked="2026-12-02 16:11"),
    dict(id="sager-ptc", item="PTC", supplier="Sager Electronics (factory order)", role="Fallback (minimum order 3000)",
         mpn_listed="0ZRM0010FF1E", authorized="Yes: flagged authorized by FindChips; listed in Bel's Stock Check",
         stock=0, price_breaks=[(3000, 0.2223)], moq=3000, multiple=3000, pack="Box of 3000", shipping=US_OK,
         url="https://www.sager.com/product/0zrm0010ff1e-bel/3112534",
         pros_cons="- back-order of a full box (3000 pieces, about USD 667), lead time not shown. Only if Mouser's stock is gone.",
         data_status=AGG, checked="2026-12-02 16:06"),
    dict(id="avnet-ptc-2c", item="PTC", supplier="Avnet Americas (factory order, taped code)",
         role="Fallback (minimum order 2000)", mpn_listed="0ZRM0010FF2C (same device on tape, 2000 per reel)",
         authorized="Yes: flagged authorized by FindChips", stock=0, price_breaks=[(2000, 0.238)], moq=2000, multiple=2000,
         pack="Reel of 2000", shipping=US_OK, url="https://www.avnet.com/americas/product/bel/0zrm0010ff2c/evolve-49427638/",
         pros_cons="- back-order of a full reel (about USD 476), lead time not shown. Bel's data sheet does not show the lead "
                   "form of the taped version: check the leads against its Fig. 1 before fitting.",
         data_status=AGG, checked="2026-12-02 16:06"),
    dict(id="lcsc-ptc", item="PTC", supplier="LCSC (C3762076) / JLCPCB parts library", role="Not usable (no stock)",
         mpn_listed="0ZRM0010FF1E", authorized="LCSC is a stocking distributor; authorization for Bel not established",
         stock=0, price_breaks=[], price_text="none shown at zero stock", moq=1, multiple=1, pack="",
         shipping="Ships from China (see the LCSC rows of J1 and SW1)",
         url="https://www.lcsc.com/product-detail/C3762076.html",
         pros_cons="- zero stock at LCSC and in the JLCPCB library (the reason JLCPCB does not fit F1 and F2).",
         data_status=SUPPLIER + ": lcsc.com and jlcpcb.com part pages", checked="2026-12-02 16:06"),
    # ---- R10
    dict(id="mouser-r10", item="R10", supplier="Mouser Electronics", role="RECOMMENDED", mpn_listed="RS02B10R00BE12",
         authorized="Yes: returned by Vishay's own distributor inventory search",
         stock=119, price_breaks=[], moq_verified=False,
         price_text="NO PRICE READ. For scale only: the factory-order prices are USD 4.04 each at 100 (RS) and USD 14.84 at "
                    "100 (Avnet), FindChips 16:05",
         moq=1, multiple=1, pack="Loose (bulk), E12 packaging code", shipping=US_OK,
         url="https://www.mouser.com/en/ProductDetail/Vishay-Dale/RS02B10R00BE12?qs=SpUj42xpVX6K3DDlFIeufg%3D%3D",
         pros_cons="+ in stock; same cart as R30 and F1/F2. - price and minimum quantity not readable by script.",
         data_status=FEED_VI + ". PRICE AND MINIMUM ORDER NOT VERIFIED (a minimum of 1 is inferred from the stock figure)",
         checked="2026-12-02 16:23"),
    dict(id="tti-r10", item="R10", supplier="TTI", role="Alternative", mpn_listed="RS02B10R00BE12",
         authorized="Yes: returned by Vishay's own distributor inventory search", stock=120, price_breaks=[],
         price_text="NOT VERIFIED", moq=1, multiple=1, pack="Loose (bulk)", shipping=US_OK,
         url="https://www.tti.com/content/ttiinc/en/apps/part-detail.html?partsNumber=RS02B10R00BE12&mfgShortname=DAL",
         pros_cons="+ in stock. - price and minimum quantity not readable by script.",
         data_status=FEED_VI + ". Price and minimum order not read (tti.com refuses automated reads)", moq_verified=False,
         checked="2026-12-02 16:23"),
    dict(id="digikey-r10", item="R10", supplier="DigiKey", role="Alternative", mpn_listed="RS02B10R00BE12",
         authorized="Yes: returned by Vishay's own distributor inventory search", stock=96, price_breaks=[],
         price_text="NOT VERIFIED", moq=1, multiple=1, pack="Loose (bulk)", shipping=US_OK,
         url="https://www.digikey.com/en/products/detail/vishay-dale/RS02B10R00BE12/25879655",
         pros_cons="+ in stock. - price not readable by script.",
         data_status=FEED_VI + ". Price and minimum order not read (digikey.com refuses automated reads)", moq_verified=False,
         checked="2026-12-02 16:23"),
    dict(id="rs-r10", item="R10", supplier="RS Americas (factory order)", role="Fallback (minimum order 100)",
         mpn_listed="RS02B10R00BE12", authorized="Not flagged by FindChips; not established", stock=0,
         price_breaks=[(100, 4.04), (500, 3.72)], moq=100, multiple=100, pack="Bulk", shipping=US_OK,
         url="https://us.rs-online.com/product/vishay-dale/rs02b10r00be12/71331454/",
         pros_cons="- back-order of 100 pieces (USD 404), lead time not shown.",
         data_status=AGG, checked="2026-12-02 16:05"),
    dict(id="avnet-r10", item="R10", supplier="Avnet Americas (factory order)", role="Fallback (minimum order 100)",
         mpn_listed="RS02B10R00BE12", authorized="Yes: flagged authorized by FindChips", stock=0,
         price_breaks=[(100, 14.8421), (300, 12.6364)], moq=100, multiple=100, pack="Bulk", shipping=US_OK,
         url="https://www.avnet.com/americas/product/vishay/rs02b10r00be12/evolve-2089321/",
         pros_cons="- back-order of 100 pieces (USD 1,484), lead time not shown.",
         data_status=AGG, checked="2026-12-02 16:05"),
    # ---- R30
    dict(id="mouser-r30", item="R30", supplier="Mouser Electronics", role="RECOMMENDED",
         mpn_listed="PR02000201000FR500 (same resistor as PR02000201000FA100; reel packaging code)",
         authorized="Yes: returned by Vishay's own distributor inventory search",
         stock=2535, price_breaks=[], price_text="NO PRICE READ (no price for this code could be read anywhere in pieces; the "
                                                  "5000-reel factory price is USD 0.1176 each at Avnet)",
         moq=1, multiple=1, pack="Cut from a 5000 reel (inferred: 2535 in stock is not a whole reel; confirm)", shipping=US_OK,
         url="https://www.mouser.com/en/ProductDetail/Vishay-BC-Components/PR02000201000FR500?qs=TQ%252BPkV%2FoKM8pvwn7qyszKQ%3D%3D",
         pros_cons="+ the only stock of the 1 % copper-lead 100 ohm PR02 at any Vishay distributor; same cart as R10 and F1/F2. "
                   "- price and minimum quantity not readable by script; packaging code differs from the BOM's.",
         data_status=FEED_VI + " (query PR02000201000F*). PRICE AND MINIMUM ORDER NOT VERIFIED: the minimum of 1 is inferred "
                     "from a stock figure that is not a whole reel; if Mouser sells only full 5000-piece reels, the path is "
                     "the 1000-piece back-order (Avnet, about USD 104)", moq_verified=False,
         checked="2026-12-02 16:23"),
    dict(id="avnet-r30", item="R30", supplier="Avnet Americas (factory order)", role="Fallback (minimum order 1000)",
         mpn_listed="PR02000201000FA100", authorized="Yes: flagged authorized by FindChips", stock=0,
         price_breaks=[(1000, 0.104), (2000, 0.096)], moq=1000, multiple=1000, pack="Ammo pack of 1000", shipping=US_OK,
         url="https://www.avnet.com/americas/product/vishay/pr02000201000fa100/evolve-578938/",
         pros_cons="+ the exact order code of the BOM. - back-order of 1000 pieces (USD 104), lead time not shown.",
         data_status=AGG, checked="2026-12-02 16:05"),
    dict(id="newark-r30", item="R30", supplier="Newark (factory order)", role="Fallback (minimum order 1000)",
         mpn_listed="PR02000201000FA100", authorized="Yes: flagged authorized by FindChips", stock=0,
         price_breaks=[], price_text="CAD 0.114 at 1000 as listed by FindChips (US price not read)", moq=1000, multiple=1000,
         pack="Ammo pack of 1000", shipping=US_OK,
         url="https://www.newark.com/vishay/pr02000201000fa100/pr02-1-a1-100r/dp/89W1164",
         pros_cons="- back-order of 1000 pieces.",
         data_status="Stock verified (none), price in CAD only: " + T_FC, checked="2026-12-02 16:05"),
    dict(id="vishay-r30-exact", item="R30", supplier="Any Vishay distributor, exact code PR02000201000FA100",
         role="Not usable (no stock)", mpn_listed="PR02000201000FA100",
         authorized="n/a", stock=0, price_breaks=[], price_text="n/a", moq=1000, multiple=1000, pack="Ammo pack of 1000",
         shipping="n/a", url="https://www.vishay.com/search?query=PR02000201000FA100&type=inv",
         pros_cons="Vishay's inventory search: 'none of our distributors has this part in stock'.",
         data_status=FEED_VI, checked="2026-12-02 16:23"),
    # ---- J1
    dict(id="sager-j1", item="J1", supplier="Sager Electronics", role="RECOMMENDED", mpn_listed="1715747",
         authorized="Yes: flagged authorized by FindChips", stock=3257,
         price_breaks=[(1, 2.00), (100, 1.95), (250, 1.80), (500, 1.70)], moq=1, multiple=1, pack="Single pieces",
         shipping=US_OK, url="https://www.sager.com/product/1715747-phoenix-contact/50942",
         pros_cons="+ US stock, USD price read, single pieces; same cart as SW1.",
         data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="newark-j1", item="J1", supplier="Newark", role="Alternative", mpn_listed="1715747",
         authorized="Yes: flagged authorized by FindChips", stock=1421, price_breaks=[],
         price_text="CAD 3.98 each as listed by FindChips (US price not read)", moq=1, multiple=1, pack="Single pieces",
         shipping=US_OK, url="https://www.newark.com/phoenix-contact/1715747/terminal-block-wire-to-brd-4pos/dp/71C4097",
         pros_cons="+ also stocks SW1 and the jacks (one cart for three items). - FindChips shows its prices in CAD; read the "
                   "US price on the page.",
         data_status=AGG + "; price shown in CAD only", checked="2026-12-02 16:25"),
    dict(id="tme-j1", item="J1", supplier="TME", role="Alternative", mpn_listed="1715747",
         authorized="Yes: flagged authorized by FindChips", stock=307,
         price_breaks=[(1, 2.07), (10, 1.92), (200, 1.64)], moq=1, multiple=1, pack="Single pieces",
         shipping="Ships from Poland by courier; import formalities and duty apply in the USA",
         url="https://www.tme.eu/en/details/mkds1.5_4-5.08/pcb-terminal-blocks/phoenix-contact/1715747/",
         pros_cons="+ price read. - overseas shipment for a 2-dollar part.",
         data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="lcsc-j1", item="J1", supplier="LCSC (C5443561)", role="Alternative (overseas parcel)", mpn_listed="1715747",
         authorized="Stocking distributor; authorization for Phoenix Contact not established", stock=1430,
         price_breaks=[(1, 0.8401), (10, 0.6866), (30, 0.6107), (250, 0.5348)], moq=1, multiple=1, pack="Single pieces",
         shipping="Ships from China by DHL/UPS/FedEx and others; FCA or EXW, the buyer pays US duty and courier fees. Cost to "
                  "California is shown only at checkout (not verified)",
         url="https://www.lcsc.com/product-detail/C5443561.html",
         pros_cons="+ cheapest piece price. - a parcel from China with duty for two cheap lines; authorization not established. "
                   "JLCPCB itself does not ship loose parts ('the parts won't be shipped separately to you').",
         data_status=SUPPLIER + ": lcsc.com product page", price_src="supplier", checked="2026-12-02 16:20"),
    # ---- SW1
    dict(id="sager-sw1", item="SW1", supplier="Sager Electronics", role="RECOMMENDED", mpn_listed="B3F-1000 (maker shown as Aratas)",
         authorized="Yes: flagged authorized by FindChips", stock=18369,
         price_breaks=[(1, 0.2005), (831, 0.194)], moq=1, multiple=1, pack="Single pieces", shipping=US_OK,
         url="https://www.sager.com/product/b3f-1000-aratas/44360",
         pros_cons="+ US stock, USD price read, single pieces; same cart as J1.",
         data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="newark-sw1", item="SW1", supplier="Newark", role="Alternative", mpn_listed="B3F-1000 (maker shown as Aratas)",
         authorized="Yes: flagged authorized by FindChips", stock=38970, price_breaks=[],
         price_text="CAD 0.351 each as listed by FindChips (US price not read)", moq=1, multiple=1, pack="Single pieces",
         shipping=US_OK,
         url="https://www.newark.com/omron-electronic-components/b3f-1000/tactile-switch-round-button-top/dp/36K7138",
         pros_cons="+ largest stock; also stocks J1 and the jacks. - price shown in CAD.",
         data_status=AGG + "; price shown in CAD only", checked="2026-12-02 16:25"),
    dict(id="avnet-sw1", item="SW1", supplier="Avnet Americas", role="Alternative", mpn_listed="B3F-1000 (Aratas, formerly Omron)",
         authorized="Yes: flagged authorized by FindChips", stock=2499, price_breaks=[(1, 0.1578)], moq=1, multiple=1,
         pack="Single pieces", shipping=US_OK,
         url="https://www.avnet.com/americas/product/aratas-%28formerly-omron-components%29/b3f-1000/evolve-3635900/",
         pros_cons="+ lowest US price read. - avnet.com refuses automated reads; check shipping and order minimum at checkout.",
         data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="heilind-sw1", item="SW1", supplier="Heilind Americas", role="Alternative", mpn_listed="B3F-1000 (Aratas America)",
         authorized="Yes: flagged authorized by FindChips", stock=2213, price_breaks=[(1, 0.2104), (900, 0.1832)], moq=1,
         multiple=1, pack="Single pieces", shipping=US_OK, url="https://www.heilind.com/arab3f-1000.html",
         pros_cons="+ US stock, price read.", data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="tme-sw1", item="SW1", supplier="TME", role="Alternative", mpn_listed="B3F-1000 (Aratas)",
         authorized="Yes: flagged authorized by FindChips", stock=8974,
         price_breaks=[(1, 0.20), (5, 0.188), (10, 0.176), (25, 0.167), (50, 0.159)], moq=1, multiple=1, pack="Single pieces",
         shipping="Ships from Poland by courier; import formalities and duty apply in the USA",
         url="https://www.tme.eu/en/details/b3f-1000/microswitches-tact/aratas/",
         pros_cons="- overseas shipment for a 20-cent part.", data_status=AGG, checked="2026-12-02 16:25"),
    dict(id="lcsc-sw1", item="SW1", supplier="LCSC (C93157)", role="Alternative (overseas parcel)", mpn_listed="B3F-1000",
         authorized="Stocking distributor; authorization not established", stock=8650,
         price_breaks=[(5, 0.1004), (50, 0.0784), (200, 0.0673)], moq=5, multiple=5, pack="Multiples of 5",
         shipping="Ships from China; the buyer pays US duty and courier fees; cost shown only at checkout (not verified)",
         url="https://www.lcsc.com/product-detail/C93157.html",
         pros_cons="+ cheapest. - overseas parcel. Do not confuse with C2733592, which is B3F-1100 (five terminals; does not fit).",
         data_status=SUPPLIER + ": lcsc.com product page", price_src="supplier", checked="2026-12-02 16:20"),
    # ---- jacks
    dict(id="rs-jack", item="JACK", supplier="RS Americas (us.rs-online.com)", role="RECOMMENDED",
         mpn_listed="930147000 (listed under Altech Corp)",
         authorized="NOT ESTABLISHED: not flagged by FindChips, and RS's page could not be read. RS is on your list of "
                    "reputable distributors; the listing names Altech Corp as maker, which FindChips also shows on other "
                    "listings of this article number (inference: a US brand label). Confirm on the page",
         stock=100, price_breaks=[(1, 1.09)], moq=1, multiple=1, pack="Single pieces", shipping=US_OK,
         url="https://us.rs-online.com/product/altech-corp/930147000/70975267/",
         pros_cons="+ US stock, single pieces, lowest price read. - only 100 in stock; authorization not established. Check that "
                   "the listing says BU 10 / M6 thread and that nuts are included. If not, or if you want a flagged-authorized "
                   "source: Newark (US stock; read its selling unit) or TME (ships from Poland).",
         data_status=AGG, checked="2026-12-02 16:17"),
    dict(id="tme-jack", item="JACK", supplier="TME", role="Alternative", mpn_listed="930147000 (Hirschmann T&M BU 10)",
         authorized="Yes: flagged authorized by FindChips", stock=1895,
         price_breaks=[(1, 1.17), (25, 1.08), (100, 0.99)], moq=1, multiple=1, pack="Single pieces",
         shipping="Ships from Poland by courier; import formalities and duty apply in the USA",
         url="https://www.tme.eu/en/details/bu10/4mm-banana-sockets/hirschmann-t-and-m/930147000/",
         pros_cons="+ flagged authorized, large stock, price read. - overseas shipment.",
         data_status=AGG, checked="2026-12-02 16:17"),
    dict(id="newark-jack", item="JACK", supplier="Newark", role="Alternative",
         mpn_listed="930147000 (Hirschmann Test and Measurement; described 'Socket, 4mm, Metal, Pk5')",
         authorized="Yes: flagged authorized by FindChips", stock=5107, price_breaks=[],
         price_text="CAD 6.12 at a minimum of 10 as listed by FindChips; 'Pk5' may mean a pack of five. NOT RESOLVED",
         moq=10, multiple=1, pack="Unclear: 'Pk5' in the description", shipping=US_OK,
         url="https://www.newark.com/hirschmann-testmeasurement/930147000/socket-4mm-metal-pk5-bo/dp/24M0854",
         pros_cons="+ largest stock; one cart with J1 and SW1. - the selling unit (single or pack of five) and the US price must "
                   "be read on the page.",
         data_status=AGG + "; selling unit ('Pk5') and US price NOT RESOLVED", checked="2026-12-02 16:17"),
    dict(id="tme-jack-schuetzinger", item="JACK", supplier="TME (other maker: Schuetzinger BU 404 NI)",
         role="Not recommended (second source of the same geometry)", mpn_listed="BU 404 NI",
         authorized="Yes: flagged authorized by FindChips", stock=132, price_breaks=[(1, 1.34), (20, 1.24)], moq=1, multiple=1,
         pack="Single pieces", shipping="Ships from Poland",
         url="https://www.tme.eu/en/details/bu404ni/4mm-banana-sockets/schutzinger/bu-404-ni/",
         pros_cons="Collar 8 mm, nuts 8 mm across flats, maker's hole 6.1 mm: fits, but the maker's minimum panel is 1.5 mm, "
                   "only 0.1 mm under the nominal board. A different part: use only if BU 10 cannot be had, and measure the "
                   "boards first.",
         data_status=AGG, checked="2026-12-02 16:13"),
]

PLANNER_NOTES = [
    ("Parts JLCPCB installs", "111 parts per assembled board (58 BOM rows, file upload/jlcpcb_bom_with_substitutions.csv). They "
                              "are bought by JLCPCB from its own stock as part of the order: nothing to buy here."),
    ("Parts you install", "12 positions per board, 7 different parts: U6, U7, F1, F2, J1, J4-J7, R10, R30, SW1. This workbook."),
    ("A complete device", "123 fitted parts (111 + 12); R14 stays empty by design. One complete device needs one board that "
                          "JLCPCB assembled plus one set of the 12 hand-fitted parts."),
    ("Boards selected (B2)", "The number of boards you will finish = the PCBA quantity of the JLCPCB order (2 to 5). The PCB "
                             "quantity is 5 regardless: with a PCBA quantity below 5 the remaining boards arrive bare, and a bare "
                             "board needs all 123 parts, not only these twelve."),
    ("Spares (B3)", "Extra pieces per ORDER, not per board, for parts that are cheap, easily damaged in forming or soldering, "
                    "or used up in bring-up (a tripped PTC). They are optional: set B3 to No to see the bare need."),
    ("Minimum order", "'To purchase' is the need rounded up to the supplier's minimum order and order multiple. The Flag column "
                      "says so when that is three times the need or more."),
]

NOTES = [
    ("What this workbook is", "The purchasing list for the 12 positions per board that JLCPCB does not fit on the stage1-iv "
                              "board, with the sources looked at, the quantities for 2 to 5 boards, where each part goes, and a "
                              "checklist. Generated by manufacturing/jlcpcb/procurement/scripts/build_workbook.py from "
                              "procurement_data.py; edit the data there if you want the change to survive a rebuild."),
    ("Cells to edit", "Yellow cells with blue text are inputs: 'Quantity Planner'!B2 (boards to complete, 2 to 5) and B3 "
                      "(spares Yes/No). Blue text without fill can be edited too: quantity per board and spares on the Quantity "
                      "Planner, price breaks and minimum orders on the Supplier Comparison (type the price you see on the "
                      "supplier's page into 'Break 1 qty' / 'Break 1 price' and the totals follow), and the Yes/No cells of "
                      "the Ordering Checklist. Everything else is a formula or reference text."),
    ("Data status: SUPPLIER PAGE", "Stock and price were read by a script from the supplier's own page (ti.com, lcsc.com, "
                                   "jlcpcb.com), at the time in 'Checked (UTC)'."),
    ("Data status: AGGREGATOR SNAPSHOT", "Stock and price were read by a script from the FindChips aggregator, which lists "
                                          "the distributor's own figures. The distributor's page itself was not read (the "
                                          "sites refuse automated reads). Treat it as a strong indication, not a confirmed "
                                          "offer: check the page when you order."),
    ("Data status: MAKER STOCK-CHECK FEED", "The stock figure comes from the component maker's own stock-check page (Vishay's "
                                             "inventory search, Bel Fuse's Stock Check panel), which names the distributor. "
                                             "The distributor's page could not be read, so its price and minimum order were "
                                             "not read. Where a labelled reference figure is given (Price basis = REFERENCE, "
                                             "NOT VERIFIED: F1/F2 at Mouser) it IS used in the estimate and shown separately "
                                             "as 'of which reference'. A row with no figure at all (Price basis = NO PRICE "
                                             "READ: R10 and R30 at Mouser) is left out of the total and counted under "
                                             "'Unpriced rows'."),
    ("Data status: NOT VERIFIED", "Neither stock nor price could be read. The link is the product or search page named; "
                                  "check it by hand."),
    ("Minimum order status", "'NOT VERIFIED (inferred)' means the minimum order of 1 is assumed from a stock figure that is "
                             "not a multiple of the factory pack. The Shopping List flags these rows. If the supplier's page "
                             "shows a larger minimum, type it into the Supplier Comparison sheet (column 'Minimum order "
                             "quantity') and the quantities follow."),
    ("Price you type in", "If you type a price into 'Break 1 qty' / 'Break 1 price' on the Supplier Comparison sheet, its "
                          "Price basis changes to ENTERED BY HAND, and the Shopping List totals show it on its own line."),
    ("Recommendation column", "RECOMMENDED = the row used on the Shopping List. Alternative = an in-stock source of the exact "
                              "part (a qualifier in brackets, e.g. overseas, says what to weigh). Fallback = a factory order "
                              "with a large minimum. Not usable = no stock when checked. Not recommended = a different part, "
                              "listed for the record only. The 'Authorized source?' column says separately whether the "
                              "source's authorization was established."),
    ("Authorized source?", "'Flagged authorized by FindChips' is the aggregator's marking. 'Returned by the maker's inventory "
                           "search' means the maker itself lists the distributor. 'NOT ESTABLISHED' means neither. Brokers "
                           "and marketplace sellers that appear in the aggregator are deliberately not listed."),
    ("Order code", "The code to put in the cart. It equals the exact MPN except for R30, which is in stock only under the "
                   "reel code PR02000201000FR500 of the design's PR02000201000FA100 (same resistor; see the sourcing report)."),
    ("Not in this workbook", "Hardware for mounting the jacks in a front panel (a third M6 x 0.75 nut or a spacer per jack). "
                             "The enclosure is not defined in the design; the board-face fit needs only the two nuts "
                             "supplied with each socket."),
    ("Prices", "US dollars, each, before shipping, sales tax and duty. A price break applies from its quantity upward."),
    ("Check time", META["checked_utc"] + ". Re-run procurement/scripts/findchips.py <part number> and "
                   "procurement/scripts/vishay_stock.py on the day you order."),
    ("Companion documents", "component_sourcing_report.md (the reasoning), manual_installation_guide.md (how each part is "
                            "fitted), post_pcba_cleaning_sop.md (cleaning and drying), procurement_validation.md (what was "
                            "checked)."),
]

# ---------------------------------------------------------------------------
# INSTALL: one row per hand-fitted position. x, y = the footprint origin on the
# board (pin 1 for the through-hole parts, the hole centre for a jack).
# validate_procurement.py compares x, y, footprint and the pin nets with the board file.
BC = "docs/bringup_checklist.md"
INSTALL = [
    dict(ref="U6", component="TI INA128P, PDIP-8 (current-sense amplifier)", side="Top", x=97.945, y=43.44,
         footprint="Package_DIP:DIP-8_W7.62mm (2.54 mm pin pitch, rows 7.62 mm apart, 0.8 mm holes)",
         orientation="Notch (pin-1 end) toward the TOP board edge, the edge with R10. Pin 1 is the SQUARE pad, at the top-left "
                     "corner of the footprint, the one nearest R10 pad 1. Pins 1-4 are the row on the jack side, pins 5-8 the row on the J1 side.",
         height="Fully seated: the shoulders of all eight leads on the board. No socket.",
         forming="Leads come splayed: press each row gently against a flat ESD-safe surface until the rows are parallel and "
                 "7.62 mm apart. No other forming.",
         instructions="Step 1. ESD-safe bench. Check the notch against the silkscreen notch before soldering. Tack pins 4 and 8, "
                      "check seating, then solder the rest from the bottom side. Pin 2 (AGND) is in the solid ground pour: larger "
                      "tip, longer dwell. Maker's limit: lead temperature 300 C for 10 s. R11 lies on the bottom between the two "
                      "gain pins (1 and 8): do not bridge it. Before inserting U6: holes 1 to 8 read 35.7 kOhm (R11).",
         checklist=BC + " section 1 'Ground pins in the pours' (U6 pin 2) and 'Flux removal' (RG pins); section 3 first power",
         pads="1 U6_RG1 | 2 AGND (pour) | 3 ISENSE_HI | 4 -15VA | 5 VREF_2V5 | 6 I_SENSE_OUT | 7 +15VA | 8 U6_RG2",
         nets={"1": "/current_sense/U6_RG1", "2": "AGND", "3": "/ISENSE_HI", "4": "-15VA", "5": "VREF_2V5",
               "6": "/I_SENSE_OUT", "7": "+15VA", "8": "/current_sense/U6_RG2"},
         step=1, figure="images/u6_r10_f2_j7.png, images/u6_bottom.png"),
    dict(ref="U7", component="TI INA128P, PDIP-8 (voltage-sense amplifier, gain 1)", side="Top", x=101.17, y=76.92,
         footprint="Package_DIP:DIP-8_W7.62mm (2.54 mm pin pitch, rows 7.62 mm apart, 0.8 mm holes)",
         orientation="Same as U6: notch toward the TOP board edge. Pin 1 is the SQUARE pad at the corner nearest R30. Pins 1-4 "
                     "are the row on the jack side.",
         height="Fully seated on the lead shoulders. No socket.",
         forming="As U6: rows parallel, 7.62 mm apart.",
         instructions="Step 2. As U6. Before inserting it: U7 holes 1 to 8 must read over-range (empty R14 pads). On the bottom "
                      "(solder) side: R13 (40.2 kOhm 0.1 %, fitted) lies between the two pin rows about 3.2 mm from pin 3, and "
                      "the two EMPTY pads of R14 are 3 mm from pins 1 and 8; do not bridge to R13 and keep solder and flux off "
                      "both. The R14 pads stay unpopulated (gain 1). On the top side, R32, R33, D1 and D3 are 2 to 3 mm from "
                      "the pins.",
         checklist=BC + " section 1 'Fit / DNP' (R14 unfitted) and 'Flux removal' (U7 inputs, RG pins, empty R14 pads)",
         pads="1 U7_RG1 | 2 SENSE_M_AMP | 3 SENSE_P_AMP | 4 -15VA | 5 VREF_2V5 | 6 V_SENSE_OUT | 7 +15VA | 8 U7_RG2",
         nets={"1": "/voltage_sense/U7_RG1", "2": "/voltage_sense/SENSE_M_AMP", "3": "/voltage_sense/SENSE_P_AMP", "4": "-15VA",
               "5": "VREF_2V5", "6": "/V_SENSE_OUT", "7": "+15VA", "8": "/voltage_sense/U7_RG2"},
         step=2, figure="images/u7_f1_j5.png, images/u7_bottom.png"),
    dict(ref="R10", component="Vishay Dale RS02B10R00BE12, 10.00 ohm 0.1 % 3 W wirewound (current shunt)", side="Top",
         x=93.75, y=37.0, footprint="Resistor_THT:R_Axial_DIN0614_L14.3mm_D5.7mm_P20.32mm_Horizontal (1.4 mm holes)",
         orientation="Not polarised. Lies parallel to the top board edge, 4.2 mm inside it, between pad 1 (x 93.75) and pad 2 "
                     "(x 114.07). Fit it so that the marking can be read from above.",
         height="Body flat and level, about 1 mm above the board along its whole length (a 1 mm card strip under the body "
                "while soldering).",
         forming="Both leads bent the SAME: 90 degrees, 10.16 mm from the body centre on each side (20.32 mm between the bends). "
                 "Bend outside the maker's 'clean lead' zone (15.80 mm end to end): hold the lead with pliers between the body "
                 "and the bend, never lever against the end cap.",
         instructions="Step 3. Pad 2 (AGND) is in the solid ground pour: larger tip, longer dwell; pad 1 solders normally. "
                      "Inspect both fillets. Symmetry matters electrically (thermal EMF of the two terminations).",
         checklist=BC + " section 1 'R10'; section 2 'TP3 to AGND = 10.0 ohm'; section 8 'R10 thermal EMF'",
         pads="1 ISENSE_HI | 2 AGND (pour)", nets={"1": "/ISENSE_HI", "2": "AGND"},
         step=3, figure="images/u6_r10_f2_j7.png, images/r10_forming.png"),
    dict(ref="R30", component="Vishay PR02 100 ohm 1 % 2 W, copper leads (bought as PR02000201000FR500)", side="Top",
         x=87.75, y=75.7, footprint="Resistor_THT:R_Axial_DIN0411_L9.9mm_D3.6mm_P12.70mm_Horizontal (1.2 mm holes)",
         orientation="Not polarised. Lies parallel to the jack edge: pad 1 at y 75.70 (toward U7), pad 2 at y 63.00 (toward D5).",
         height="Body a full 3 mm above the board (a 3 mm spacer under it while soldering) AND leaning away from U12, i.e. "
                "toward the jack edge.",
         forming="12.70 mm between the bends; the body is up to 10.0 mm long, so each bend starts 0.35 to 1.35 mm from the body. "
                 "Grip the lead with round-nose pliers between the end cap and the bend so the cap takes no force. Reject a part "
                 "whose lacquer cracks at the cap.",
         instructions="Step 4. U12 (photorelay) is on the J1 side of R30, about 1 mm from a centred body: tilt R30 toward the "
                      "jacks. D5 is 3.5 mm beyond pad 2. In a rail fault R30 dissipates up to 1.96 W: nothing may touch its "
                      "body.",
         checklist=BC + " section 1 'R30'; section 2 'R30 pad 1 to pad 2 = 100 ohm' and 'FORCE+ is open'",
         pads="1 F1_MID | 2 FORCE_SW", nets={"1": "/protection/F1_MID", "2": "/protection/FORCE_SW"},
         step=4, figure="images/r30_u12_j4_j6.png, images/r30_forming.png"),
    dict(ref="F1", component="Bel Fuse 0ZRM0010FF1E, PTC 100 mA (output side)", side="Top", x=90.6, y=92.0,
         footprint="Fuse:Fuse_Bourns_MF-RG300 (two 1.0 mm holes, 5.1 mm apart along the board and 1.2 mm offset)",
         orientation="Not polarised. Pad 1 at (90.60, 92.00), pad 2 at (85.50, 90.80): the disc stands across the two holes, "
                     "3 mm inside the bottom board edge, next to J5.",
         height="Upright, up to 13.0 mm tall. Seat it on the kinks of its leads (Bel's Fig. 1 draws kinked leads); if the leads "
                "delivered are straight, leave about 2 mm between the epoxy coating and the board. Never force the coated part "
                "of a lead into a hole.",
         forming="None beyond a slight dress of the leads: the part's own leads are offset 2.2 mm front to back, the holes "
                 "1.2 mm. Do not bend sharply at the body.",
         instructions="Step 5, AFTER the board wash. The maker: 'Avoid contact of PTC device with chemical solvent'. Solder "
                      "with little flux; clean the two joints from the bottom with a damp swab only. Leave the body free "
                      "(practice; Bel's own note asks only to avoid rigid potting).",
         checklist=BC + " section 2 'VO_SENSE (TP2) to R30 pad 1 = F1: 3.0 to 7.5 ohm'",
         pads="1 VO_SENSE | 2 F1_MID", nets={"1": "/VO_SENSE", "2": "/protection/F1_MID"},
         step=5, figure="images/u7_f1_j5.png"),
    dict(ref="F2", component="Bel Fuse 0ZRM0010FF1E, PTC 100 mA (return side)", side="Top", x=85.5, y=44.85,
         footprint="Fuse:Fuse_Bourns_MF-RG300 (two 1.0 mm holes, 5.1 mm apart along the board and 1.2 mm offset)",
         orientation="Not polarised. Pad 1 at (85.50, 44.85), pad 2 at (90.60, 46.05), between J7 and U6.",
         height="As F1.", forming="As F1.",
         instructions="Step 6, AFTER the board wash, as F1. FORCE- runs J7 to F2 to R10. H1 (mounting hole) is 7.7 mm away: fit "
                      "F2 before any standoff.",
         checklist=BC + " section 1 'F2'; section 2 'J7 to TP3 = F2: 3.0 to 7.5 ohm'",
         pads="1 FORCE- | 2 ISENSE_HI", nets={"1": "/protection/FORCE-", "2": "/ISENSE_HI"},
         step=6, figure="images/u6_r10_f2_j7.png"),
    dict(ref="SW1", component="Omron (Aratas) B3F-1000 tactile switch, RESET", side="Top", x=160.0, y=69.04,
         footprint="Button_Switch_THT:SW_PUSH_6mm (four 1.1 mm holes on a 6.5 x 4.5 mm grid)",
         orientation="Fits only two ways, 180 degrees apart, and both are correct: the 6.5 mm pin spacing runs along the board "
                     "(x), the 4.5 mm spacing across. The two pins 6.5 mm apart are joined inside the switch.",
         height="Body flat on the board, all four pins snapped in.",
         forming="None. Do not straighten the pin kinks: they hold the switch for soldering.",
         instructions="Step 7, AFTER the board wash: the switch is not sealed (maker: 'Washing: Not possible'). Maker's hand "
                      "soldering limit: tip 350 C max, 3 s max per pin (for a 1.6 mm single-sided board), at most two solderings "
                      "with 5 minutes between; this applies to the two DGND pins in the pour as well. Little "
                      "flux, applied from the bottom only, so that none creeps into the switch. The two DGND pins are in the "
                      "ground pour.",
         checklist=BC + " section 1 'Before the wash' and 'Ground pins in the pours'; Preparation (clip lead across SW1)",
         pads="1 and 1 (y 69.04): NRST | 2 and 2 (y 73.54): DGND (pour)", nets={"1": "/mcu/NRST", "2": "DGND"},
         step=7, figure="images/sw1.png"),
    dict(ref="J1", component="Phoenix Contact 1715747 (MKDS 1,5/ 4-5,08) terminal block, BENCH SUPPLY", side="Top",
         x=168.87, y=43.3275,
         footprint="TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-4-5.08_1x04_P5.08mm_Horizontal (1.3 mm holes)",
         orientation="Wire-entry openings (the flat face with four square windows) toward the TOP board edge, over the "
                     "'BENCH SUPPLY' legend; the sloped back toward the middle of the board. The block also fits turned round: "
                     "check before soldering. Pin 1 (+15 V) is the square pad nearest the board corner.",
         height="Housing flat on the board along its whole length (pins project 3.5 mm, about 1.9 mm below the board).",
         forming="None.",
         instructions="Step 8, AFTER the board wash (the housing traps liquid). Tack pin 1, check it sits flat and square, then "
                      "pins 2 to 4. Pin 4 (GND) is in the solid ground pour: larger tip, longer dwell. Screws: 0.5 to 0.6 N.m; "
                      "strip wires 7 mm; 26 to 14 AWG.",
         checklist=BC + " section 1 'Before the wash', 'Ground pins in the pours' (J1 pin 4), 'Mechanical' (tighten J1's screws "
                   "before mounting); section 2 (silkscreen order, harness check)",
         pads="1 +15VA (+15V) | 2 -15VA (-15V) | 3 +5V_RAW (+5V) | 4 DGND (GND, pour)",
         nets={"1": "+15VA", "2": "-15VA", "3": "+5V_RAW", "4": "DGND"},
         step=8, figure="images/j1.png"),
]
for _ref, _x, _y, _net, _name, _fig in (
        ("J7", 77.5, 40.5, "/protection/FORCE-", "FORCE-", "images/u6_r10_f2_j7.png"),
        ("J4", 77.75, 55.5, "/protection/FORCE+", "FORCE+", "images/r30_u12_j4_j6.png"),
        ("J6", 77.5, 72.75, "/SENSE-", "SENSE-", "images/r30_u12_j4_j6.png"),
        ("J5", 77.75, 86.5, "/SENSE+", "SENSE+", "images/u7_f1_j5.png")):
    INSTALL.append(dict(
        ref=_ref, component=f"Hirschmann BU 10 (930147000) 4 mm socket, DUT {_name}", side="Top (socket opening up)", x=_x, y=_y,
        footprint="Connector:Banana_Jack_1Pin (one 6.1 mm plated hole in a 10.16 mm round pad on both faces)",
        orientation="Rotationally symmetric. Socket opening on the TOP side; thread, nuts and solder lug below the board.",
        height="Collar on the top pad: 2.5 mm above the board. Thread and lug reach 17.9 mm below the board.",
        forming="None. No washer of any kind: collar (7.5 mm) on the top pad, first nut (8 mm across flats) directly on the "
                "bottom pad, second nut locked against the first.",
        instructions="Step 9, last, on the washed and dried board, dry (no flux, no grease, no thread-locker). Hold the collar "
                     "with the fingers, run nut 1 down with an 8 mm spanner to 0.6 N.m at most (maker's limit), then lock nut 2 "
                     "against it. The collar must not turn on the pad. Not soldered: the joint is the clamped contact on both "
                     "faces of the plated pad. Re-check the nuts after a day.",
        checklist=BC + " section 1 'Jack hardware (J4-J7)'; section 2 'Jacks to AGND, after the jack hardware is tightened'",
        pads=f"1 {_name}", nets={"1": _net}, step=9, figure=_fig + ", images/jack_stack.png"))
INSTALL.sort(key=lambda m: (m["step"], m["ref"]))

# ---------------------------------------------------------------------------
# Jack: the numbers read from the maker's drawing and instruction, used by
# validate_procurement.py to check the part against the board file.
JACK_DRAWING = dict(
    name="Hirschmann T&M BU 10, article 930147000",
    thread="M6 x 0.75",
    thread_major=6.0,          # nominal major diameter, mm (drawing: "M 6x0,75")
    thread_major_min=5.84,     # lower limit of the major diameter, M6 x 0.75 class 6g: standard value, not read from ISO 965 in this work; used for play only
    maker_hole=6.0,            # BA403: drill 6.0 mm for BU 10
    collar=7.5,                # drawing: "o 7,5"
    collar_height=2.5,
    nut_af=8.0,                # BA403: open-end wrench AF 8
    thread_length=17.5, overall=22.0,
    panel_max=11.0,            # data sheet: "till 11 mm wall thickness"
    panel_min=0.0,             # none stated
    torque_max_nm=0.6,         # BA403
    temperature_c=(-25, 100),  # data sheet
)

# ---------------------------------------------------------------------------
# Lowest temperature each part allows for an unpowered drying bake: the maker's
# storage maximum where one is given, otherwise the operating maximum, otherwise
# a process limit the maker states. on_board_at: jlcpcb / stage_a / stage_b.
TEMPERATURE_LIMITS = [
    dict(part="C5-C8 aluminium electrolytics (hot-air drying after cleaning)", max_c=80, on_board_at="jlcpcb",
         basis="Nichicon application guideline: drying air 'should not exceed softening temperature (80 C) of the sleeve'; "
               "category temperature 105 C. Applied to all four as a class rule (Rubycon's and Honor's own texts not found)"),
    dict(part="Y1 Huiyuan HY7680M49SSMDOB2R20", max_c=85, on_board_at="jlcpcb", basis="data sheet: storage -40 to +85 C"),
    dict(part="LED1 Lite-On LTST-C170KGKT", max_c=85, on_board_at="jlcpcb", basis="data sheet: storage -55 to +85 C"),
    dict(part="J3 GCT USB4085-GF-A", max_c=85, on_board_at="jlcpcb",
         basis="drawing: operating -40 to 85 C; no storage temperature stated"),
    dict(part="Y2 Abracon ABLS-8.000MHZ-B2-T", max_c=125, on_board_at="jlcpcb", basis="data sheet: storage -55 to +125 C"),
    dict(part="C17, C18 Kyocera AVX TCJB106M035R0200 (soldered)", max_c=125, on_board_at="jlcpcb",
         basis="data sheet: operating temperature 125 C; storage-life test at 125 C. The 40 C figure applies to drying "
               "unsoldered parts before reflow"),
    dict(part="U12 Toshiba TLP176AM", max_c=125, on_board_at="jlcpcb", basis="data sheet: storage -55 to 125 C"),
    dict(part="U3 OPA2277, U5 OPA547 and the other ICs", max_c=125, on_board_at="jlcpcb",
         basis="TI data sheets: storage 125 C or higher; TI suggests 85 C for 30 min after an aqueous clean (OPA2277)"),
    dict(part="U6, U7 INA128P", max_c=125, on_board_at="stage_a", basis="TI SBOS051G: storage -55 to 125 C"),
    dict(part="R30 Vishay PR02", max_c=155, on_board_at="stage_a", basis="Vishay doc. 28729: upper category temperature 155 C"),
    dict(part="R10 Vishay Dale RS02B", max_c=250, on_board_at="stage_a", basis="Vishay doc. 30204: operating to 250 C"),
    dict(part="F1, F2 Bel 0ZRM0010FF1E", max_c=85, on_board_at="stage_b",
         basis="Bel data sheet: temperature range -40 to 85 C; no storage temperature stated"),
    dict(part="SW1 Omron B3F-1000", max_c=70, on_board_at="stage_b",
         basis="Omron data sheet: ambient operating -25 to +70 C; no storage figure given"),
    dict(part="J1 Phoenix Contact 1715747", max_c=70, on_board_at="stage_b",
         basis="Phoenix Contact: ambient temperature (storage/transport) -40 to 70 C"),
    dict(part="J4-J7 Hirschmann BU 10", max_c=100, on_board_at="stage_b", basis="data sheet: -25 to +100 C"),
]
# The drying the SOP prescribes (degrees C, minutes).
BAKE = dict(after_wash_c=65, after_wash_window=(60, 70), after_wash_min=60, after_stage_b_c=60)
