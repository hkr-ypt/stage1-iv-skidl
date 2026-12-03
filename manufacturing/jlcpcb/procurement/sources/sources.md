# Sources

Every external source used for the procurement, installation and cleaning
documents and for the new sections of the ordering guide. All were read on
**2026-12-02**; times are UTC (the IC data sheets of the cleaning assessment were read in a second pass, 22:54-22:55). "Script" names the tool that read the page;
"browser" means a headless browser rendered it; "search summary" means the
page itself could not be opened and only a search engine's summary was seen,
which is said wherever such a source is used.

Copies of the manufacturers' documents are not stored in the repository
(they are their owners' property); the URL, the document's own revision
date and the access time identify what was read.

## Distributor stock and prices

| Source | URL | Read | Used for |
|---|---|---|---|
| FindChips (distributor aggregator), `scripts/findchips.py` | `https://www.findchips.com/search/<part number>` | 16:05-16:26 | Stock, price breaks, minimum order and product links at Sager, Newark, TME, RS, Avnet, Rochester, Heilind, Powell for INA128P, 1715747, B3F-1000, 930147000, 0ZRM0010FF1E, RS02B10R00BE12, PR02000201000FA100 and their variants. Its pages, read by a script, carry no DigiKey, Mouser or TTI rows |
| Vishay inventory search, `scripts/vishay_stock.py` | <https://www.vishay.com/search?query=RS02B10R00B*&type=inv>, <https://www.vishay.com/search?query=PR02000201000F*&type=inv>, <https://www.vishay.com/search?query=PR02000201000FA100&type=inv> | 16:12, 16:21, 16:23 | Stock of R10 at TTI, Mouser, DigiKey; stock of R30's reel code at Mouser; "none of our distributors has this part in stock" for R30's ammo code |
| Bel Fuse product page, Stock Check panel (OEM Secrets feed) | <https://www.belfuse.com/products/circuit-protection/ptc-resettable-fuses/0zrm0010ff1e> | 16:11 | Stock of F1/F2 at Mouser (3,733), "No Stock" elsewhere; the price list starting at USD 0.65; "partDiscontinued: false" |
| TI part page and store inventory service | <https://www.ti.com/product/INA128/part-details/INA128P> | 16:18-16:26 (script and browser) | INA128P: ACTIVE; "Same as: INA128P.A, INA128PG4"; price breaks; package quantity 50, tube; inventory 4,664; the log-in and purchase-limit notes |
| TI authorized distributors | <https://www.ti.com/distributors> | 16:24 | Arrow, Digi-Key, Mouser named; Rochester "for obsolete or surplus TI semiconductor products" |
| Rochester Electronics | <https://www.rocelec.com/part/01t4w00000PPAbwAAH-INA128P> | 16:25 (browser) | 58,659 in stock; minimum 25 pieces; USD 250 minimum order value |
| LCSC product pages | <https://www.lcsc.com/product-detail/C5443561.html>, `.../C93157.html`, `.../C1348601.html`, `.../C3762076.html`, `.../C2733592.html` | 16:06-16:24 | Stock and prices of J1 and SW1; zero stock of INA128P and 0ZRM0010FF1E; C2733592 is B3F-1100 |
| LCSC help centre | <https://www.lcsc.com/help-center/shipping-delivering/shipping-methods>, `.../shipping-cost-calculation`, `.../customs-duties-taxes` | 16:21-16:25 | Couriers; FCA / EXW terms; the buyer pays duties |
| JLCPCB part pages, `../scripts/jlc_part.py` | `https://jlcpcb.com/partdetail/<code>` | 16:06-16:32, again 21:59 | Assembly stock of every BOM part; zero stock of C1348601 and C3762076 |
| JLCPCB help: global sourcing parts, parts pre-order | <https://jlcpcb.com/help/article/how-to-use-jlcpcb-global-sourcing-parts-service>, <https://jlcpcb.com/help/article/what-is-jlcpcb-parts-pre-order-service> | page copies of 2026-12-02 | "the parts won't be shipped separately to you" |
| Web search results | DigiKey and Mouser product paths for INA128P (the DigiKey .com path is assumed from the .ca/.co.uk/.de results); Aratas / Omron | 16:21-16:25 | Links only, labelled NOT VERIFIED where used. (An Octopart snippet with a price for RS02B10R00BE12 was seen but is not used: it could not be traced to a distributor or quantity) |

Sites that refused automated reads (HTTP 403 or a bot wall), so that
nothing on them could be verified: digikey.com, mouser.com, tti.com,
newark.com, rs-online.com, avnet.com, sager.com, tme.eu, octopart.com,
oemsecrets.com, phoenixcontact.com, staubli.com, caltestelectronics.com,
littelfuse.com.

## Component documents

| Part | Document | URL | Read | Used for |
|---|---|---|---|---|
| U6, U7 | TI INA128/INA129 data sheet SBOS051G (rev. January 2026), including package drawing 4040082/E on its page 41; the same drawing as a separate TI document (linked from the workbook) | <https://www.ti.com/lit/ds/symlink/ina128.pdf>, <https://www.ti.com/lit/ml/mpdi001a/mpdi001a.pdf> | 16:19; 22:07 (the separate drawing was opened and compared) | Grades P and PA; pinout; PDIP dimensions; lead temperature 300 °C / 10 s; storage 125 °C; ESD ratings; the remark on sockets |
| R10 | Vishay Dale RS/NS data sheet, doc. 30204 (27-Apr-2026) | <https://www.vishay.com/docs/30204/rsns.pdf> | 16:04 | Part-number decode; dimensions; clean-lead length; ratings |
| R30 | Vishay PR01/PR02/PR03 data sheet, doc. 28729 (08-Jul-2025) | <https://www.vishay.com/docs/28729/pr010203.pdf> | 16:04, 16:21 | Part-number and packaging tables (A1 / R5); wire types; dimensions; 1 mm minimum height; lacquer and solvent statements; IPA test |
| F1, F2 | Bel Fuse 0ZRM series data sheet (Apr 2023); PCN F250032 | <https://www.belfuse.com/resources/datasheets/circuitprotection/ds-cp-0zrm-series.pdf> | 16:04 | Dimensions; Rmin 3.00 Ω, R1max 7.50 Ω; solvent caution; temperature range; wave profile; ordering codes |
| F1, F2 (alternatives examined, not proposed) | Bel 0ZRR, 0ZRC; Bourns MF-R | belfuse.com, bourns.com data sheets | 16:09 | Rmin 2.50 Ω |
| J1 | Phoenix Contact catalogue sheet "MKDS 1,5/ 4-5,08 - 1715747" (Apr 20, 2023), copy hosted by LCSC | <https://datasheet.lcsc.com/datasheet/pdf/fb88cf20452799b27d03b59867127abf.pdf> | 16:22 | Dimensions and drilling plan; wire-entry face; torque; wire range; temperatures. phoenixcontact.com itself could not be read |
| SW1 | Omron B3F data sheet A070-E1-08; Omron Tactile Switch Safety Precautions A205-E1-04 | <https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf>, <https://omronfs.omron.com/en_US/ecb/products/pdf/precautions_tactile.pdf> | 16:21, 16:23 | Dimensions; internal connections; "Washing: Not possible"; manual soldering 350 °C / 3 s; two solderings; operating temperature |
| J4-J7 | Hirschmann T&M data sheet BU 10, 930147000 (13 Nov 2025), from the maker's site and its English copy at Farnell | <https://www.hirschmann-testmeasurement.com/produkte?tum_article=9301470>, <https://www.farnell.com/datasheets/4799193.pdf> | 16:06, 16:08 | Drawing: collar 7.5 mm, thread M6 x 0.75, 17.5 / 22 mm; 11 mm panel; ratings; temperature |
| J4-J7 | Hirschmann T&M operating instruction BA403 (2026-04-22) | <https://www.hirschmann-testmeasurement.com/tum.download_betriebsanleitung/BA403> | 16:08 | Mounting hole 6.0 mm; wrench AF 8; torque max. 0.6 Nm |
| Jacks examined and not chosen | Hirschmann BUG 10, BO 10, BU 20, BIL 20, BIL 30, PKI 10 A; Schuetzinger BU 403 / 404 / 405, IBU 401; Staubli LB4-R/I; Pomona 3267 | maker pages and distributor-hosted maker sheets (farnell.com/datasheets, static.rapidonline.com, store.comet.bg, valuetronics.com) | 16:06-16:12 | `component_sourcing_report.md` §3 |
| Y1 | Huiyuan 49S-SMD data sheet (LCSC C5265772) | <https://www.lcsc.com/product-detail/C5265772.html> | 16:25-16:32 | Storage -40 to +85 °C; handling note |
| Y2 | Abracon ABLS data sheet (rev. 02.16.2021; LCSC C596837) | <https://www.lcsc.com/product-detail/C596837.html> | 16:25-16:32 | Hermetic; storage -55 to +125 °C |
| C17, C18 | Kyocera AVX TCJ data sheet; "Basic Guidelines for Conductive Polymer Capacitors"; "Technical Summary and Application Guidelines" §6.10; Product Safety Information Sheet | <https://www.kyocera-avx.com/docs/techinfo/Tantalum-NiobiumCapacitors/PolymerGuidelines.pdf>, <https://www.kyocera-avx.com/docs/techinfo/Tantalum-NiobiumCapacitors/TechSumAppGuide.pdf>, <https://www.kyocera-avx.com/docs/techinfo/Tantalum-NiobiumCapacitors/Product_Safety_Information_Sheet.pdf> | 16:27 | MSL 3 and the 40 °C / 168 h rule for unsoldered parts; 125 °C rating; "compatible with most PCB board cleaning systems" |
| C7 (rule applied to C5-C8) | Nichicon application guidelines for aluminium electrolytic capacitors, CAT.8100 | <https://www.nichicon.co.jp/english/series_items/catalog_pdf/e-al_guide.pdf> | 16:28 | Permitted cleaners; 5-minute limit; drying air 80 °C |
| LED1 | Lite-On LTST-C170KGKT data sheet (LCSC C98221) | <https://www.lcsc.com/product-detail/C98221.html> | 16:25-16:32 | Storage 85 °C; alcohol only, under one minute |
| U12 | Toshiba TLP176AM data sheet (2021-05-27; LCSC C5370540) | <https://www.lcsc.com/product-detail/C5370540.html> | 16:25-16:32 | Storage 125 °C; no cleaning section |
| J3 | GCT USB4085 drawing (LCSC C7095263) | <https://www.lcsc.com/product-detail/C7095263.html> | 16:25-16:32 | Operating 85 °C; no sealing or storage figure |
| U3 | TI OPA2277 data sheet SBOS079C | <https://www.ti.com/lit/ds/symlink/opa2277.pdf> | 16:29 | "Cleaning the PCB following board assembly is recommended"; post-cleaning bake |
| U2 | TI REF50 data sheet SBOS410O (Oct 2025) | <https://www.ti.com/lit/ds/sbos410/sbos410.pdf> | 22:55 | MSL 2; ESD ratings; "Solder Heat Shift"; storage 150 °C |
| U4 | TI DAC8552 data sheet (rev. Oct 2006) | <https://www.ti.com/lit/ds/symlink/dac8552.pdf> | 22:54 | MSL 2; ESD warning; storage 150 °C |
| U5 | TI OPA547 data sheet | <https://www.ti.com/lit/ds/symlink/opa547.pdf> | 22:54 | No MSL for the TO-220; storage 125 °C |
| U8 | TI ADS1256 data sheet SBAS288K | <https://www.ti.com/lit/ds/symlink/ads1256.pdf> | 22:54 | MSL 2; ESD warning; storage 150 °C |
| U9 | ST STM32F411xC/xE data sheet DS10314 Rev 8 | <https://www.st.com/resource/en/datasheet/stm32f411re.pdf> | 22:54 | ESD HBM 2000 V, CDM 250 V (LQFP64); storage 150 °C |
| U11 | TI TMUX1101 data sheet SCDS410D | <https://www.ti.com/lit/ds/symlink/tmux1101.pdf> | 22:54 | MSL 1; ESD ±2000 V / ±750 V; storage 150 °C |
| Quartz crystals in general | Jauch, "Quartz Crystal handling notes" | <https://www.jauch.com/downloadfile/68d3a0f469fc5f5c7897638142dae5efd/jauch_document-handlingnotesquartzcrystal.pdf> | 16:30 | "Ultrasonic cleaning should be avoided ..." |

## JLCPCB: ordering, cleaning, testing

| Source | URL | Read | Used for |
|---|---|---|---|
| Quote page and its public script files | <https://cart.jlcpcb.com/quote>; `https://assets.jlcpcb.com/web-resources/shop-cart-static/js/eb056c46b8b576222a28.js`, `.../5169c5b29f1776bb85e7.js`; English string tables | 16:20-16:25, 16:34 | Text-box limits (200 / 500); the remark dialog and its attachments; the upload control for advanced options; one single-choice list per advanced option; Gold Thickness buttons and default; the "not available for SMT assembly" notice; the confirmation dialogs and "Do not confirm automatically" |
| The page's Board Cleaning help text | supplied by the owner in the task (it is delivered when the page is used and is not in the static files) | - | The three choices, prices, the list of sensitive parts |
| Help: surface finish | <https://jlcpcb.com/help/article/jlcpcb-surface-finish> ("Last updated on Nov 10, 2026") | page copy of 2026-12-02 | Nickel about 3-6 µm; gold 1 or 2 microinches |
| Help: extra charges | <https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra> | page copy | Gold-area surcharge above 30 % |
| News: OSP finish | <https://jlcpcb.com/news/jlcpcb-pcb-osp-finish> | 16:42 | ENIG premium |
| Help: PCB surface finish (OSP) | <https://jlcpcb.com/help/article/pcb-surface-finish-why-osp> | page copy of 2026-12-02 (first pass) | OSP "requires prompt use"; second side "soldered immediately" |
| Help: personalized services, item 14 | <https://jlcpcb.com/help/article/jlcpcb-supported-personalized-services> | page copy | PCBDOC for EasyEDA, ODB++ for other software |
| Help: SMT inspection and testing capabilities | <https://jlcpcb.com/help/article/smt-inspection-and-testing-capabilities> | page copy | What the assembled-board flying probe tests; when |
| Help: lead-time overview; review before payment; functional test | <https://jlcpcb.com/help/article/smt-service-lead-time-overview>, <https://jlcpcb.com/help/article/review-before-payment-service-for-pcba-orders>, <https://jlcpcb.com/help/article/functional-test-service> | page copies | Review of advanced options; fees shown before payment |
| Assembly terms; conformal coating | <https://jlcpcb.com/help/article/Terms-and-Conditions-of-JLCPCB-Assembly-Service>, <https://jlcpcb.com/help/article/conformal-coating-spray-service> | page copies | "by default we do not wash the boards"; "Board cleaning: $0.16/pc" |
| Capabilities | <https://jlcpcb.com/capabilities/pcb-assembly-capabilities>, <https://jlcpcb.com/capabilities/pcb-capabilities> | page copies; 16:38 | Standard PCBA: surface finish "No limit" |
| JLCPCB blog (secondary) | <https://jlcpcb.com/blog/hard-gold-pcb-finish>, `.../the-guide-to-flying-probe-testing`, `.../preventing-black-pad-defects-enig-pcb`, `.../pcb-cleanliness-professional-manufacturing` | 16:20-16:42 | Wear of thin ENIG gold; hidden joints; general background |

## Standards and process literature

| Source | URL | Read | Used for |
|---|---|---|---|
| IPC-4552 with Amendments 1 and 2, IPC's published extract | <https://www.electronics.org/TOC/IPC-4552wAm-1-2.pdf> | 16:38 | Nickel 3-6 µm; gold minimum 0.05 µm, or 0.04 µm by exception |
| G. Milad (co-chair, IPC plating subcommittee), "The IPC Surface Finish Specifications", PCB007, Sept 2021 | <https://iconnect007.com/index.php/article/129297/the-plating-forum-the-ipc-surface-finish-specifications/129300?skin=pcb> | 16:38 | Rev A / Rev B gold window 0.04-0.10 µm and why. IPC-4552A and B themselves were not read (previews refused) |
| MacDermid Enthone, SMTA International 2017 | <https://smtnet.com/library/files/upload/Achieving-A-Successful-ENIG-Finished-PCB-Under-Revision-A-Of-IPC-4552-SMTAI-2017-Paper.pdf> | 16:38 | Confirms the Rev A limits |
| Atotech, "Why Gold Layer Thickness in ENIG Matters for Soldering", I-Connect007, 7 Feb 2023 | <https://iconnect007.com/index.php/article/135090/why-gold-layer-thickness-in-enig-matters-for-soldering/135093?skin=pcb> | 16:42 | Porosity, nickel oxide and wetting against gold thickness |
| Sandia National Laboratories, SAND2022-12213J | <https://www.osti.gov/pages/servlets/purl/1889394> | 16:39 | The 3 % by weight gold-embrittlement threshold |
| CircuitNet expert panels | <https://www.circuitnet.com/experts/40058.html>, <https://www.circuitnet.com/experts/40026.html> | 16:30 | Partial cleaning of no-clean residue; white residue; IPA grade. Expert opinion, not a standard |
| US patent 5,651,834 | <https://patents.google.com/patent/US5651834/en> | 16:30 | "CO2 cleaning usually results in electrostatic discharge" |
| Dry-ice cleaning, equipment and PCBA vendors | <https://www.kingshengpcba.com/contact/blog/dry-ice-cleaning.html>, <https://www.yjco2.com/info/can-dry-ice-blasting-remove-flux-from-pcb-102925914.html> | 16:30 | How the process works; vendors' claims, marked as such |
| A customer's account of dry-ice damage at JLCPCB | a Reddit thread, seen only as a search summary | 16:29 | Mentioned once, as unverified |
| Toshiba photocoupler handling guidance | search summary only (toshiba.com refused the read) | 16:29 | Not used as a fact |
| Patents related to US 5,651,834 (ionisers alone insufficient) | search summary only | 16:30 | Mentioned once, as unverified |

## Repository sources

`stage1_iv.kicad_pcb` (positions, pads, nets, footprints),
`docs/bringup_checklist.md` (assembly order, mounting heights, check
values), `docs/final_audit.md`, `docs/final_corrections.md`,
`DESIGN_DOCUMENT.md`, `component_manifest.md`.
