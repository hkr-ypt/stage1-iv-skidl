# Sources for the PCBWay package

All PCBWay pages were read on **2026-12-11** (UTC) without logging in. Makers'
documents on cleaning, soldering and the parts themselves are listed in the
JLCPCB package: `../jlcpcb/procurement/sources/sources.md` (read
2026-12-02). Nothing was sent to PCBWay.

The capture supplied by the owner: a 3-page PDF print of
`https://www.pcbway.com/QuickOrderOnline.aspx` dated 12/11/26, 7:24 AM, with
the Gerber archive already uploaded and Assembly Service ticked.

## The quote page itself

| URL | Used for |
|---|---|
| https://www.pcbway.com/QuickOrderOnline.aspx | Every field, option and default; the tooltips of each field; the "More" sections (PCB customised options, assembly Other Parameters and Customised Services); the text-box limits (`maxlength="500"` on the sensitive-parts box; the script's 600-character check on "Other special request" and "Detailed information of assembly"; `maxlength="200"` on the PO number fields); the two upload messages ("please check" / "please input"); the gold-thickness choices 1U"/2U"/3U" |
| https://www.pcbway.com/img/js/online.js | The page script: the 600-character checks |
| https://www.pcbway.com/img/images/pcbway/Sample_BOM_PCBWay.xlsx | PCBWay's BOM template (column names, "DNS" and "thru-hole" Type values) |
| https://www.pcbway.com/img/images/pcbway/a-sample-of-PCBWay-Centroid-File.txt | PCBWay's centroid sample (column layout) |

## PCB fabrication

| URL | Used for |
|---|---|
| https://www.pcbway.com/capabilities.html | Trace/space, drill range (to 6.0 mm, larger milled), via ring 0.15 mm, component-hole ring classes, PTH ±0.08 mm, silkscreen 0.15 mm / 0.8 mm, free flying-probe test of bare boards, HASL limits |
| https://www.pcbway.com/pcb_prototype/PCB_Manufacturing_Tolerances.html | Older tolerance table: extra charge for holes under 0.3 mm or over 6.3 mm (conflicts with capabilities.html, which says under 0.2 mm or over 6 mm); cited only to explain the hole-surcharge wording |
| https://www.pcbway.com/helpcenter/ordering_parameter_instruction/What_is_the_Min_Track_Spacing_for_1oz__2oz__3oz__Copper_weight_.html | Track/space process classes |
| https://www.pcbway.com/helpcenter/Engineering_Questions/Why_is_production_PCB_compensation_necessary.html | IC pad spacing "should not be less than 0.15mm" |
| https://www.pcbway.com/pcb_prototype/PCB_Design_Rule_Check.html | PCBWay's KiCad DRC rules file; "6 mil or above to save costs" |
| https://www.pcbway.com/helpcenter/Engineering_Questions/limited_holes_spacing.html | Hole spacing 0.45 mm (PTH, different nets) |
| https://www.pcbway.com/pcb_prototype/Plated_through_slots.html | Plated slots ≥ 0.5 mm |
| https://www.pcbway.com/helpcenter/drill_hole_or_via_issues/min_non_plated_holes.html | NPTH ≥ 0.45 mm |
| https://www.pcbway.com/helpcenter/board_outline_issues/The_distance_between_the_trace_and_board_outline_is_less_than_0_20mm.html | Copper and holes to the outline |
| https://www.pcbway.com/pcb_prototype/PCB_Solder_mask.html | Mask dam 0.19 mm (green) / 0.22 mm (others); suggested mask clearance |
| https://www.pcbway.com/helpcenter/Engineering_Questions/Spacing_between_silkscreen_and_openings.html | Legend at least 0.15 mm from openings |
| https://www.pcbway.com/blog/PCB_Manufacturing_Information/What_is_the_Purpose_of_Nickel_Plating_on_PCB_.html | IPC-4552 gold 2-5 µ" as quoted by PCBWay |
| https://www.pcbway.com/blog/help_center/Notes_of_Product_No_on_Your_PCB_78d5a03c.html | Product number: default placement, removal, "WayWayWay" |
| https://www.pcbway.com/helpcenter/generate_gerber/Gerber_File_Extension_from_Different_Software.html | Accepted Gerber forms |
| https://www.pcbway.com/helpcenter/checkingorders/Why_the_order_shows__Engineer_Question_.html | Engineering questions hold the order |
| https://www.pcbway.com/faq-of-pcb.html | Rails when copper is within 3.5 mm of the edge |
| https://www.pcbway.com/blog/Activities/PCBWay_KiCad_Black_Friday_Christmas_Joint_Promotion_fe9be157.html | The KiCad-plugin discount |
| https://www.pcbway.com/blog/News/PCBWay_Plug_In_for_KiCad_3ea6219c.html | What PCBWay's KiCad plugin does |

## Assembly: files, flow, sourcing

| URL | Used for |
|---|---|
| https://www.pcbway.com/assembly-file-requirements.html | BOM, Gerber and centroid requirements; extra documents "strongly recommend[ed]"; e-mail route with the order number |
| https://www.pcbway.com/smt_ordering_guide.html | BOM file types; THT designators may be left out of the centroid; polarity marks |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/How_long_can_I_get_quotation_after_BOM_is_uploaded_.html | Required BOM columns |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Common_factors_that_affect_the_efficiency_of_Assembly_service_.html | BOM consistency rules; special requirements PCBWay accepts (purchase but do not solder; DNP/DNS; gap between part and board; no ultrasonic) |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Will_you_recommend_substitutes_when_you_quote_.html | Substitutes column; no substitute without approval |
| https://www.pcbway.com/helpcenter/SMT_Engineering_Questions/If_we_have_some_pads_that_not_soldered_by_you_and_do_not_need_paste__what_should_we_do_.html | No paste opening on pads not to be soldered (R14) |
| https://www.pcbway.com/helpcenter/SMT_Engineering_Questions/What_should_I_do_to_change_gerber_file__parts_and_BOM_during_soldering_.html | Marking DNP parts |
| https://www.pcbway.com/helpcenter/Assembly_files_problems/Top_13_suggestions_for_solving_PCB_Assembly_files_problems.html | One centroid file per side; designator counts |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_files_are_requested_for_assembly_production_.html | Centroid fields, mm |
| https://www.pcbway.com/blog/help_center/Generate_Position_File_in_Kicad.html | Place-file origin at the board's lower-left corner |
| https://www.pcbway.com/helpcenter/generate_gerber/How_to_Export_Gerber__BOM__and_Pick_and_Place_Files_in_KiCad_9_0.html | KiCad CSV position files accepted |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/How_to_Upload_PCB_Assembly_PCBA__Inquiry.html | Upload page after Save to Cart; quotation by e-mail in 1-2 working days |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Assembly_cost_will_be_showed_after_submit_order_is_components_cost_included_.html | Online price excludes components |
| https://www.pcbway.com/helpcenter/Findproducts/Common_Questions_About_PCBWay_Orders_and_Status.html | Review statuses |
| https://www.pcbway.com/helpcenter/SMT_Engineering_Questions/Why_the_PTH_parts_do_not_solder_on_PCB_when_checking_sample_pictures_.html | Sample photos with through-hole parts placed, not soldered |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/When_can_you_ship_out_the_assembled_pcbs_after_sample_photos_confirmation_.html | About 3 working days after the photos |
| https://www.pcbway.com/pcb_prototype/Electronic_Components.html | Sourcing: local suppliers first, then Digi-Key, Mouser, Farnell, Arrow, Avnet; 5-10 working days for imports |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Why_the_unit_cost_of_components_is_higher_than_suppliers_such_as_Digiky_.html | What the quoted part prices include |
| https://www.pcbway.com/assembly-special-remind.html | Leftover parts not returned unless asked (superseded: PCBWay's sales reply of 2026-12-14 says unused parts are not returned and parts are not shipped loose); panel and rail rules |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_are_the_requests_on_pcb_for_assembly_by_machine_.html | Rails and fiducials for machine assembly |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Can_you_choose_to_have_different_quantity_for_PCB_and_assembled_boards_respectively_.html | PCB quantity at least the assembly quantity |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/How_to_input_the_number_of_unique_parts_.html | "Other Parameters" definitions |
| https://www.pcbway.com/blog/PCB_Design_Layout/How_to_Get_29_PCB_Assembly_and_Meet_the_Requirements_e334dbde.html | The USD 29 assembly offer and its limits |
| https://www.pcbway.com/assembly-faq.html | IPC-A-610 Class 2; RoHS and leaded |

## Assembly: process, cleaning, tests

| URL | Used for |
|---|---|
| https://www.pcbway.com/assembly-process.html | Process steps, including "12. Washing and Drying"; packing on request |
| https://www.pcbway.com/blog/PCB_Basic_Information/PCB_Cleaning_1bf769ec.html | "our factory primarily uses rosin-based flux"; "The main cleaning methods include ultrasonic cleaning and alcohol brushing" |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Do_you_make_assembly_manually_or_by_machine_.html | Prototypes usually soldered by hand |
| https://www.pcbway.com/oem/quality-control.html | Published solder-paste materials (Senju M705, Alpha OM-340); inspection equipment; humidity indicator cards on request |
| https://www.pcbway.com/pcb_prototype/SMT_Assembly_Capabilities.html | SPI, AOI, first-sample tester |
| https://www.pcbway.com/assembly-capabilities.html | Leaded and lead-free; lead time |
| https://www.pcbway.com/helpcenter/ordering_parameter_instruction/Flying_Probe_Test.html | What the assembled-board flying-probe test checks |
| https://www.pcbway.com/pcb_prototype/Electronic_test___probe_test.html | Probe marks, leads |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Can_you_do_test_after_assembly__What_documents_should_I_offer_.html | Function test needs the customer's method |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_document_is_needed_for_IC_program_.html | Firmware loading |
| https://www.pcbway.com/pcb_prototype/PCB_Shelf_Life.html | MSL parts may need baking |
| https://macdermidalpha.com/sites/default/files/2024-11/ALPHA-OM-340-SDP-TDS-GL-EN-09Sep2024.pdf | OM-340 is "a lead-free, no-clean solder paste" |

## Read 2026-12-14 (reply to quotation T-2Y4W1214178A)

| URL | Used for |
|---|---|
| https://www.pcbway.com/terms_service.html | Effective 2026-12-08: "PCBWay does not provide standalone electronic component sales" (no loose parts) |
| https://www.pcbway.com/pcb_prototype/Electronic_Components.html | "All components are procured exclusively from authorized distributors"; supplier named by the customer accepted; no substitutes without approval |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/Can_we_buy_components_from_specific_supplier_or_provide_link_for_purchasing_.html | "please remark the supplier name or include the link in the BOM" |
| https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_issues_should_be_paid_attention_to_for_customer_supplied_components_.html | Customer-supplied parts: marking, packing, overage, shipping and customs at the customer's cost |
| https://www.pcbway.com/blog/Engineering_Technical/Brief_Introduction_of_PCB_Cleaning_Technologies.html | PCBWay (2018): ultrasonic "may cause internal damage to the components (such as crystal vibration, etc.)" |

Distributor pages (Digi-Key, TME, LCSC, TI.com) and the Y1 data sheets read that day are listed with their figures in `quote_reply/research_2026-12-14.json`.

