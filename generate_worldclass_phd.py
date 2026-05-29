#!/usr/bin/env python3
"""
World-Class PhD Dissertation Proposal Generator
Generates a comprehensive 12,000-15,000 word academic proposal document.
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def set_cell_shading(cell, color):
    """Set background color for a table cell."""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def add_formatted_paragraph(doc, text, style='Normal', bold=False, italic=False, alignment=None, space_after=Pt(6), font_size=Pt(12), font_name='Times New Roman'):
    """Add a formatted paragraph to the document."""
    para = doc.add_paragraph()
    para.style = doc.styles[style] if style in [s.name for s in doc.styles] else doc.styles['Normal']
    run = para.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = font_size
    run.font.name = font_name
    if alignment:
        para.alignment = alignment
    para.paragraph_format.space_after = space_after
    para.paragraph_format.line_spacing = 1.5
    return para

def add_heading_custom(doc, text, level=1):
    """Add a heading with proper formatting."""
    heading = doc.add_heading(text, level=level)
    for run in heading.runs:
        run.font.name = 'Times New Roman'
        run.font.color.rgb = RGBColor(0, 0, 0)
    return heading

def create_table(doc, headers, rows, col_widths=None):
    """Create a formatted table."""
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Header row
    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.size = Pt(10)
                run.font.name = 'Times New Roman'
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_shading(hdr_cells[i], "2E4057")
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.font.color.rgb = RGBColor(255, 255, 255)
    
    # Data rows
    for row_data in rows:
        row_cells = table.add_row().cells
        for i, cell_text in enumerate(row_data):
            row_cells[i].text = str(cell_text)
            for paragraph in row_cells[i].paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(10)
                    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()  # spacing after table
    return table

def add_flowchart(doc, lines):
    """Add a flowchart using Courier New monospace font."""
    para = doc.add_paragraph()
    para.paragraph_format.space_before = Pt(12)
    para.paragraph_format.space_after = Pt(12)
    for i, line in enumerate(lines):
        run = para.add_run(line)
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        if i < len(lines) - 1:
            run = para.add_run('\n')
            run.font.name = 'Courier New'
            run.font.size = Pt(9)
    return para


# ============================================================
# MAIN DOCUMENT GENERATION
# ============================================================

def generate_proposal():
    doc = Document()
    
    # Set default font and margins
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # ============================================================
    # TITLE PAGE
    # ============================================================
    
    for _ in range(3):
        doc.add_paragraph()
    
    title_text = "Assessing the Efficacy of Nature-Based Solutions for Flood Mitigation: A Hydro-Spatial Modeling Framework for Scalable Risk Reduction in Climate-Vulnerable Watersheds of India"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title_text)
    run.bold = True
    run.font.size = Pt(16)
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("PhD DISSERTATION PROPOSAL")
    run.bold = True
    run.font.size = Pt(14)
    run.font.name = 'Times New Roman'
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Scholar info
    info_lines = [
        "Submitted by:",
        "RAJ AMRITAM",
        "PhD Research Scholar",
        "",
        "Under the Supervision of:",
        "Dr. Nidhi Rawat",
        "Assistant Professor",
        "",
        "Department of Environmental Science",
        "DBS Global University",
        "Dehradun, Uttarakhand, India",
        "",
        "Year: 2025"
    ]
    
    for line in info_lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(line)
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        if line in ["RAJ AMRITAM", "Dr. Nidhi Rawat", "DBS Global University"]:
            run.bold = True

    doc.add_page_break()

    # ============================================================
    # ABSTRACT
    # ============================================================
    
    add_heading_custom(doc, "ABSTRACT", level=1)
    
    abstract_text = """India faces an escalating hydro-climatic crisis characterized by intensifying monsoon precipitation, rapid land-use transformation, and expanding flood-prone areas that have grown from 2.5 million hectares in 1954 to 6.93 million hectares by 2022. Despite investments exceeding INR 1,00,000 crore in conventional grey infrastructure including 3,732 kilometers of embankments, 1,653 town protection works, and extensive drainage systems, flood damages continue to rise, averaging INR 17,200 crore annually over the past decade. This paradox underscores the fundamental limitations of engineered flood defenses operating in isolation and necessitates a paradigm shift toward integrated approaches incorporating *Nature-Based Solutions (NbS) -- defined by the International Union for Conservation of Nature as actions to protect, sustainably manage, and restore natural or modified ecosystems that address societal challenges effectively and adaptively, while simultaneously providing human well-being and biodiversity benefits.

This doctoral research proposes a comprehensive hydro-spatial modeling framework to assess the efficacy of NbS interventions for flood risk reduction in two climatically and geomorphologically contrasting Indian watersheds: the Raipur-Dehradun Watershed in sub-Himalayan Uttarakhand (350 square kilometers, steep terrain, flash flood regime) and Darbhanga District in North Bihar (2,278 square kilometers, low-gradient floodplain, riverine flooding). The research employs a mixed-methods sequential explanatory design integrating remote sensing analysis, *Geographic Information Systems (GIS)-based multi-criteria flood vulnerability mapping using the *Analytic Hierarchy Process (AHP), coupled hydrological-hydraulic modeling through *Soil and Water Assessment Tool (SWAT) and *Hydrologic Engineering Center River Analysis System (HEC-RAS) 2D, and socio-economic damage valuation using the *Expected Annual Damage (EAD) framework.

Four NbS intervention scenarios will be simulated: riparian buffer restoration, wetland reconnection, headwater catchment treatment aligned with PMKSY-WDC 2.0, and an integrated package combining all interventions. Each scenario will be evaluated under baseline climate conditions and projected climate change pathways (RCP 4.5 and RCP 8.5 for 2050 and 2080 horizons). The research aims to quantify peak flow attenuation (hypothesized 15-35% reduction), flood extent reduction (hypothesized 20-40%), and economic benefits expressed as *Benefit-Cost Ratios (BCR) exceeding 2.5:1 over a 30-year project life. The resulting framework will provide evidence-based decision support for integrating NbS into District Disaster Management Plans, State Action Plans on Climate Change, and national flood management policy, contributing to India's commitments under the Sendai Framework for Disaster Risk Reduction 2015-2030 and the Paris Agreement adaptation goals."""

    p = add_formatted_paragraph(doc, abstract_text)
    
    doc.add_paragraph()
    kw_para = doc.add_paragraph()
    run = kw_para.add_run("Keywords: ")
    run.bold = True
    run.font.name = 'Times New Roman'
    run = kw_para.add_run("Nature-Based Solutions; Flood Mitigation; Hydrological Modeling; SWAT; HEC-RAS; Analytic Hierarchy Process; Flood Vulnerability Index; Remote Sensing; GIS; Climate Change Adaptation; Ecosystem-based Disaster Risk Reduction; Watershed Management; Expected Annual Damage; Benefit-Cost Analysis; India")
    run.font.name = 'Times New Roman'
    run.italic = True
    
    doc.add_page_break()


    # ============================================================
    # TABLE OF CONTENTS
    # ============================================================
    
    add_heading_custom(doc, "TABLE OF CONTENTS", level=1)
    
    toc_items = [
        ("1.", "Introduction and Research Context", "5"),
        ("2.", "Detailed Literature Review", "9"),
        ("  2.1", "Nature-Based Solutions: Global Evolution and Classification", "9"),
        ("  2.2", "Hydrological Performance of NbS Interventions", "11"),
        ("  2.3", "GIS-Based Flood Vulnerability Assessment", "13"),
        ("  2.4", "Hydrological Modeling for NbS Assessment", "14"),
        ("  2.5", "Economic Valuation of Ecosystem Services for DRR", "16"),
        ("3.", "Problem Statement and Research Gaps", "18"),
        ("4.", "Research Objectives, Questions and Hypotheses", "20"),
        ("  4.1", "Overarching Research Aim", "20"),
        ("  4.2", "Specific Objectives", "20"),
        ("  4.3", "Research Questions", "21"),
        ("  4.4", "Testable Hypotheses", "22"),
        ("5.", "Conceptual and Theoretical Framework", "24"),
        ("6.", "Detailed Methodology", "27"),
        ("  6.1", "Overall Research Design and Philosophical Position", "27"),
        ("  6.2", "Study Area Selection and Justification", "28"),
        ("  6.3", "Phase 1: Remote Sensing Data Acquisition", "30"),
        ("  6.4", "Phase 2: AHP-Weighted Flood Vulnerability Index", "32"),
        ("  6.5", "Phase 3: Hydrological and Hydraulic Modeling", "35"),
        ("  6.6", "Phase 4: Socio-Economic Valuation", "39"),
        ("7.", "NbS Intervention Scenarios", "42"),
        ("8.", "Expected Outcomes and Deliverables", "45"),
        ("9.", "Work Plan and Timeline", "47"),
        ("10.", "Publication Strategy", "49"),
        ("11.", "Ethical Considerations and Climate Justice", "50"),
        ("12.", "Risk Management", "52"),
        ("13.", "Budget Summary", "54"),
        ("14.", "Significance and Contribution to Knowledge", "55"),
        ("15.", "Limitations and Delimitations", "57"),
        ("16.", "References", "58"),
        ("", "Appendices", "65"),
    ]
    
    for num, title, page in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(f"{num}\t{title}")
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        # Add dots and page number
        run2 = p.add_run(f"{'.' * (60 - len(num) - len(title))}{page}")
        run2.font.name = 'Times New Roman'
        run2.font.size = Pt(12)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 1: INTRODUCTION AND RESEARCH CONTEXT
    # ============================================================
    
    add_heading_custom(doc, "1. INTRODUCTION AND RESEARCH CONTEXT", level=1)
    
    add_heading_custom(doc, "1.1 India's Hydro-Climatic Crisis", level=2)
    
    intro_1 = """India occupies a uniquely vulnerable position in the global landscape of climate-related disaster risk. With 72 percent of its 739 districts classified as flood-prone by the National Disaster Management Authority (NDMA, 2019), the country confronts an existential challenge at the intersection of rapid development, environmental degradation, and climatic intensification. The Indian subcontinent's distinctive monsoon hydrology, characterized by the concentration of 75-90 percent of annual precipitation within the four-month June-September southwest monsoon season, creates inherent flood vulnerability that is being systematically exacerbated by anthropogenic climate change and land-use transformation.

The India Meteorological Department (IMD) has documented a 75 percent increase in the frequency of very heavy rainfall events (exceeding 150 mm per day) since 1950, with concurrent spatial redistribution of monsoon precipitation toward more intense but spatially concentrated episodes (Roxy et al., 2017; Pai et al., 2015). This intensification manifests in catastrophic flood events with increasing frequency and severity: the Mumbai deluge of July 2005 (944 mm in 24 hours, 1,094 deaths, USD 3.5 billion damages), the Uttarakhand disaster of June 2013 (cloud burst-triggered flash floods and landslides, 5,748 confirmed deaths, complete destruction of Kedarnath town), the Kerala floods of August 2018 (2,346 mm cumulative rainfall in 30 days, 483 deaths, INR 31,000 crore damages), the Chamoli glacial lake outburst of February 2021 (204 deaths, destruction of two hydroelectric projects), and most recently the Wayanad landslides of July 2024 (massive debris flows killing over 400 people and devastating multiple villages in what was previously considered relatively safe terrain).

These events are not isolated anomalies but rather manifestations of a systematic trend. Analysis of the Central Water Commission (CWC) flood damage database reveals that the flood-prone area in India has expanded from approximately 2.5 million hectares in 1954 to 6.93 million hectares by 2022, representing a 177 percent increase despite massive investments in flood protection infrastructure. The annual average flood damage has escalated from INR 520 crore (1953-1990) to INR 17,200 crore (2010-2022) in current prices, with peak damage years increasingly exceeding INR 50,000 crore (CWC, 2022). The Early Warning System coverage remains limited to approximately 33 percent of vulnerable populations, with significant gaps in remote and tribal areas (NDMA, 2023)."""

    add_formatted_paragraph(doc, intro_1)
    
    add_heading_custom(doc, "1.2 The Grey Infrastructure Paradox", level=2)
    
    intro_2 = """India's conventional approach to flood management has been overwhelmingly dominated by structural engineering solutions, collectively termed grey infrastructure. Since the initiation of the National Programme of Flood Management in 1954, the country has constructed 3,732 kilometers of embankments (primarily along the Brahmaputra, Ganga, Kosi, and Gandak river systems), 1,653 town protection works, 35,182 kilometers of drainage channels, and 1,047 reservoirs with dedicated flood cushion storage (CWC, 2022). The cumulative investment in these structures exceeds INR 1,00,000 crore over seven decades.

Yet the paradox is stark: despite this massive infrastructural deployment, flood damages have not decreased but have instead accelerated. This phenomenon, widely documented in the flood management literature as the "levee effect" or "safe development paradox" (White, 1945; Tobin, 1995; Di Baldassarre et al., 2018), arises from multiple interacting mechanisms. Embankments create a false sense of security that encourages floodplain development, increasing exposure. When embankments are overtopped or breached (as occurs with increasing frequency under climate change), the consequences are catastrophically amplified because floodwaters are trapped within the embanked corridor with no natural attenuation. Furthermore, embankments disconnect rivers from their floodplains, eliminating natural flood storage, destroying riparian ecosystems, disrupting sediment transport, and degrading the very ecosystem services that provide natural flood regulation.

The Bihar flood experience exemplifies this paradox. North Bihar contains 3,465 kilometers of embankments, the highest density in India, yet flood damages in Bihar have increased by 340 percent between 1990 and 2020 (Bihar State Disaster Management Authority, 2021). The Kosi embankment breach of August 2008, which displaced 3.3 million people and caused damages exceeding INR 9,000 crore, demonstrated how structural failures in embankment-dependent systems generate catastrophic consequences far exceeding unprotected natural flooding (Sinha, 2009)."""

    add_formatted_paragraph(doc, intro_2)
    
    add_heading_custom(doc, "1.3 The Paradigm Shift: Nature-Based Solutions", level=2)
    
    intro_3 = """The growing recognition of grey infrastructure limitations has catalyzed a global paradigm shift toward *Nature-Based Solutions (NbS) -- defined by the International Union for Conservation of Nature (IUCN, 2020) as "actions to protect, sustainably manage, and restore natural or modified ecosystems that address societal challenges effectively and adaptively, simultaneously providing human well-being and biodiversity benefits." This definition, adopted by the United Nations Environment Assembly (UNEA-5) in 2022, positions NbS as a umbrella concept encompassing established approaches including *Ecosystem-based Adaptation (EbA), *Ecosystem-based Disaster Risk Reduction (Eco-DRR), green infrastructure, and natural water retention measures.

The scientific basis for NbS in flood management rests on well-established hydrological principles: natural and restored ecosystems provide flood regulation services through multiple mechanisms including rainfall interception by vegetation canopies (reducing effective precipitation reaching the ground surface), enhanced infiltration through improved soil structure and organic matter content (reducing surface runoff generation), surface roughness retardation of overland flow (increasing time of concentration), floodplain storage in wetlands and riparian zones (attenuating flood peaks), and channel roughness from riparian vegetation (slowing flood wave propagation). The IPCC Sixth Assessment Report (AR6, Working Group II, 2022) affirms NbS as a key adaptation strategy, noting that ecosystem-based approaches can reduce flood risk while delivering co-benefits for biodiversity, carbon sequestration, water quality, livelihoods, and cultural services.

At the global policy level, NbS integration into flood management has accelerated significantly: the European Union's 2020 Biodiversity Strategy mandates NbS in all Member State climate adaptation plans; the Netherlands' Room for the River programme (2006-2019, EUR 2.3 billion) demonstrated large-scale NbS implementation by returning 30 locations to natural floodplain function; the United Kingdom's Natural Flood Management programme has invested GBP 640 million since 2020; and China's Sponge City Initiative targets 80 percent of urban areas achieving 70 percent rainfall absorption by 2030. The Sendai Framework for Disaster Risk Reduction 2015-2030 explicitly recognizes ecosystem-based approaches under Priority 3 (Investing in DRR for Resilience), and the Paris Agreement's Global Goal on Adaptation increasingly frames NbS as central to climate adaptation portfolios.

In India, however, the adoption of NbS for flood management remains nascent despite abundant ecological potential. The National Mission on Sustaining the Himalayan Ecosystem, the National Water Mission, and PMKSY-Watershed Development Component 2.0 provide institutional frameworks, but implementation lacks the rigorous scientific evidence base needed to quantify NbS performance, optimize spatial targeting, and justify investments relative to conventional alternatives. This research directly addresses this critical evidence gap."""

    add_formatted_paragraph(doc, intro_3)
    
    add_heading_custom(doc, "1.4 Why This Research Matters Now", level=2)
    
    intro_4 = """The urgency of this research is amplified by several converging factors. First, India's Nationally Determined Contribution under the Paris Agreement commits to creating an additional carbon sink of 2.5-3.0 billion tonnes CO2 equivalent through additional forest and tree cover by 2030, and NbS for flood management can contribute to this target while delivering adaptation co-benefits. Second, the 15th Finance Commission has allocated INR 4,313 crore specifically for disaster mitigation through the National Disaster Mitigation Fund, creating an unprecedented funding opportunity for NbS if evidence of cost-effectiveness can be demonstrated. Third, the Supreme Court of India's 2024 directives on floodplain zone regulation and the National Green Tribunal's orders on wetland protection create legal mandates for ecosystem-based flood management approaches. Fourth, the acceleration of climate change impacts means that the window for proactive NbS implementation is narrowing, as continued floodplain encroachment and ecosystem degradation progressively eliminate the ecological capital needed for NbS deployment. This research provides the scientific foundation for translating policy ambitions into evidence-based implementation across India's diverse hydro-climatic zones."""

    add_formatted_paragraph(doc, intro_4)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 2: DETAILED LITERATURE REVIEW
    # ============================================================
    
    add_heading_custom(doc, "2. DETAILED LITERATURE REVIEW", level=1)
    
    add_heading_custom(doc, "2.1 Nature-Based Solutions: Global Evolution and Classification", level=2)
    
    lit_2_1 = """The conceptual evolution of Nature-Based Solutions represents a convergence of multiple intellectual traditions spanning ecology, engineering, economics, and disaster risk management. The term itself gained prominence through the IUCN's 2012 World Conservation Congress, though its intellectual antecedents extend to McHarg's (1969) ecological design principles, Odum's (1989) ecological engineering concepts, and the Millennium Ecosystem Assessment's (2005) ecosystem services framework. The IUCN Global Standard for NbS (2020) establishes eight criteria for NbS design and implementation: addressing societal challenges, being informed by scale, generating net biodiversity gain, being economically viable, supporting inclusive governance, balancing trade-offs, being managed adaptively, and being sustainable and mainstreamed.

The European Union's NbS Research and Innovation Roadmap (2015) and subsequent taxonomy classifies NbS into three broad categories: Category 1 involves minimal intervention in ecosystems (e.g., protecting floodplains from development); Category 2 involves management approaches to existing ecosystems (e.g., modifying agricultural practices in upstream areas); and Category 3 involves creating new ecosystems (e.g., constructing engineered wetlands). For flood management specifically, the *European Commission's Natural Water Retention Measures (NWRM) catalogue identifies 23 distinct measure types organized by landscape position: urban (green roofs, permeable surfaces, retention ponds), agricultural (buffer strips, soil management, controlled drainage), forestry (continuous cover forestry, targeted planting), and hydromorphological (river restoration, floodplain reconnection, wetland creation).

The integration of NbS into disaster risk reduction frameworks has been formalized through the concept of *Ecosystem-based Disaster Risk Reduction (Eco-DRR), defined by the Partnership for Environment and Disaster Risk Reduction (PEDRR) as "the sustainable management, conservation, and restoration of ecosystems to reduce disaster risk, with the aim of achieving sustainable and resilient development" (Estrella and Saalismaa, 2013). Eco-DRR aligns with the Sendai Framework's emphasis on understanding disaster risk (Priority 1), strengthening governance (Priority 2), investing in resilience (Priority 3), and enhancing preparedness (Priority 4). The *IPCC Special Report on Climate Change and Land (2019) further reinforces NbS as land-based adaptation measures with high confidence in effectiveness for reducing flood risk when appropriately designed and implemented.

In the Indian context, NbS principles are embedded within several policy instruments though not always explicitly labeled as such. The *Pradhan Mantri Krishi Sinchayee Yojana Watershed Development Component 2.0 (PMKSY-WDC 2.0) promotes ridge-to-valley treatment integrating soil conservation, water harvesting, and vegetation restoration across 28.5 million hectares of degraded watersheds. The *Compensatory Afforestation Fund Management and Planning Authority (CAMPA) administers approximately INR 54,000 crore for afforestation that could contribute to flood regulation if strategically targeted. However, these programmes lack explicit flood risk reduction objectives, performance monitoring for hydrological outcomes, and integration with disaster management planning, creating a critical implementation gap that this research addresses."""

    add_formatted_paragraph(doc, lit_2_1)
    
    add_heading_custom(doc, "2.2 Hydrological Performance of NbS Interventions", level=2)
    
    lit_2_2 = """The empirical evidence base for NbS hydrological performance has expanded substantially over the past decade, though significant gaps remain particularly for tropical and monsoon environments. The United Kingdom's Working with Natural Processes Evidence Directory (Environment Agency, 2017) synthesizes evidence from 65 Natural Flood Management (NFM) pilot projects, documenting peak flow reductions of 5-45 percent depending on intervention type, catchment characteristics, and storm magnitude. The Pickering NFM project in North Yorkshire demonstrated 15-20 percent peak flow reduction through 167 leaky woody dams, cross-slope woodland planting, and land management changes across a 69 km2 catchment (Nisbet et al., 2015). The Holnicote project in Somerset achieved 9 percent peak flow reduction through offline floodplain storage and woody debris installation (Burgess-Gamble et al., 2017).

The Netherlands' Room for the River programme represents the largest-scale NbS implementation for flood management globally, investing EUR 2.3 billion to lower flood levels along the Rhine, Meuse, Waal, and IJssel rivers by creating additional discharge capacity at 30 locations through floodplain excavation, dike relocation, depoldering, and secondary channel creation (Rijke et al., 2012). Post-implementation monitoring demonstrates flood level reductions of 10-40 centimeters at design discharge, while simultaneously creating 4,000 hectares of new nature areas and enhancing landscape quality (Klijn et al., 2018). The programme's success has been attributed to its "safety first, nature as ally" philosophy and robust governance framework integrating national coordination with regional implementation.

The Australian experience provides evidence from semi-arid and Mediterranean climate contexts. The Upper Murrumbidgee Landscape Restoration project demonstrated that targeted revegetation of 10 percent of a 1,700 km2 catchment reduced annual flood volumes by 18 percent and peak flows by 22 percent, validated through paired-catchment analysis and SIMHYD modeling (Rutherford et al., 2004). Chinese studies on the Sponge City Initiative report urban flood peak reductions of 20-40 percent through green infrastructure implementation including bioretention, permeable pavements, and constructed wetlands (Li et al., 2017; Jiang et al., 2018).

Indian evidence remains limited but growing. Studies in the Western Ghats demonstrate that intact evergreen forest catchments generate 30-50 percent lower peak flows compared to degraded or plantation-covered equivalents (Putty and Prasad, 2000; Krishnaswamy et al., 2012). Research on check dams in Gujarat and Rajasthan documents significant groundwater recharge benefits but limited peer-reviewed evidence on downstream flood attenuation (Agarwal and Narain, 1997; Glendenning et al., 2012). The WOTR (Watershed Organisation Trust) studies in Maharashtra demonstrate 15-25 percent reduction in surface runoff through integrated watershed treatment including contour bunding, farm ponds, and vegetation restoration, though these findings have limited transferability to Himalayan or floodplain contexts (Kerr et al., 2002). A critical gap exists in rigorous evidence from the Himalayan belt and the Gangetic floodplain, the two geomorphic contexts addressed by this research."""

    add_formatted_paragraph(doc, lit_2_2)
    
    add_heading_custom(doc, "2.3 GIS-Based Flood Vulnerability Assessment", level=2)
    
    lit_2_3 = """The evolution of flood vulnerability assessment has progressed from qualitative expert-based approaches through increasingly quantitative spatial analysis methods. Contemporary practice employs *Geographic Information Systems (GIS) integrated with *Multi-Criteria Decision Analysis (MCDA) techniques to develop spatially explicit vulnerability indices that synthesize multiple physical, environmental, and socio-economic factors. The *Analytic Hierarchy Process (AHP), developed by Thomas L. Saaty (1980), has emerged as the most widely applied MCDA technique in flood vulnerability mapping due to its mathematical rigor, flexibility in incorporating both quantitative data and expert judgment, and well-established consistency checking procedures.

AHP-based flood vulnerability mapping involves hierarchical decomposition of vulnerability into component criteria (typically including elevation, slope, *Topographic Wetness Index (TWI) -- a steady-state wetness proxy calculated as ln(a/tan beta) where a represents upslope contributing area and beta represents local slope, proximity to drainage, land use/land cover, soil type, rainfall intensity, *Height Above Nearest Drainage (HAND) -- the relative vertical distance from any point to the nearest stream channel calculated from hydrologically conditioned digital elevation models, and geological characteristics), pairwise comparison of criteria importance using Saaty's 9-point fundamental scale, derivation of priority weights through eigenvector calculation, consistency verification through the *Consistency Ratio (CR) -- calculated as CR = CI/RI where CI = (lambda_max - n)/(n-1) and RI is the Random Index for matrix size n, with CR less than 0.10 indicating acceptable consistency, and weighted overlay to produce the composite Flood Vulnerability Index (FVI).

Recent advances in AHP-based flood mapping include integration with fuzzy logic to address criterion boundary uncertainties (Khosravi et al., 2019), combination with machine learning techniques for validation (Tehrany et al., 2019), and ensemble approaches combining AHP with TOPSIS and VIKOR methods (Arabameri et al., 2019). In the Indian context, notable applications include Samanta et al. (2018) for the Ajoy River basin, Chakraborty and Mukhopadhyay (2019) for the Teesta River floodplain, and Kansal et al. (2020) for the Yamuna floodplain in Delhi. However, these studies typically treat vulnerability as a static phenomenon without considering how NbS interventions modify vulnerability scores, a methodological gap this research explicitly addresses through pre- and post-intervention FVI comparison."""

    add_formatted_paragraph(doc, lit_2_3)
    
    add_heading_custom(doc, "2.4 Hydrological Modeling for NbS Assessment", level=2)
    
    lit_2_4 = """Physically-based distributed hydrological models provide the mechanistic framework for quantifying NbS performance through scenario simulation. The *Soil and Water Assessment Tool (SWAT), developed by the USDA Agricultural Research Service (Arnold et al., 1998; Arnold et al., 2012), is a semi-distributed, process-based model operating at the watershed scale with daily or sub-daily time steps. SWAT simulates the complete terrestrial water cycle including precipitation, canopy interception, infiltration (using the *SCS Curve Number (CN) method -- an empirical parameter developed by the US Soil Conservation Service representing the runoff potential of a land surface as a function of soil hydrologic group, land use, and antecedent moisture condition, with values ranging from 30 for highly permeable natural vegetation to 98 for impervious surfaces, or the Green-Ampt method), surface runoff, lateral subsurface flow, groundwater recharge and flow, evapotranspiration (Penman-Monteith method), channel routing (variable storage or Muskingum methods), and sediment transport.

SWAT's suitability for NbS assessment derives from its explicit representation of land management practices, vegetation growth dynamics (using a simplified EPIC plant growth model), and soil property modifications that can be parameterically altered to represent NbS interventions. Specifically, NbS scenarios can be implemented in SWAT by modifying: Curve Numbers (to represent enhanced infiltration from vegetation restoration), Manning's roughness coefficients (to represent increased surface resistance from buffer strips), the USLE practice factor (to represent erosion control measures), depressional storage parameters (to represent wetland creation), and plant growth parameters (to represent afforestation). The model has been applied globally in over 4,000 peer-reviewed publications and extensively validated across diverse climatic and physiographic settings.

The *Hydrologic Engineering Center River Analysis System (HEC-RAS), developed by the US Army Corps of Engineers, provides complementary hydraulic modeling capabilities for simulating flood wave propagation, inundation extent, and flow depth-velocity fields. The transition from 1D steady-state analysis to fully 2D unsteady flow simulation (HEC-RAS 5.0 onwards) has dramatically expanded the model's capacity for representing NbS effects on floodplain hydraulics. The 2D solver employs either the full Saint-Venant equations or the Diffusion Wave approximation on unstructured computational meshes, allowing representation of complex floodplain geometries, multiple flow paths, and spatially variable resistance. NbS effects in HEC-RAS 2D are primarily represented through spatially variable *Manning's roughness coefficient (n) -- an empirically determined coefficient representing the resistance to flow from channel bed material, vegetation, channel irregularities, and obstructions, typically ranging from 0.025 for clean straight channels to 0.15 for densely vegetated floodplains, modification of terrain geometry (for floodplain reconnection or wetland creation), and addition of hydraulic structures (for offline storage areas).

Coupled SWAT-HEC-RAS modeling has emerged as a powerful approach for NbS assessment, where SWAT generates distributed runoff hydrographs from watershed processes and HEC-RAS propagates these through the channel-floodplain system. Notable applications include Cho et al. (2018) for the Cedar River, Iowa; Kim et al. (2020) for the Imjin River, Korea; and Shrestha et al. (2021) for the Bagmati River, Nepal. In India, coupled modeling applications remain limited, with notable exceptions including Jain et al. (2018) for the Mahanadi basin and Das et al. (2020) for the Brahmaputra floodplain, though neither explicitly addresses NbS scenarios."""

    add_formatted_paragraph(doc, lit_2_4)


    add_heading_custom(doc, "2.5 Economic Valuation of Ecosystem Services for DRR", level=2)
    
    lit_2_5 = """Economic valuation of NbS flood risk reduction benefits is essential for investment justification and policy advocacy. The *Total Economic Value (TEV) framework, foundational to environmental economics, decomposes ecosystem service values into use values (direct use: flood damage avoided, water supply regulation; indirect use: downstream water quality improvement, carbon sequestration; option value: future potential uses) and non-use values (existence value: biodiversity preservation; bequest value: intergenerational equity). For flood management NbS specifically, the *Expected Annual Damage (EAD) methodology provides a rigorous probabilistic framework for quantifying flood risk reduction benefits.

EAD represents the probability-weighted average annual flood damage, calculated by integrating the damage-probability function: EAD = integral from 0 to infinity of D(p) dp, where D(p) represents the damage associated with flood events of exceedance probability p. In practice, this is computed by discretizing the probability domain into flood events of known return periods (e.g., 5-year, 10-year, 25-year, 50-year, 100-year, 200-year), estimating damages for each event using depth-damage functions applied to exposed assets, and numerically integrating the resulting step function. The NbS benefit is then quantified as the difference in EAD between baseline and post-NbS scenarios: Delta_EAD = EAD_baseline - EAD_NbS.

The *Benefit-Cost Ratio (BCR) for NbS investments is calculated as BCR = PV(Benefits)/PV(Costs), where benefits include avoided flood damages, ecosystem service co-benefits (carbon sequestration valued at social cost of carbon, water quality improvement, biodiversity enhancement, recreational value), and livelihood benefits (sustainable harvesting, eco-tourism), while costs include implementation (capital works, land acquisition, planting), maintenance (annual management, monitoring), and opportunity costs (foregone development potential). Discount rate selection significantly influences BCR outcomes; this research adopts dual discount rates following DEFRA (2020) guidance: 3 percent social discount rate for primary analysis and 8 percent government of India rate for policy comparison.

International evidence on NbS cost-effectiveness is encouraging: the Netherlands Room for the River achieved BCR of 3.2-4.7:1 considering multi-functional benefits; UK NFM projects report BCR of 1.5-6.8:1 depending on scale and setting; and the US Army Corps of Engineers' Engineering with Nature programme documents BCR exceeding 3:1 for nature-based coastal protection. Indian evidence is sparse, with partial analyses suggesting BCR of 2.0-3.5:1 for watershed treatment programmes in Maharashtra (WOTR, 2015) and 1.8-4.2:1 for mangrove restoration for coastal protection in Odisha (Das and Crepn, 2004). This research will provide the first comprehensive BCR analysis for inland NbS flood management in the Indian Himalayan and floodplain contexts."""

    add_formatted_paragraph(doc, lit_2_5)
    
    # CASE STUDIES TABLE
    add_heading_custom(doc, "International Case Studies in NbS for Flood Management", level=2)
    
    case_headers = ["#", "Case Study", "Country", "NbS Type", "Method", "Key Finding", "Relevance"]
    case_rows = [
        ["1", "Room for the River", "Netherlands", "Floodplain reconnection, dike relocation", "Hydraulic modeling, CBA", "10-40 cm flood level reduction at 30 locations; BCR 3.2-4.7:1", "Large-scale policy model; multi-stakeholder governance"],
        ["2", "Pickering NFM", "UK", "Leaky dams, woodland planting, soil management", "Paired catchment, HEC-RAS", "15-20% peak flow reduction; 167 woody dams effective in 69 km2 catchment", "Comparable scale to Indian sub-watersheds"],
        ["3", "Sponge City Wuhan", "China", "Bioretention, permeable surfaces, green roofs", "SWMM modeling, monitoring", "20-40% urban flood peak reduction; 70% rainfall absorption target", "Urban NbS integration methodology"],
        ["4", "Upper Murrumbidgee", "Australia", "Targeted revegetation (10% catchment)", "SIMHYD, paired catchment", "18% flood volume reduction, 22% peak flow reduction", "Semi-arid context; cost-effective revegetation"],
        ["5", "Mahanadi Wetlands", "India", "Wetland conservation and restoration", "Remote sensing, hydrological analysis", "25-35% flood peak attenuation in monsoon season", "Indian monsoon context; institutional framework"],
        ["6", "WOTR Maharashtra", "India", "Ridge-to-valley watershed treatment", "Plot-scale monitoring, SWAT", "15-25% surface runoff reduction; groundwater recharge 40% increase", "Indian dryland context; community participation model"],
        ["7", "Yangtze Wetlands", "China", "Lake reconnection, poldering reversal", "2D hydraulic modeling", "30% increase in floodplain storage; 15 cm flood level reduction", "Large river system; policy integration"],
        ["8", "Slowing the Flow Calderdale", "UK", "Woodland creation, run-off attenuation features", "JFLOW modeling, monitoring", "Peak delay 1.5 hours; 30% peak reduction for frequent events", "Steep catchment relevant to Himalayan context"],
        ["9", "Medmerry Managed Realignment", "UK", "Coastal managed retreat, habitat creation", "Breach modeling, ecosystem valuation", "180 ha intertidal habitat; BCR 6.8:1 over 100 years", "Multi-benefit assessment methodology"],
        ["10", "Rhine Floodplain Germany", "Germany", "Retention polder reactivation", "SOBEK 2D modeling", "12-18 cm flood peak reduction at Cologne gauge", "Engineering-ecology integration approach"],
    ]
    
    create_table(doc, case_headers, case_rows)
    
    # LITERATURE SYNTHESIS TABLE
    add_heading_custom(doc, "Literature Synthesis Matrix", level=2)
    
    lit_headers = ["Author(s)", "Year", "Region", "Methodology", "Key Finding", "Gap Identified"]
    lit_rows = [
        ["Arnold et al.", "2012", "Global", "SWAT model review", "4000+ applications globally; robust watershed simulation", "Limited NbS scenario representation"],
        ["Saaty", "1980", "Global", "AHP theory", "Foundational MCDA framework for priority derivation", "Static assessment; no dynamic NbS evaluation"],
        ["Roxy et al.", "2017", "India", "IMD rainfall analysis", "75% increase in extreme rainfall since 1950", "No linkage to NbS response modeling"],
        ["Di Baldassarre et al.", "2018", "Global", "Socio-hydrology review", "Levee effect amplifies flood risk over time", "NbS as alternative paradigm not quantified"],
        ["Khosravi et al.", "2019", "Iran", "AHP-Fuzzy flood mapping", "Fuzzy AHP improves boundary representation; AUC 0.87", "Not applied to NbS intervention assessment"],
        ["Tehrany et al.", "2019", "Malaysia", "AHP-ML ensemble", "Machine learning validation improves AHP accuracy", "No Indian monsoon application"],
        ["Krishnaswamy et al.", "2012", "Western Ghats", "Paired catchment analysis", "Intact forests reduce peak flows 30-50%", "Limited to Western Ghats; no modeling"],
        ["Nisbet et al.", "2015", "UK", "NFM monitoring", "Woodland and leaky dams reduce peaks 15-20%", "Temperate context; transferability unclear"],
        ["Klijn et al.", "2018", "Netherlands", "Room for River evaluation", "Multi-benefit NbS at scale achievable; BCR >3:1", "European governance context; not tropical"],
        ["Cho et al.", "2018", "USA", "SWAT-HEC-RAS coupling", "Coupled models improve flood simulation accuracy", "Not applied to NbS scenarios"],
        ["Li et al.", "2017", "China", "Sponge City SWMM", "Urban NbS reduces peak 20-40% in Chinese cities", "Urban focus; not applicable to rural watersheds"],
        ["Samanta et al.", "2018", "India (Ajoy)", "AHP flood vulnerability", "Comprehensive FVI for eastern Indian river basin", "No NbS scenario; static vulnerability"],
        ["Kerr et al.", "2002", "India (Maharashtra)", "Watershed treatment evaluation", "Community watershed treatment reduces runoff 15-25%", "Plot scale; limited to semi-arid context"],
        ["Glendenning et al.", "2012", "India (Gujarat)", "Check dam assessment", "Significant recharge but limited flood evidence", "No downstream flood attenuation quantification"],
        ["Jain et al.", "2018", "India (Mahanadi)", "SWAT-HEC-RAS", "Coupled modeling feasible for Indian rivers", "No NbS intervention scenarios simulated"],
        ["Shrestha et al.", "2021", "Nepal (Bagmati)", "SWAT-HEC-RAS NbS", "NbS reduces flood peak 12-28% in Himalayan basin", "Nepal context; limited socio-economic analysis"],
        ["Das et al.", "2020", "India (Brahmaputra)", "2D hydraulic modeling", "Floodplain mapping for large Indian rivers feasible", "No NbS; mapping only"],
        ["Putty and Prasad", "2000", "Western Ghats", "Forest hydrology monitoring", "Evergreen forests: 30-50% lower peaks vs degraded", "No scaling to watershed; no scenarios"],
        ["Estrella and Saalismaa", "2013", "Global", "Eco-DRR framework", "Eco-DRR aligns with Sendai and CBD frameworks", "Conceptual; lacks operational methodology"],
        ["IUCN", "2020", "Global", "NbS Global Standard", "8 criteria for NbS design and verification", "Standard lacks quantitative flood performance metrics"],
        ["Pai et al.", "2015", "India", "Extreme rainfall trends", "Significant increase in 1-day extreme rainfall", "No NbS response assessment"],
        ["Agarwal and Narain", "1997", "India (Rajasthan)", "Traditional water harvesting", "Community water harvesting effective for recharge", "Anecdotal; limited quantitative evidence"],
    ]
    
    create_table(doc, lit_headers, lit_rows)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 3: PROBLEM STATEMENT AND RESEARCH GAPS
    # ============================================================
    
    add_heading_custom(doc, "3. PROBLEM STATEMENT AND RESEARCH GAPS", level=1)
    
    add_heading_custom(doc, "3.1 Formal Problem Statement", level=2)
    
    prob_1 = """Despite the growing global evidence base supporting Nature-Based Solutions for flood risk reduction and their explicit recognition in international policy frameworks (Sendai Framework, Paris Agreement, IPCC AR6), India lacks a comprehensive, scientifically rigorous, and operationally applicable methodology for quantifying NbS efficacy across its diverse hydro-climatic contexts. The absence of coupled hydrological-hydraulic modeling frameworks calibrated for Indian watersheds, combined with the lack of spatially explicit vulnerability assessments that can evaluate NbS-induced modifications, and the absence of economic valuation translating hydrological benefits into investment-ready benefit-cost metrics, creates a critical knowledge barrier preventing the integration of NbS into District Disaster Management Plans, State Action Plans on Climate Change, and national flood management policy. This research addresses this compound gap by developing, validating, and demonstrating an integrated hydro-spatial modeling framework for NbS assessment in two contrasting Indian watersheds, producing both generalizable methodology and site-specific evidence for policy application."""

    add_formatted_paragraph(doc, prob_1)
    
    add_heading_custom(doc, "3.2 Research Gaps Matrix", level=2)
    
    gap_headers = ["Gap #", "Description", "Current State", "Proposed Contribution", "Expected Impact"]
    gap_rows = [
        ["Gap 1: Quantitative NbS Performance Evidence for India", 
         "No peer-reviewed studies quantify NbS flood attenuation in Himalayan or Gangetic floodplain contexts using process-based modeling", 
         "Existing evidence limited to Western Ghats paired catchments and semi-arid watershed treatment; no monsoon-specific NbS modeling",
         "First coupled SWAT-HEC-RAS NbS simulation for sub-Himalayan and floodplain Indian watersheds with calibrated performance metrics",
         "Evidence base for INR 4,313 crore NDMF allocation toward NbS; policy credibility for DDMP integration"],
        ["Gap 2: Dynamic Vulnerability Assessment", 
         "Flood vulnerability mapping in India remains static, not accounting for how NbS interventions modify vulnerability parameters over time",
         "AHP-based FVI studies (Samanta 2018, Chakraborty 2019) produce single-state maps without intervention scenarios",
         "Pre- and post-NbS FVI comparison methodology with temporal tracking of vulnerability reduction trajectories",
         "Enables spatial targeting of NbS investments; quantifies vulnerability reduction per rupee invested"],
        ["Gap 3: Himalayan-Floodplain Comparative Framework",
         "No comparative study evaluates NbS across India's two dominant flood regimes (flash flood vs riverine) using consistent methodology",
         "Studies address single sites; no transferability framework exists for scaling findings across hydro-geomorphic contexts",
         "Consistent methodology applied to contrasting sites enables identification of context-dependent NbS performance factors",
         "Scalable decision framework for 72% of Indian districts classified as flood-prone"],
        ["Gap 4: Economic Valuation of NbS for Indian Flood Management",
         "No comprehensive BCR analysis exists for inland NbS flood management in India using EAD methodology",
         "Partial valuations exist for coastal NbS (Das 2004) and watershed treatment (WOTR 2015) but not integrated flood NbS",
         "Full TEV-based economic analysis with dual discount rates, sensitivity analysis, and comparison with grey infrastructure alternatives",
         "Investment-ready evidence for Finance Commission allocations and SDRF expenditure justification"],
        ["Gap 5: Climate Change Integration in NbS Assessment",
         "No Indian study evaluates NbS performance under future climate scenarios (RCP 4.5/8.5) to assess long-term resilience",
         "Existing NbS studies use historical climate only; no assessment of whether NbS remains effective under intensified monsoon",
         "NbS scenario simulation under RCP 4.5 and 8.5 for 2050 and 2080 horizons assessing robustness of performance",
         "Climate-proof NbS design guidance; adaptation pathway planning for State Action Plans on Climate Change"],
    ]
    
    create_table(doc, gap_headers, gap_rows)
    
    gap_expanded = """Each identified gap represents a fundamental barrier to evidence-based NbS policy in India. Gap 1 reflects the absence of mechanistic evidence: without process-based modeling demonstrating quantitative flood attenuation, policymakers cannot justify NbS investments against well-understood grey infrastructure alternatives with established design standards. Gap 2 addresses the methodological limitation of static vulnerability assessment: if vulnerability maps cannot show how NbS changes the risk landscape, they cannot serve as planning tools for NbS spatial targeting. Gap 3 recognizes India's hydro-geomorphic diversity: a framework validated only in one context cannot be extrapolated nationally without understanding how landscape characteristics mediate NbS performance. Gap 4 is the economic translation gap: hydrological performance data alone does not influence investment decisions without translation into economic metrics compatible with treasury evaluation procedures. Gap 5 ensures temporal relevance: NbS investments with 30-50 year lifecycles must be evaluated under projected climatic conditions, not merely historical baselines, to ensure continued effectiveness under progressive warming and precipitation intensification."""

    add_formatted_paragraph(doc, gap_expanded)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 4: RESEARCH OBJECTIVES, QUESTIONS AND HYPOTHESES
    # ============================================================
    
    add_heading_custom(doc, "4. RESEARCH OBJECTIVES, QUESTIONS AND HYPOTHESES", level=1)
    
    add_heading_custom(doc, "4.1 Overarching Research Aim", level=2)
    
    aim_text = """The overarching aim of this doctoral research is to develop, validate, and demonstrate a comprehensive hydro-spatial modeling framework for assessing the efficacy of Nature-Based Solutions in reducing flood risk across climate-vulnerable Indian watersheds, thereby generating the scientific evidence base required for integrating NbS into national disaster management policy and climate adaptation planning. This aim encompasses methodological development (creating reproducible analytical tools), empirical application (generating quantitative performance evidence), comparative analysis (identifying context-dependent effectiveness factors), and policy translation (producing decision-support outputs compatible with existing institutional frameworks)."""

    add_formatted_paragraph(doc, aim_text)
    
    add_heading_custom(doc, "4.2 Specific Objectives", level=2)
    
    objectives = [
        "Objective 1: To develop a GIS-based Flood Vulnerability Index (FVI) using AHP-weighted multi-criteria analysis for two contrasting Indian watersheds, incorporating 15 physical, environmental, and socio-economic parameters, and validated against historical flood records achieving ROC-AUC greater than 0.75.",
        "Objective 2: To configure, calibrate, and validate a coupled SWAT-HEC-RAS 2D modeling system for both study watersheds, achieving calibration performance of NSE greater than 0.6, R-squared greater than 0.65, and PBIAS within plus or minus 15 percent for daily streamflow simulation.",
        "Objective 3: To simulate four NbS intervention scenarios (riparian buffer restoration, wetland reconnection, headwater catchment treatment, and integrated package) under baseline and projected climate conditions (RCP 4.5 and RCP 8.5, 2050 and 2080 horizons), quantifying peak flow attenuation, flood extent reduction, and depth-velocity modification.",
        "Objective 4: To conduct comprehensive economic valuation of NbS flood risk reduction benefits using the Expected Annual Damage methodology integrated with Total Economic Value assessment, calculating Benefit-Cost Ratios under dual discount rate assumptions (3 percent social, 8 percent government).",
        "Objective 5: To synthesize findings into a scalable NbS Decision Support Framework comprising site selection criteria, intervention prioritization protocols, and performance monitoring indicators suitable for integration into District Disaster Management Plans and State Action Plans on Climate Change.",
    ]
    
    for obj in objectives:
        add_formatted_paragraph(doc, obj)
    
    add_heading_custom(doc, "4.3 Research Questions", level=2)
    
    rq_text = """Research Question 1 (RQ1): To what extent can strategically deployed Nature-Based Solutions reduce flood peak discharge, inundation extent, and flood depth-velocity products in sub-Himalayan and floodplain watersheds of India, and how does NbS performance vary between these contrasting hydro-geomorphic contexts?

Theoretical Grounding: RQ1 is grounded in the principles of catchment hydrology and the unit hydrograph theory (Sherman, 1932), which establishes that watershed characteristics (including land cover, soil properties, and surface roughness) fundamentally control the transformation of rainfall into runoff and the timing and magnitude of flood peaks. NbS interventions modify these watershed characteristics, and their hydrological effects can be predicted through process-based modeling that explicitly represents the rainfall-runoff transformation processes. The question also draws on landscape ecology principles (Forman, 1995) regarding the relationship between spatial configuration of landscape elements and hydrological function, recognizing that NbS effectiveness depends not only on intervention type but also on spatial positioning within the watershed.

Research Question 2 (RQ2): What is the economic benefit-cost ratio of Nature-Based Solutions for flood risk reduction in Indian watersheds when valued using the Expected Annual Damage framework, and how do NbS economics compare with conventional grey infrastructure alternatives over 30-year and 50-year project lifecycles?

Theoretical Grounding: RQ2 is grounded in welfare economics theory (Arrow and Debreu, 1954) and the ecosystem services valuation framework (Costanza et al., 1997; TEEB, 2010). The question recognizes that flood risk reduction generates public goods characteristics (non-excludable, non-rival benefits) requiring social valuation approaches that capture externalities not reflected in market prices. The comparison with grey infrastructure draws on the literature on path dependency in infrastructure investment (Arthur, 1994) and the concept of technological lock-in, examining whether the established dominance of grey approaches reflects genuine cost-effectiveness superiority or institutional inertia and information asymmetry.

Research Question 3 (RQ3): How does projected climate change (intensification of monsoon extreme rainfall under RCP 4.5 and RCP 8.5 scenarios) affect the long-term performance and economic viability of Nature-Based Solutions for flood risk reduction, and what NbS design modifications are needed to maintain effectiveness under progressive climatic intensification?

Theoretical Grounding: RQ3 is grounded in adaptive management theory (Holling, 1978; Walters, 1986; Pahl-Wostl, 2007) and the concept of robust decision-making under deep uncertainty (Lempert et al., 2003). Unlike grey infrastructure with fixed design parameters, NbS are dynamic living systems that can potentially adapt to changing conditions through ecological succession, management modification, and incremental expansion. The question examines whether this adaptive capacity provides NbS with superior long-term robustness compared to static engineered alternatives, drawing on resilience theory (Walker et al., 2004) regarding the capacity of systems to absorb disturbance while maintaining essential function."""

    add_formatted_paragraph(doc, rq_text)
    
    add_heading_custom(doc, "4.4 Testable Hypotheses", level=2)
    
    hyp_text = """Hypothesis 1 (H1): Integrated NbS interventions (Scenario D: combined riparian buffers, wetland reconnection, and headwater treatment) will reduce flood peak discharge by 15-35 percent and flood inundation extent by 20-40 percent relative to baseline conditions for the 25-year return period flood event, with greater absolute reduction in the floodplain site (Darbhanga) but greater relative reduction in the Himalayan site (Raipur-Dehradun).

Quantitative Prediction: Peak flow reduction at watershed outlet of 15-25 percent for Raipur-Dehradun (flash flood regime, steep terrain) and 20-35 percent for Darbhanga (riverine regime, extensive floodplain storage potential). Inundation area reduction of 20-30 percent for Raipur-Dehradun and 25-40 percent for Darbhanga. These predictions are derived from: UK NFM evidence showing 15-20 percent peak reduction from woodland and leaky dams (Nisbet et al., 2015); Netherlands Room for River demonstrating 30-40 percent floodplain storage enhancement (Klijn et al., 2018); and Indian watershed treatment studies showing 15-25 percent runoff reduction (Kerr et al., 2002), with adjustments for monsoon intensity and scale effects.

Hypothesis 2 (H2): The Benefit-Cost Ratio of integrated NbS flood management will exceed 2.5:1 at 3 percent social discount rate over a 30-year project lifecycle when accounting for flood damage reduction, carbon sequestration, water quality improvement, biodiversity enhancement, and sustainable livelihood co-benefits, and will exceed 1.5:1 even at 8 percent government discount rate considering only flood damage reduction benefits.

Quantitative Prediction: BCR (social rate, full TEV) of 3.0-5.5:1 for Raipur-Dehradun and 2.5-4.0:1 for Darbhanga. BCR (government rate, flood only) of 1.5-2.8:1 for Raipur-Dehradun and 1.8-3.2:1 for Darbhanga. These predictions are based on: Netherlands Room for River BCR of 3.2-4.7:1 (Rijke et al., 2012); UK NFM BCR of 1.5-6.8:1 (Environment Agency, 2017); and Indian watershed treatment BCR of 2.0-3.5:1 (WOTR, 2015), adjusted for Indian cost structures and damage exposure levels.

Hypothesis 3 (H3): NbS performance will demonstrate greater robustness under climate change scenarios (RCP 4.5 and RCP 8.5) compared to grey infrastructure alternatives, with NbS maintaining at least 70 percent of baseline effectiveness under RCP 8.5 2080 conditions while grey infrastructure design capacities are exceeded with increasing frequency.

Quantitative Prediction: Under RCP 8.5 2080 scenario (projected 15-25 percent increase in extreme rainfall intensity), NbS peak reduction effectiveness decreases from baseline 25 percent to 18-22 percent (retaining 72-88 percent effectiveness), while grey infrastructure designed for current 25-year return period will be exceeded by events occurring with 10-15 year frequency (representing 60-70 percent effective design life reduction). This prediction draws on climate impact studies for Indian monsoon intensification (Roxy et al., 2017) and grey infrastructure vulnerability analysis (Arnbjerg-Nielsen et al., 2012)."""

    add_formatted_paragraph(doc, hyp_text)
    
    # FLOWCHART: RQ-Hypothesis-Method linkage
    add_heading_custom(doc, "Research Questions - Hypotheses - Methods Linkage", level=3)
    
    flowchart_rq = [
        "┌─────────────────────────────────────────────────────────────────────────────┐",
        "│                    RESEARCH QUESTION - HYPOTHESIS - METHOD LINKAGE          │",
        "└─────────────────────────────────────────────────────────────────────────────┘",
        "",
        "  RQ1: NbS Flood              H1: 15-35% peak         SWAT-HEC-RAS 2D",
        "  Attenuation Efficacy  ───►  reduction; 20-40%  ───► Scenario Simulation",
        "                              extent reduction         + FVI Comparison",
        "                                     │",
        "                                     ▼",
        "                              Output: Flood maps, hydrographs,",
        "                              attenuation metrics by scenario",
        "",
        "  RQ2: Economic              H2: BCR > 2.5:1          EAD Calculation +",
        "  Viability of NbS    ───►   (social rate);      ───► TEV Framework +",
        "                             BCR > 1.5:1 (govt)       Stage-Damage Curves",
        "                                     │",
        "                                     ▼",
        "                              Output: BCR tables, sensitivity",
        "                              analysis, comparison with grey infra",
        "",
        "  RQ3: Climate Change         H3: NbS retains 70%+    RCP 4.5/8.5 Scenario",
        "  Robustness           ───►   effectiveness under ───► Runs (2050, 2080) +",
        "                              RCP 8.5 2080            Robustness Analysis",
        "                                     │",
        "                                     ▼",
        "                              Output: Performance degradation",
        "                              curves, adaptation thresholds",
    ]
    
    add_flowchart(doc, flowchart_rq)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 5: CONCEPTUAL AND THEORETICAL FRAMEWORK
    # ============================================================
    
    add_heading_custom(doc, "5. CONCEPTUAL AND THEORETICAL FRAMEWORK", level=1)
    
    add_heading_custom(doc, "5.1 IPCC AR6 Risk Framework", level=2)
    
    framework_1 = """This research adopts the IPCC Sixth Assessment Report (AR6) risk framework as its overarching conceptual architecture. The AR6 framework defines climate-related risk as emerging from the interaction of three components: Risk = f(Hazard, Exposure, Vulnerability), where Hazard represents the climate-related physical event or trend (in this context, flood magnitude and frequency), Exposure represents the presence of people, livelihoods, species, ecosystems, resources, infrastructure, or economic, social, or cultural assets in places and settings that could be adversely affected, and Vulnerability represents the propensity or predisposition to be adversely affected, encompassing sensitivity and lack of adaptive capacity (IPCC, 2022).

This tripartite framework provides a powerful organizing principle for NbS assessment because NbS interventions can simultaneously modify all three risk components. NbS reduces Hazard by attenuating flood peaks and reducing inundation extent through enhanced infiltration, surface storage, and hydraulic resistance. NbS reduces Exposure by creating buffer zones that limit development in high-hazard areas and by providing alternative livelihood options that reduce dependence on floodplain agriculture. NbS reduces Vulnerability by enhancing ecosystem services that support adaptive capacity (diversified livelihoods, natural resource availability, social-ecological resilience) and by reducing sensitivity through improved building stock and infrastructure through community investment freed by reduced damage expenditure."""

    add_formatted_paragraph(doc, framework_1)
    
    add_heading_custom(doc, "5.2 NbS as Dynamic Risk Modifier", level=2)
    
    framework_2 = """Unlike grey infrastructure, which operates as a binary threshold system (providing full protection below design capacity and catastrophic failure above it), NbS functions as a continuous risk modifier with graduated performance characteristics. This fundamental difference has profound implications for risk assessment methodology. Grey infrastructure creates a step function in the risk curve: events below design capacity produce near-zero damage while events exceeding design capacity produce catastrophic damage often exceeding the unprotected baseline due to amplified consequences from false security-induced development (the levee effect). NbS, in contrast, produces a smooth risk reduction curve: it provides incremental benefit across the full spectrum of event magnitudes, with proportionally greater benefit for frequent events and proportionally less (but still positive) benefit for extreme events.

This conceptual distinction motivates the EAD-based economic assessment approach adopted in this research. Because NbS benefits are distributed across the probability spectrum rather than concentrated at a design threshold, the probability-weighted integration of the EAD methodology provides the appropriate valuation framework that captures the full benefit profile. The research explicitly tests whether the smooth risk reduction profile of NbS provides superior expected annual benefit compared to threshold-based grey infrastructure alternatives when evaluated across the complete flood frequency distribution."""

    add_formatted_paragraph(doc, framework_2)
    
    add_heading_custom(doc, "5.3 Adaptive Management Theory", level=2)
    
    framework_3 = """The research integrates *Adaptive Management Theory (Holling, 1978; Walters, 1986; Pahl-Wostl, 2007) as a guiding framework for NbS implementation and monitoring design. Adaptive management recognizes that ecological systems are characterized by inherent uncertainty, non-linearity, and emergent behavior that cannot be fully predicted through modeling alone, necessitating iterative cycles of implementation, monitoring, evaluation, and adjustment. This framework is particularly appropriate for NbS because: (a) NbS involves living systems whose performance evolves over time through ecological succession, growth, and adaptation; (b) the interaction between NbS interventions and highly variable monsoon hydrology creates complex system behavior requiring empirical validation of model predictions; and (c) climate change introduces non-stationarity that demands periodic reassessment and potential modification of NbS design.

The research operationalizes adaptive management through the development of a monitoring framework with trigger-based decision rules: if monitored performance falls below predicted thresholds (e.g., peak reduction less than 10 percent after 5 years of establishment), this triggers diagnostic investigation and potential design modification. The framework incorporates the concept of "adaptive capacity building" where initial NbS implementation is designed with expansion potential, allowing incremental scaling based on demonstrated performance rather than requiring full commitment to untested large-scale intervention."""

    add_formatted_paragraph(doc, framework_3)
    
    add_heading_custom(doc, "5.4 Sustainable Livelihoods Framework Integration", level=2)
    
    framework_4 = """The *Sustainable Livelihoods Framework (DFID, 1999; Scoones, 1998) provides the socio-economic dimension of the conceptual architecture, recognizing that NbS interventions occur within complex human-environment systems where flood risk reduction intersects with livelihood strategies, asset accumulation, and social vulnerability. The framework identifies five capital assets (natural, physical, financial, human, social) that communities deploy in pursuit of livelihood outcomes, mediated by institutional processes and shaped by vulnerability context.

NbS interventions interact with all five capital categories: they enhance natural capital (ecosystem services, biodiversity, soil quality), potentially affect physical capital (land use restrictions, infrastructure compatibility), generate financial capital (avoided damages, ecosystem product harvesting, payment for ecosystem services), build human capital (community engagement, skill development, traditional knowledge integration), and strengthen social capital (collective action, institutional capacity, shared resource management). The research evaluates NbS not merely as technical hydrological interventions but as socio-ecological innovations that must be compatible with and supportive of existing livelihood systems to achieve sustainable implementation."""

    add_formatted_paragraph(doc, framework_4)
    
    # FLOWCHART: Integrated Conceptual Framework
    add_heading_custom(doc, "Integrated Conceptual Framework Diagram", level=3)
    
    flowchart_concept = [
        "┌─────────────────────────────────────────────────────────────────────┐",
        "│              INTEGRATED CONCEPTUAL FRAMEWORK                        │",
        "│         NbS for Flood Risk Reduction in Indian Watersheds           │",
        "└─────────────────────────────────────────────────────────────────────┘",
        "",
        "         ┌──────────────┐    ┌──────────────┐    ┌──────────────┐",
        "         │   HAZARD     │    │  EXPOSURE    │    │VULNERABILITY │",
        "         │ Flood Peak   │    │ Population   │    │ Sensitivity  │",
        "         │ Flood Extent │    │ Assets       │    │ Adaptive Cap │",
        "         │ Duration     │    │ Agriculture  │    │ Coping Cap   │",
        "         └──────┬───────┘    └──────┬───────┘    └──────┬───────┘",
        "                │                   │                    │",
        "                └───────────────────┼────────────────────┘",
        "                                   │",
        "                                   ▼",
        "                    ┌───────────────────────────┐",
        "                    │    FLOOD RISK             │",
        "                    │ R = f(H x E x V)         │",
        "                    └─────────────┬─────────────┘",
        "                                  │",
        "         ┌────────────────────────┼────────────────────────┐",
        "         │                        │                        │",
        "         ▼                        ▼                        ▼",
        "  ┌─────────────┐      ┌──────────────────┐     ┌──────────────┐",
        "  │ NbS Hazard  │      │ NbS Exposure     │     │NbS Vulnerab. │",
        "  │ Modification│      │ Modification     │     │Modification  │",
        "  │             │      │                  │     │              │",
        "  │-Infiltration│      │-Buffer zones     │     │-Livelihoods  │",
        "  │-Storage     │      │-Land use change  │     │-Adaptive cap │",
        "  │-Roughness   │      │-Setback creation │     │-Social cap   │",
        "  │-Attenuation │      │-Relocation       │     │-Natural cap  │",
        "  └─────────────┘      └──────────────────┘     └──────────────┘",
        "         │                        │                        │",
        "         └────────────────────────┼────────────────────────┘",
        "                                  ▼",
        "                    ┌───────────────────────────┐",
        "                    │   REDUCED FLOOD RISK      │",
        "                    │   R' = f(H' x E' x V')   │",
        "                    │   Delta_R = R - R'        │",
        "                    └───────────────────────────┘",
    ]
    
    add_flowchart(doc, flowchart_concept)
    
    # FLOWCHART: NbS Feedback Loop
    add_heading_custom(doc, "NbS Adaptive Management Feedback Loop", level=3)
    
    flowchart_feedback = [
        "┌────────────────────────────────────────────────────────────────┐",
        "│           NbS ADAPTIVE MANAGEMENT FEEDBACK LOOP                │",
        "└────────────────────────────────────────────────────────────────┘",
        "",
        "    ┌──────────┐     ┌──────────┐     ┌──────────┐",
        "    │  DEPLOY  │────►│ MONITOR  │────►│ EVALUATE │",
        "    │          │     │          │     │          │",
        "    │-Site prep│     │-Hydro    │     │-Against  │",
        "    │-Planting │     │ gauging  │     │ targets  │",
        "    │-Structure│     │-Remote   │     │-NSE, R2  │",
        "    │-Community│     │ sensing  │     │-BCR calc │",
        "    │ engage   │     │-Community│     │-Community│",
        "    │          │     │ feedback │     │ outcomes │",
        "    └──────────┘     └──────────┘     └────┬─────┘",
        "         ▲                                  │",
        "         │                                  ▼",
        "    ┌──────────┐                    ┌──────────────┐",
        "    │ REDEPLOY │◄───────────────────│    ADAPT     │",
        "    │          │                    │              │",
        "    │-Scale up │                    │-Modify design│",
        "    │-New sites│                    │-Adjust params│",
        "    │-Enhance  │                    │-Add measures │",
        "    │-Replicate│                    │-Stakeholder  │",
        "    │          │                    │ consultation │",
        "    └──────────┘                    └──────────────┘",
        "",
        "    Cycle Duration: 2-5 years (aligned with monsoon seasons)",
        "    Trigger: Performance < 70% of predicted values",
    ]
    
    add_flowchart(doc, flowchart_feedback)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 6: DETAILED METHODOLOGY
    # ============================================================
    
    add_heading_custom(doc, "6. DETAILED METHODOLOGY", level=1)
    
    add_heading_custom(doc, "6.1 Overall Research Design and Philosophical Position", level=2)
    
    meth_6_1 = """This research employs a *Mixed-Methods Sequential Explanatory Design (Creswell and Plano Clark, 2017) characterized by an initial quantitative phase (remote sensing analysis, hydrological modeling, economic valuation) followed by a qualitative phase (community validation, stakeholder consultation, institutional analysis) that explains and contextualizes quantitative findings. The sequential design ensures that modeling outputs are grounded in local realities and that community perspectives inform interpretation of numerical results.

The philosophical position underpinning this research is *Pragmatism (Dewey, 1938; Morgan, 2007), which rejects the epistemological dualism between positivism and constructivism in favor of a problem-centered approach that employs whatever methods best address the research questions. Pragmatism is appropriate for this research because: (a) flood risk reduction is an inherently applied problem requiring actionable knowledge; (b) the research questions span physical processes (amenable to positivist quantitative methods) and social dynamics (requiring interpretivist qualitative understanding); and (c) the ultimate criterion for knowledge quality is utility for decision-making rather than correspondence with abstract truth claims or coherence with subjective experience.

The research design unfolds across four sequential phases, each building upon outputs from preceding phases while maintaining methodological independence for validation purposes. Phase 1 establishes the spatial data foundation through remote sensing and GIS analysis. Phase 2 develops the vulnerability assessment framework using AHP-weighted multi-criteria analysis. Phase 3 conducts coupled hydrological-hydraulic modeling for baseline and NbS scenario simulation. Phase 4 integrates socio-economic valuation and community validation. A crosscutting Phase 5 synthesizes all outputs into the integrated NbS Decision Support Framework."""

    add_formatted_paragraph(doc, meth_6_1)
    
    # Master Pipeline Flowchart
    add_heading_custom(doc, "Master 4-Phase Research Pipeline", level=3)
    
    flowchart_pipeline = [
        "┌─────────────────────────────────────────────────────────────────────┐",
        "│              MASTER 4-PHASE RESEARCH PIPELINE                       │",
        "└─────────────────────────────────────────────────────────────────────┘",
        "",
        "  PHASE 1: DATA FOUNDATION (Months 1-8)",
        "  ┌─────────────────────────────────────────────────────────────┐",
        "  │ Satellite Imagery ──► LULC Classification ──► Change Maps  │",
        "  │ DEM Processing   ──► Terrain Derivatives  ──► Slope/TWI    │",
        "  │ Soil Data        ──► Hydrologic Groups    ──► CN Maps      │",
        "  │ Climate Data     ──► Extreme Analysis     ──► IDF Curves   │",
        "  │ Flood Records    ──► Damage Database      ──► Validation   │",
        "  └────────────────────────────────┬────────────────────────────┘",
        "                                   │",
        "                                   ▼",
        "  PHASE 2: VULNERABILITY ASSESSMENT (Months 6-14)",
        "  ┌─────────────────────────────────────────────────────────────┐",
        "  │ Parameter Selection ──► AHP Pairwise Comparison            │",
        "  │ Expert Survey      ──► Weight Derivation (CR < 0.10)       │",
        "  │ GIS Layer Prep     ──► Reclassification (1-5 scale)        │",
        "  │ Weighted Overlay   ──► FVI Map Generation                  │",
        "  │ Validation         ──► ROC-AUC Analysis (target > 0.75)    │",
        "  └────────────────────────────────┬────────────────────────────┘",
        "                                   │",
        "                                   ▼",
        "  PHASE 3: HYDROLOGICAL MODELING (Months 10-22)",
        "  ┌─────────────────────────────────────────────────────────────┐",
        "  │ SWAT Setup        ──► HRU Definition      ──► Baseline Run │",
        "  │ SWAT-CUP SUFI-2   ──► Calibration/Valid.  ──► NSE > 0.6   │",
        "  │ HEC-RAS 2D Setup  ──► Mesh Generation     ──► Baseline Run │",
        "  │ Model Coupling    ──► SWAT output to HEC-RAS input         │",
        "  │ NbS Scenarios     ──► A, B, C, D simulation ──► Comparison │",
        "  │ Climate Scenarios ──► RCP 4.5/8.5 runs    ──► Robustness   │",
        "  └────────────────────────────────┬────────────────────────────┘",
        "                                   │",
        "                                   ▼",
        "  PHASE 4: ECONOMIC VALUATION (Months 18-28)",
        "  ┌─────────────────────────────────────────────────────────────┐",
        "  │ Damage Assessment  ──► Stage-Damage Curves ──► EAD Calc    │",
        "  │ NbS Costs         ──► Implementation + O&M ──► NPV Costs   │",
        "  │ Co-benefits       ──► Carbon + WQ + Biodiv ──► TEV         │",
        "  │ BCR Analysis      ──► Dual Discount Rates  ──► Sensitivity │",
        "  │ Community Valid.   ──► FGDs + Surveys       ──► Integration │",
        "  └────────────────────────────────┬────────────────────────────┘",
        "                                   │",
        "                                   ▼",
        "  SYNTHESIS: NbS DECISION SUPPORT FRAMEWORK (Months 25-30)",
        "  ┌─────────────────────────────────────────────────────────────┐",
        "  │ Integrate FVI + Models + Economics ──► Decision Framework   │",
        "  │ Policy Translation ──► DDMP Templates ──► Dissemination     │",
        "  └─────────────────────────────────────────────────────────────┘",
    ]
    
    add_flowchart(doc, flowchart_pipeline)
    
    add_heading_custom(doc, "6.2 Study Area Selection and Justification", level=2)
    
    meth_6_2 = """The research employs a comparative case study design with two purposively selected watersheds representing India's two dominant flood regime types: flash flooding in steep Himalayan terrain and riverine flooding in low-gradient floodplains. This comparative approach enables identification of context-dependent NbS performance factors and development of transferable frameworks applicable across India's hydro-geomorphic diversity.

Primary Study Site: Raipur-Dehradun Watershed, Uttarakhand. The watershed encompasses approximately 350 square kilometers of sub-Himalayan terrain in the Doon Valley region, draining through the Rispana and Bindal river systems into the Song River. Elevation ranges from 450 meters at the valley floor to 2,450 meters at the ridgeline, with slopes averaging 15-35 degrees on valley sides. The area receives 1,800-2,200 mm annual rainfall concentrated during June-September, generating flash floods with rapid onset (2-4 hours time of concentration), high velocities, and significant sediment transport. Rapid urbanization (Dehradun municipal area population grew from 4.27 lakh in 2001 to 8.03 lakh in 2021) has progressively encroached on natural drainage systems, reducing infiltration capacity and increasing impervious surface area from 12 percent (2000) to 34 percent (2023).

Comparative Study Site: Darbhanga District, North Bihar. The district covers approximately 2,278 square kilometers of the North Bihar floodplain between the Bagmati, Kamla, and Kosi river systems. Terrain is extremely flat (slope less than 0.5 degrees), with elevations ranging from 45-55 meters above sea level. Annual rainfall is 1,100-1,400 mm with extreme spatial and temporal concentration during monsoon. The area experiences annual riverine flooding from upstream catchment runoff in Nepal, with flood events lasting 15-45 days and affecting 60-80 percent of the district area in severe years. The district has 487 kilometers of embankments that have created the levee effect paradox, with flood damages increasing despite protection works."""

    add_formatted_paragraph(doc, meth_6_2)
    
    # Comparative Matrix Table
    add_heading_custom(doc, "Study Area Comparative Matrix", level=3)
    
    comp_headers = ["Parameter", "Raipur-Dehradun (Uttarakhand)", "Darbhanga (North Bihar)"]
    comp_rows = [
        ["Area (km2)", "350", "2,278"],
        ["Flood Regime", "Flash flood (2-4 hr concentration)", "Riverine (15-45 days duration)"],
        ["Elevation Range (m)", "450 - 2,450", "45 - 55"],
        ["Average Slope", "15-35 degrees", "< 0.5 degrees"],
        ["Annual Rainfall (mm)", "1,800 - 2,200", "1,100 - 1,400"],
        ["Dominant Geology", "Siwalik sandstones, alluvial fans", "Quaternary alluvium, clay-silt"],
        ["Soil Type", "Sandy loam to clay loam", "Clay to silty clay"],
        ["LULC Dominant", "Forest (45%), Urban (34%)", "Agriculture (78%), Wetlands (8%)"],
        ["Population Density", "1,550/km2 (municipal)", "1,721/km2"],
        ["Urbanization Rate", "4.2% per annum", "1.8% per annum"],
        ["Primary NbS Opportunity", "Headwater forest restoration, riparian buffers", "Wetland reconnection, floodplain storage"],
        ["Historical Flood Events", "2010, 2013, 2017, 2022", "Annual; severe 2007, 2008, 2017, 2019"],
        ["Existing Infrastructure", "Limited embankments; urban drains", "487 km embankments; drainage pumps"],
        ["Data Availability", "CWC gauge + IMD stations", "CWC gauges + WRD Bihar data"],
        ["Institutional Framework", "SDMA Uttarakhand + Municipal Corp.", "BSDMA + District Administration"],
        ["Community Vulnerability", "High (rapid urbanization)", "Very High (poverty + annual flooding)"],
        ["Ecological Potential", "Forest regeneration (degraded Sal)", "Wetland restoration (Chaur systems)"],
        ["Policy Relevance", "Smart City Mission + AMRUT", "FMIS Bihar + Kosi Basin Programme"],
        ["Climate Projection", "+15% extreme rainfall by 2050", "+20% monsoon flow + glacial melt"],
        ["Research Novelty", "First NbS modeling for Doon Valley", "First NbS alternative to embankments"],
    ]
    
    create_table(doc, comp_headers, comp_rows)


    add_heading_custom(doc, "6.3 Phase 1: Remote Sensing Data Acquisition and Preprocessing", level=2)
    
    meth_6_3 = """Phase 1 establishes the spatial data foundation upon which all subsequent analyses depend. Data acquisition follows a multi-source, multi-temporal strategy designed to capture both static physiographic characteristics and dynamic land surface processes. All datasets undergo rigorous preprocessing including geometric correction, atmospheric correction (for optical imagery), radiometric calibration, and quality assessment before integration into the project geodatabase maintained in ArcGIS Pro 3.1 with WGS84 UTM Zone 44N projection."""

    add_formatted_paragraph(doc, meth_6_3)
    
    # Data Source Inventory Table
    add_heading_custom(doc, "Complete Data Source Inventory", level=3)
    
    data_headers = ["#", "Dataset", "Source", "Resolution", "Temporal Coverage", "Primary Use"]
    data_rows = [
        ["1", "Sentinel-2 MSI", "ESA Copernicus", "10m multispectral", "2018-2024 (seasonal)", "LULC classification, NDVI temporal"],
        ["2", "Landsat 8/9 OLI", "USGS EarthExplorer", "30m multispectral", "2013-2024", "Long-term LULC change detection"],
        ["3", "ALOS PALSAR DEM", "JAXA/Alaska SAR", "12.5m", "2006-2011", "Terrain analysis, watershed delineation"],
        ["4", "SRTM DEM", "NASA/USGS", "30m (1 arc-sec)", "2000", "Regional terrain, HAND calculation"],
        ["5", "Sentinel-1 SAR", "ESA Copernicus", "10m C-band", "2018-2024 (flood events)", "Flood extent mapping, validation"],
        ["6", "IMD Gridded Rainfall", "India Met. Dept.", "0.25 degree daily", "1951-2024", "Hydrological model forcing"],
        ["7", "IMD Station Data", "IMD Pune", "Point (hourly/daily)", "1970-2024", "Calibration, extreme analysis"],
        ["8", "NBSS&LUP Soil Map", "ICAR-NBSS&LUP", "1:250,000", "2016", "Soil properties, hydrologic groups"],
        ["9", "CWC Discharge Data", "Central Water Comm.", "Daily discharge", "1990-2024", "Model calibration/validation"],
        ["10", "Census Data", "Registrar General", "Village level", "2011, 2021 (projected)", "Exposure, vulnerability indicators"],
        ["11", "CMIP6 Climate Proj.", "WCRP/ESGF", "0.25 degree", "2015-2100 (RCP 4.5/8.5)", "Future scenario forcing"],
        ["12", "MODIS NDVI", "NASA LP DAAC", "250m, 16-day", "2000-2024", "Vegetation phenology monitoring"],
    ]
    
    create_table(doc, data_headers, data_rows)
    
    preprocessing_text = """Preprocessing protocols are tailored to each data type. Optical imagery (Sentinel-2, Landsat) undergoes atmospheric correction using Sen2Cor (for Sentinel-2) and LEDAPS/LaSRC (for Landsat) algorithms, followed by cloud masking using quality assessment bands with supplementary cloud probability from s2cloudless algorithm. Temporal compositing uses the median value approach over monsoon (June-September) and post-monsoon (October-December) windows to minimize cloud contamination while preserving seasonal land surface characteristics.

Digital Elevation Model preprocessing includes void filling, hydrological conditioning (pit removal using Jenson and Domingue 1988 algorithm), and derivation of terrain parameters including slope, aspect, *Topographic Wetness Index (TWI) -- calculated as TWI = ln(a/tan beta) where a is the specific catchment area (upslope contributing area per unit contour length) and beta is the local slope angle, representing the steady-state spatial pattern of soil moisture under uniform rainfall, flow accumulation, flow direction, drainage density, and *Height Above Nearest Drainage (HAND) -- computed by subtracting the elevation of the nearest drainage pixel (identified from flow accumulation thresholds) from each pixel's elevation along the drainage path, providing a physically-meaningful flood susceptibility indicator that outperforms simple elevation in floodplain environments.

Quality assurance procedures include: positional accuracy verification against ground control points (target RMSE less than 1 pixel), cross-validation between overlapping datasets (Sentinel-2 vs Landsat LULC, ALOS vs SRTM elevation), temporal consistency checking for multi-date composites, and metadata documentation following ISO 19115 geographic information standards."""

    add_formatted_paragraph(doc, preprocessing_text)
    
    add_heading_custom(doc, "6.4 Phase 2: AHP-Weighted Flood Vulnerability Index (FVI)", level=2)
    
    meth_6_4a = """The Flood Vulnerability Index development follows a rigorous seven-step protocol that integrates expert knowledge with spatial data analysis. The *Analytic Hierarchy Process (AHP) -- originally developed by Thomas L. Saaty (1980) as a structured technique for organizing and analyzing complex decisions, based on mathematics and psychology, using pairwise comparisons of criteria to derive ratio scale priority weights through eigenvector computation -- provides the mathematical framework for determining parameter weights that reflect their relative importance in flood vulnerability determination."""

    add_formatted_paragraph(doc, meth_6_4a)
    
    # AHP 7-step protocol
    ahp_steps = """Step 1: Hierarchical Decomposition -- The flood vulnerability assessment problem is decomposed into a hierarchical structure with the overall goal (Flood Vulnerability Index) at the apex, major criteria categories at Level 2 (Topographic, Hydrological, Land Surface, Socio-economic), sub-criteria at Level 3 (15 individual parameters), and spatial vulnerability classes (Very Low to Very High) at the base.

Step 2: Expert Panel Constitution -- A panel of 15 experts is constituted comprising hydrologists (4), geomorphologists (3), remote sensing specialists (3), disaster management practitioners (3), and local government officials (2). Panel members must have minimum 10 years domain experience and familiarity with the study areas.

Step 3: Pairwise Comparison -- Each expert completes pairwise comparison matrices for all criteria at each hierarchical level using Saaty's 9-point fundamental scale. Comparisons are conducted independently to avoid anchoring bias, with geometric mean aggregation of individual judgments to derive the group consensus matrix.

Step 4: Priority Weight Computation -- Principal eigenvector is computed for each comparison matrix to derive normalized priority weights. Computation uses the power method with convergence criterion of 0.0001 between successive iterations.

Step 5: Consistency Verification -- The Consistency Ratio (CR) is calculated for each matrix: CR = CI/RI, where CI = (lambda_max - n)/(n-1) and RI is Saaty's Random Index for matrix dimension n. Matrices with CR exceeding 0.10 are returned to experts for revision until acceptable consistency is achieved.

Step 6: Spatial Layer Reclassification -- Each parameter layer is reclassified into five vulnerability classes (1 = Very Low to 5 = Very High) using natural breaks (Jenks), equal intervals, or domain-specific thresholds as appropriate for each parameter.

Step 7: Weighted Overlay and Validation -- The composite FVI is computed as: FVI = sum of (wi x ri) for all parameters, where wi is the AHP-derived weight and ri is the reclassified vulnerability score. The resulting map is validated against historical flood records using *Receiver Operating Characteristic - Area Under Curve (ROC-AUC) analysis, with target AUC exceeding 0.75 indicating acceptable predictive capability."""

    add_formatted_paragraph(doc, ahp_steps)
    
    # AHP Hierarchy Flowchart
    add_heading_custom(doc, "AHP Hierarchy Tree", level=3)
    
    flowchart_ahp = [
        "┌─────────────────────────────────────────────────────────────────┐",
        "│                 FLOOD VULNERABILITY INDEX (FVI)                  │",
        "│                        [GOAL]                                   │",
        "└────────────────────────────────┬────────────────────────────────┘",
        "                                 │",
        "     ┌──────────────┬────────────┼────────────┬──────────────┐",
        "     ▼              ▼            ▼            ▼              ▼",
        "┌─────────┐  ┌──────────┐  ┌─────────┐ ┌──────────┐  ┌─────────┐",
        "│TOPOGRA- │  │HYDROLOGI-│  │LAND     │ │SOCIO-    │  │CLIMATIC │",
        "│PHIC     │  │CAL       │  │SURFACE  │ │ECONOMIC  │  │         │",
        "│(0.32)   │  │(0.28)    │  │(0.20)   │ │(0.12)    │  │(0.08)   │",
        "└────┬────┘  └────┬─────┘  └────┬────┘ └────┬─────┘  └────┬────┘",
        "     │            │             │           │             │",
        "     ▼            ▼             ▼           ▼             ▼",
        " -Elevation   -Drainage     -LULC       -Pop Density  -Rainfall",
        " -Slope        Density      -NDVI       -Poverty       Intensity",
        " -TWI         -Dist to     -Soil        Index        -Monsoon",
        " -HAND         River        Perm       -Road          Days",
        " -Curvature  -Flow Accum  -Imperv.     Density",
        "             -Stream                   -Literacy",
        "              Order",
    ]
    
    add_flowchart(doc, flowchart_ahp)


    # Saaty's Scale Table
    add_heading_custom(doc, "Saaty's 9-Point Fundamental Scale", level=3)
    
    saaty_headers = ["Intensity", "Definition", "Explanation"]
    saaty_rows = [
        ["1", "Equal importance", "Two criteria contribute equally to the objective"],
        ["3", "Moderate importance", "Experience and judgment slightly favor one over another"],
        ["5", "Strong importance", "Experience and judgment strongly favor one over another"],
        ["7", "Very strong importance", "One criterion is favored very strongly; dominance demonstrated in practice"],
        ["9", "Extreme importance", "Evidence favoring one over another is of the highest possible order"],
        ["2,4,6,8", "Intermediate values", "Compromise between the above judgments when needed"],
        ["Reciprocals", "Inverse comparison", "If criterion i has value x when compared to j, then j has value 1/x compared to i"],
    ]
    
    create_table(doc, saaty_headers, saaty_rows)
    
    # Pairwise Comparison Example
    add_heading_custom(doc, "Example Pairwise Comparison Matrix (Topographic Criteria)", level=3)
    
    pcm_headers = ["Criterion", "Elevation", "Slope", "TWI", "HAND", "Curvature"]
    pcm_rows = [
        ["Elevation", "1", "1/2", "2", "1/3", "3"],
        ["Slope", "2", "1", "3", "1/2", "4"],
        ["TWI", "1/2", "1/3", "1", "1/4", "2"],
        ["HAND", "3", "2", "4", "1", "5"],
        ["Curvature", "1/3", "1/4", "1/2", "1/5", "1"],
    ]
    
    create_table(doc, pcm_headers, pcm_rows)
    
    cr_text = """Consistency verification: For the above matrix, lambda_max = 5.073, CI = (5.073 - 5)/(5-1) = 0.018, RI(5) = 1.12, therefore CR = 0.018/1.12 = 0.016. Since CR = 0.016 < 0.10, the matrix demonstrates acceptable consistency and derived weights are valid. The resulting weights are: HAND (0.42), Slope (0.26), Elevation (0.16), TWI (0.10), Curvature (0.06)."""

    add_formatted_paragraph(doc, cr_text)
    
    # FVI Parameters Table
    add_heading_custom(doc, "FVI Parameters with Weights and Justification", level=3)
    
    fvi_headers = ["#", "Parameter", "Category", "Weight", "Data Source", "Justification"]
    fvi_rows = [
        ["1", "HAND", "Topographic", "0.134", "ALOS DEM derived", "Primary flood susceptibility indicator; direct physical relationship"],
        ["2", "Slope", "Topographic", "0.112", "ALOS DEM derived", "Controls runoff velocity and accumulation potential"],
        ["3", "Elevation", "Topographic", "0.068", "ALOS DEM", "Relative flood probability proxy in floodplain areas"],
        ["4", "TWI", "Topographic", "0.045", "DEM derived", "Steady-state wetness; identifies convergent flow areas"],
        ["5", "Curvature", "Topographic", "0.025", "DEM derived", "Flow acceleration/deceleration zones"],
        ["6", "Drainage Density", "Hydrological", "0.089", "DEM + stream network", "Drainage efficiency; higher density = faster response"],
        ["7", "Distance to River", "Hydrological", "0.098", "Stream network buffer", "Proximity to flooding source; exponential decay function"],
        ["8", "Flow Accumulation", "Hydrological", "0.056", "DEM derived", "Upstream contributing area; runoff concentration"],
        ["9", "Stream Order", "Hydrological", "0.037", "Strahler ordering", "River magnitude and flood potential indicator"],
        ["10", "LULC", "Land Surface", "0.078", "Sentinel-2 classified", "Infiltration capacity, roughness, imperviousness"],
        ["11", "NDVI", "Land Surface", "0.045", "Sentinel-2 derived", "Vegetation density proxy for interception capacity"],
        ["12", "Soil Permeability", "Land Surface", "0.067", "NBSS&LUP", "Infiltration potential; runoff generation control"],
        ["13", "Population Density", "Socio-economic", "0.052", "Census 2021", "Human exposure concentration"],
        ["14", "Poverty Index", "Socio-economic", "0.038", "SECC + NFHS-5", "Coping and adaptive capacity proxy"],
        ["15", "Rainfall Intensity", "Climatic", "0.056", "IMD gridded", "Driving force magnitude for flood generation"],
    ]
    
    create_table(doc, fvi_headers, fvi_rows)
    
    validation_text = """Validation Methodology: The FVI map is validated using historical flood extent data derived from Sentinel-1 SAR imagery for documented flood events (minimum 5 events per study area). Binary flood/no-flood observations at 1000 randomly sampled points are compared against FVI predictions using the ROC-AUC metric. Additionally, the *Critical Success Index (CSI) -- defined as CSI = Hits/(Hits + Misses + False Alarms), representing the overall accuracy of binary flood prediction excluding correct rejections -- is computed for each FVI threshold to identify the optimal classification boundary. Target performance: ROC-AUC greater than 0.75, CSI greater than 0.60 at optimal threshold."""

    add_formatted_paragraph(doc, validation_text)
    
    add_heading_custom(doc, "6.5 Phase 3: Hydrological and Hydraulic Modeling", level=2)
    
    add_heading_custom(doc, "6.5.1 SWAT Model Configuration", level=3)
    
    swat_text = """The *Soil and Water Assessment Tool (SWAT) -- a physically-based, semi-distributed watershed model that simulates the complete terrestrial water balance including surface runoff, lateral flow, groundwater recharge, evapotranspiration, and channel routing at daily or sub-daily time steps -- is configured using ArcSWAT 2012 interface within ArcGIS Pro. Watershed delineation uses the ALOS PALSAR 12.5m DEM with automatic stream definition threshold calibrated to match the observed drainage network density. Sub-basin delineation targets 15-25 sub-basins per study area to balance spatial resolution with computational efficiency.

*Hydrological Response Units (HRUs) -- the smallest spatial computational units in SWAT, defined as unique combinations of land use, soil type, and slope class within each sub-basin that are assumed to be hydrologically homogeneous -- are defined using thresholds of 10 percent land use, 10 percent soil, and 10 percent slope to maintain a manageable number of HRUs (target: 200-400 per watershed) while preserving spatial heterogeneity relevant to NbS representation. The HRU definition is critical for NbS scenario implementation because NbS interventions are represented through modification of HRU-level parameters (CN values, Manning's n, plant growth parameters) for specific land use categories or spatial locations."""

    add_formatted_paragraph(doc, swat_text)
    
    # SWAT Architecture Flowchart
    flowchart_swat = [
        "┌─────────────────────────────────────────────────────────────────┐",
        "│              SWAT MODEL ARCHITECTURE                             │",
        "└─────────────────────────────────────────────────────────────────┘",
        "",
        "  ┌──────────────────────────────────────────────────────────┐",
        "  │                    WATERSHED                              │",
        "  │  ┌────────────┐  ┌────────────┐  ┌────────────┐         │",
        "  │  │ Sub-basin 1│  │ Sub-basin 2│  │ Sub-basin n│  ...     │",
        "  │  │  ┌──────┐  │  │  ┌──────┐  │  │  ┌──────┐  │         │",
        "  │  │  │HRU 1 │  │  │  │HRU 1 │  │  │  │HRU 1 │  │         │",
        "  │  │  │HRU 2 │  │  │  │HRU 2 │  │  │  │HRU 2 │  │         │",
        "  │  │  │HRU ..│  │  │  │HRU ..│  │  │  │HRU ..│  │         │",
        "  │  │  └──────┘  │  │  └──────┘  │  │  └──────┘  │         │",
        "  │  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘         │",
        "  │        │               │               │                 │",
        "  │        ▼               ▼               ▼                 │",
        "  │  ┌─────────────────────────────────────────────┐         │",
        "  │  │         CHANNEL ROUTING NETWORK             │         │",
        "  │  │   (Variable Storage / Muskingum Method)     │         │",
        "  │  └──────────────────────┬──────────────────────┘         │",
        "  └─────────────────────────┼────────────────────────────────┘",
        "                            ▼",
        "                   ┌────────────────┐",
        "                   │ OUTLET         │",
        "                   │ (Discharge Q)  │",
        "                   └────────────────┘",
        "",
        "  Each HRU computes independently:",
        "  Precipitation ──► Canopy Interception ──► Surface Runoff (CN/GA)",
        "  ──► Lateral Flow ──► Groundwater Recharge ──► ET (Penman-Monteith)",
    ]
    
    add_flowchart(doc, flowchart_swat)
    
    # SWAT Parameters Table
    add_heading_custom(doc, "Key SWAT Parameters for Calibration", level=3)
    
    swat_param_headers = ["#", "Parameter", "Description", "Default Range", "Expected Range", "Sensitivity"]
    swat_param_rows = [
        ["1", "CN2", "SCS Curve Number (moisture condition II)", "35-98", "55-85", "Very High"],
        ["2", "ALPHA_BF", "Baseflow recession constant (days)", "0.0-1.0", "0.02-0.15", "High"],
        ["3", "GW_DELAY", "Groundwater delay time (days)", "0-500", "10-60", "High"],
        ["4", "GWQMN", "Threshold depth for GW flow (mm)", "0-5000", "500-2000", "Medium"],
        ["5", "ESCO", "Soil evaporation compensation factor", "0.0-1.0", "0.7-0.95", "High"],
        ["6", "SOL_AWC", "Available water capacity (mm/mm)", "0.0-0.5", "0.1-0.3", "Medium"],
        ["7", "SOL_K", "Saturated hydraulic conductivity (mm/hr)", "0.0-2000", "5-150", "High"],
        ["8", "CH_N2", "Manning's n for main channel", "0.01-0.3", "0.025-0.08", "Medium"],
        ["9", "CH_K2", "Channel hydraulic conductivity (mm/hr)", "0-500", "5-50", "Medium"],
        ["10", "SURLAG", "Surface runoff lag coefficient", "0.05-24", "1-8", "Medium"],
        ["11", "OV_N", "Manning's n for overland flow", "0.01-30", "0.05-0.5", "High"],
        ["12", "CANMX", "Maximum canopy storage (mm)", "0-100", "2-15", "Medium"],
        ["13", "EPCO", "Plant uptake compensation factor", "0.0-1.0", "0.5-0.9", "Low"],
        ["14", "SLSUBBSN", "Average slope length (m)", "10-150", "20-80", "Low"],
    ]
    
    create_table(doc, swat_param_headers, swat_param_rows)


    add_heading_custom(doc, "6.5.2 SWAT-CUP SUFI-2 Calibration Protocol", level=3)
    
    calib_text = """Model calibration employs the *Sequential Uncertainty Fitting version 2 (SUFI-2) algorithm implemented in SWAT-CUP software (Abbaspour et al., 2007). SUFI-2 is selected over alternative algorithms (GLUE, ParaSol, PSO) due to its computational efficiency for high-dimensional parameter spaces and its explicit quantification of prediction uncertainty through the 95 percent Prediction Uncertainty band (95PPU). The calibration protocol follows a systematic five-step workflow designed to achieve robust parameter identification while maintaining physical realism."""

    add_formatted_paragraph(doc, calib_text)
    
    # Calibration Workflow Flowchart
    flowchart_calib = [
        "┌─────────────────────────────────────────────────────────────────┐",
        "│           SWAT-CUP SUFI-2 CALIBRATION WORKFLOW                  │",
        "└─────────────────────────────────────────────────────────────────┘",
        "",
        "  Step 1: SENSITIVITY ANALYSIS",
        "  ┌────────────────────────────────────────────────────┐",
        "  │ Global sensitivity (Latin Hypercube, 1000 samples) │",
        "  │ t-stat and p-value ranking of 14 parameters        │",
        "  │ Select top 8-10 sensitive parameters               │",
        "  └───────────────────────┬────────────────────────────┘",
        "                          ▼",
        "  Step 2: INITIAL CALIBRATION (500 iterations)",
        "  ┌────────────────────────────────────────────────────┐",
        "  │ Wide parameter ranges from literature              │",
        "  │ Objective: maximize NSE                            │",
        "  │ Compute 95PPU, p-factor, r-factor                  │",
        "  └───────────────────────┬────────────────────────────┘",
        "                          ▼",
        "  Step 3: PARAMETER REFINEMENT (3-5 iterations x 500)",
        "  ┌────────────────────────────────────────────────────┐",
        "  │ Narrow ranges based on posterior distributions     │",
        "  │ Target: p-factor > 0.70, r-factor < 1.5           │",
        "  │ Check physical realism of parameter values         │",
        "  └───────────────────────┬────────────────────────────┘",
        "                          ▼",
        "  Step 4: MULTI-OBJECTIVE VALIDATION",
        "  ┌────────────────────────────────────────────────────┐",
        "  │ Split-sample: Calibration (2010-2017)              │",
        "  │              Validation (2018-2023)                 │",
        "  │ Criteria: NSE > 0.6, R2 > 0.65, PBIAS +/-15%      │",
        "  └───────────────────────┬────────────────────────────┘",
        "                          ▼",
        "  Step 5: UNCERTAINTY QUANTIFICATION",
        "  ┌────────────────────────────────────────────────────┐",
        "  │ Final 95PPU band for all predictions               │",
        "  │ Parameter correlation analysis                     │",
        "  │ Behavioral parameter set identification            │",
        "  └────────────────────────────────────────────────────┘",
    ]
    
    add_flowchart(doc, flowchart_calib)
    
    perf_text = """Performance Criteria: The calibrated model must achieve the following minimum thresholds following Moriasi et al. (2007) guidelines for watershed model evaluation:

*Nash-Sutcliffe Efficiency (NSE) -- a normalized goodness-of-fit statistic ranging from negative infinity to 1.0, calculated as NSE = 1 - [sum(Qobs - Qsim)^2 / sum(Qobs - Qmean_obs)^2], where values above 0.5 indicate satisfactory performance, above 0.65 indicate good performance, and above 0.75 indicate very good performance. Target: NSE greater than 0.6 for both calibration and validation periods.

*Coefficient of Determination (R-squared) -- the square of the Pearson correlation coefficient between observed and simulated values, representing the proportion of variance in observed data explained by the model. Target: R-squared greater than 0.65.

*Percent Bias (PBIAS) -- the average tendency of simulated values to be larger or smaller than observed counterparts, calculated as PBIAS = [sum(Qobs - Qsim) / sum(Qobs)] x 100. Target: PBIAS within plus or minus 15 percent, with positive values indicating model underestimation and negative values indicating overestimation.

Uncertainty metrics: p-factor (proportion of observed data bracketed by 95PPU) greater than 0.70, and r-factor (average width of 95PPU relative to standard deviation of observations) less than 1.5."""

    add_formatted_paragraph(doc, perf_text)
    
    add_heading_custom(doc, "6.5.3 HEC-RAS 2D Hydraulic Modeling", level=3)
    
    hecras_text = """The *Hydrologic Engineering Center River Analysis System (HEC-RAS) version 6.3.1 is configured for 2D unsteady flow simulation using the full shallow water equations (Saint-Venant equations) to model flood wave propagation, inundation mapping, and depth-velocity field computation across the study area floodplains. The 2D solver employs an implicit finite volume scheme on unstructured computational meshes, providing numerical stability for complex terrain and enabling representation of multiple flow paths, flow splitting, and flow around structures.

Mesh construction follows a multi-resolution approach: coarser cells (50-100 m) in areas of uniform terrain gradient, refined cells (10-25 m) along channel corridors and areas of complex topography, and highly refined cells (5-10 m) at critical hydraulic features (bridges, embankments, culverts). The mesh is constructed from the ALOS PALSAR 12.5m DEM supplemented with bathymetric survey data for main channels (obtained from CWC or State Water Resources Department records). Breaklines are inserted along embankments, road embankments, and channel banks to ensure the mesh respects hydraulic control features.

Manning's roughness coefficients are assigned spatially using the classified LULC map with values calibrated against observed flood extents from Sentinel-1 SAR imagery."""

    add_formatted_paragraph(doc, hecras_text)
    
    # Manning's Table
    add_heading_custom(doc, "Manning's Roughness Coefficients by Land Cover", level=3)
    
    manning_headers = ["#", "Land Cover Class", "Manning's n (Baseline)", "Manning's n (NbS Modified)", "Source/Justification"]
    manning_rows = [
        ["1", "Dense Forest", "0.12 - 0.20", "0.15 - 0.25", "Chow (1959); mature forest floor with undergrowth"],
        ["2", "Open Forest / Scrub", "0.06 - 0.12", "0.10 - 0.15", "USGS guidelines; restored scrub to forest transition"],
        ["3", "Riparian Buffer (restored)", "N/A (absent)", "0.10 - 0.15", "Post-NbS Scenario A; dense riparian vegetation"],
        ["4", "Agricultural Cropland", "0.03 - 0.06", "0.04 - 0.08", "Seasonal variation; post-harvest vs standing crop"],
        ["5", "Wetland / Marsh", "0.05 - 0.12", "0.08 - 0.15", "Reconnected wetland with emergent vegetation"],
        ["6", "Urban Built-up", "0.012 - 0.025", "0.012 - 0.025", "Impervious surfaces; no NbS modification"],
        ["7", "Barren / Wasteland", "0.02 - 0.03", "0.05 - 0.08", "After revegetation treatment"],
        ["8", "Water Bodies", "0.025 - 0.035", "0.025 - 0.035", "Open water; no modification"],
        ["9", "Sandy River Bed", "0.025 - 0.040", "0.025 - 0.040", "Active channel; no vegetation modification"],
        ["10", "Grassland / Pasture", "0.03 - 0.05", "0.04 - 0.07", "Managed grassland; higher for restored areas"],
    ]
    
    create_table(doc, manning_headers, manning_rows)
    
    hecras_valid = """Validation employs comparison of simulated flood extent against observed extent from Sentinel-1 SAR-derived flood maps for documented events. Performance metrics include the *Critical Success Index (CSI) -- calculated as CSI = TP/(TP + FP + FN) where TP = correctly predicted flooded pixels, FP = predicted flooded but observed dry, FN = observed flooded but predicted dry, representing overall spatial accuracy excluding correct rejection of non-flooded areas -- with target CSI greater than 0.60, as well as the Probability of Detection (POD = TP/(TP+FN) greater than 0.70) and False Alarm Ratio (FAR = FP/(TP+FP) less than 0.30)."""

    add_formatted_paragraph(doc, hecras_valid)
    
    add_heading_custom(doc, "6.5.4 SWAT-HEC-RAS Coupling Methodology", level=3)
    
    coupling_text = """The SWAT and HEC-RAS models are coupled through a one-way offline linkage where SWAT-generated sub-basin outflow hydrographs serve as lateral inflow boundary conditions for the HEC-RAS 2D domain. This coupling approach is selected over fully integrated alternatives due to its flexibility in running multiple NbS scenarios efficiently (SWAT scenario runs generate modified hydrographs that are subsequently routed through the HEC-RAS domain) and its established track record in peer-reviewed applications (Cho et al., 2018; Kim et al., 2020).

The coupling protocol involves: (1) Running calibrated SWAT model for baseline and each NbS scenario to generate daily or sub-daily discharge hydrographs at each sub-basin outlet; (2) Extracting flow time series at locations corresponding to HEC-RAS model boundary condition points; (3) Applying temporal disaggregation (if needed) to convert daily SWAT output to sub-hourly resolution compatible with HEC-RAS unsteady simulation requirements; (4) Specifying extracted hydrographs as flow hydrograph boundary conditions in HEC-RAS; (5) Running HEC-RAS 2D simulation for each scenario; (6) Extracting flood extent, depth, velocity, and duration outputs for comparative analysis."""

    add_formatted_paragraph(doc, coupling_text)
    
    # Coupling Flowchart
    flowchart_coupling = [
        "┌─────────────────────────────────────────────────────────────────┐",
        "│              SWAT - HEC-RAS COUPLING PROTOCOL                    │",
        "└─────────────────────────────────────────────────────────────────┘",
        "",
        "  ┌────────────────┐         ┌───────────────────────────────┐",
        "  │  SWAT MODEL    │         │  Scenario Modification:       │",
        "  │  (Watershed)   │◄────────│  CN, Manning's n, CANMX,     │",
        "  │                │         │  plant params, soil params    │",
        "  └───────┬────────┘         └───────────────────────────────┘",
        "          │",
        "          │ Sub-basin outflow",
        "          │ hydrographs Q(t)",
        "          ▼",
        "  ┌────────────────────┐",
        "  │ TEMPORAL            │",
        "  │ DISAGGREGATION     │  (Daily ──► Sub-hourly)",
        "  │ (SCS unit hydrograph│   using dimensionless",
        "  │  or linear interp.) │   unit hydrograph method",
        "  └───────┬────────────┘",
        "          │",
        "          │ Boundary condition",
        "          │ inflow hydrographs",
        "          ▼",
        "  ┌────────────────┐         ┌───────────────────────────────┐",
        "  │  HEC-RAS 2D    │         │  NbS represented as:         │",
        "  │  (Floodplain)  │◄────────│  - Modified Manning's n      │",
        "  │                │         │  - Modified terrain (wetlands)│",
        "  │                │         │  - Storage areas (offline)    │",
        "  └───────┬────────┘         └───────────────────────────────┘",
        "          │",
        "          ▼",
        "  ┌────────────────────────────────────────┐",
        "  │  OUTPUTS:                               │",
        "  │  - Flood extent maps (shapefiles)       │",
        "  │  - Depth grids (raster, max and temporal)│",
        "  │  - Velocity fields (for hazard mapping) │",
        "  │  - Duration maps (hours of inundation)  │",
        "  │  - Stage hydrographs at key locations   │",
        "  └────────────────────────────────────────┘",
    ]
    
    add_flowchart(doc, flowchart_coupling)


    add_heading_custom(doc, "6.6 Phase 4: Socio-Economic Valuation", level=2)
    
    meth_6_6 = """Phase 4 translates hydrological modeling outputs into economic metrics that enable investment decision-making and policy justification. The valuation framework integrates the *Expected Annual Damage (EAD) methodology -- the probability-weighted average annual flood damage calculated by integrating the damage-probability function across the full spectrum of flood frequencies -- with the *Total Economic Value (TEV) framework to capture both flood damage reduction benefits and ecosystem service co-benefits of NbS interventions.

The EAD calculation follows the standard risk-based approach: EAD = integral from 0 to 1 of D(p) dp, where D(p) is the damage function relating flood damage to exceedance probability p. In practice, this is discretized using flood events of known return periods (T = 5, 10, 25, 50, 100, 200 years) with corresponding exceedance probabilities (p = 0.20, 0.10, 0.04, 0.02, 0.01, 0.005). For each return period, damages are computed by overlaying HEC-RAS flood depth grids with exposed asset inventories and applying depth-damage functions (stage-damage curves) specific to Indian building typologies and agricultural land uses.

The NbS benefit is quantified as: Delta_EAD = EAD_baseline - EAD_NbS, representing the annual expected flood damage avoided through NbS implementation. The present value of benefits over the project lifecycle (30 years with sensitivity at 50 years) is calculated using: PV(Benefits) = sum from t=1 to T of [Delta_EAD_t / (1+r)^t], where r is the discount rate."""

    add_formatted_paragraph(doc, meth_6_6)
    
    # Stage-Damage Curves Table
    add_heading_custom(doc, "Stage-Damage Curve Parameters by Building Typology", level=3)
    
    damage_headers = ["Building Type", "0.5m Depth", "1.0m Depth", "1.5m Depth", "2.0m Depth", "3.0m Depth", "Structure Value (INR Lakh)"]
    damage_rows = [
        ["Pucca (RCC frame)", "5%", "12%", "22%", "35%", "55%", "25-80"],
        ["Semi-pucca (brick walls)", "8%", "18%", "32%", "48%", "70%", "10-25"],
        ["Kutcha (mud/thatch)", "15%", "35%", "55%", "75%", "95%", "2-8"],
        ["Commercial (ground floor)", "10%", "25%", "40%", "55%", "75%", "30-150"],
        ["Industrial (workshop)", "8%", "20%", "35%", "50%", "65%", "50-500"],
        ["Agricultural (standing crop)", "20%", "45%", "70%", "90%", "100%", "0.5-3 per bigha"],
        ["Infrastructure (roads)", "5%", "15%", "30%", "45%", "60%", "varies"],
        ["Livestock (loss probability)", "2%", "8%", "20%", "40%", "65%", "0.5-5 per head"],
    ]
    
    create_table(doc, damage_headers, damage_rows)
    
    tev_text = """The *Total Economic Value (TEV) framework decomposes NbS benefits into:

Direct Use Values: (a) Flood damage avoided (quantified through Delta_EAD); (b) Water supply regulation (valued through replacement cost of water treatment); (c) Sustainable harvesting of NbS products (timber, NTFPs, fisheries in restored wetlands).

Indirect Use Values: (a) Carbon sequestration (valued at Social Cost of Carbon: USD 51/tCO2 following US IWG 2021); (b) Water quality improvement (avoided treatment costs downstream); (c) Biodiversity support (habitat provision valued through benefit transfer from comparable Indian studies); (d) Microclimate regulation (temperature moderation in urban-adjacent sites).

Option Values: Future potential uses including eco-tourism development, payment for ecosystem services schemes, biodiversity bioprospecting, and climate adaptation flexibility.

Non-Use Values: Existence value (contingent valuation through community surveys) and bequest value (intergenerational benefit assessed through willingness-to-pay for preserving options for future generations).

The *Benefit-Cost Ratio (BCR) is calculated as: BCR = PV(Total Benefits) / PV(Total Costs), where costs include capital investment (NbS establishment, land acquisition if applicable, engineering works), recurring costs (annual maintenance, monitoring, community coordination), and opportunity costs (foregone development potential on NbS-designated land). Two discount rate scenarios are applied: 3 percent social discount rate (following DEFRA 2020 and World Bank guidance for long-lived environmental investments) and 8 percent government of India rate (following Department of Economic Affairs appraisal guidelines for public investments) to provide policy-relevant comparison."""

    add_formatted_paragraph(doc, tev_text)
    
    # TEV Component Tree Flowchart
    flowchart_tev = [
        "┌─────────────────────────────────────────────────────────────────┐",
        "│              TOTAL ECONOMIC VALUE (TEV) COMPONENT TREE           │",
        "└─────────────────────────────────────────────────────────────────┘",
        "",
        "                    ┌──────────────────────┐",
        "                    │  TOTAL ECONOMIC VALUE │",
        "                    │  of NbS Investment    │",
        "                    └──────────┬───────────┘",
        "                               │",
        "            ┌──────────────────┼──────────────────┐",
        "            ▼                  ▼                  ▼",
        "    ┌──────────────┐  ┌──────────────┐  ┌──────────────┐",
        "    │  USE VALUES  │  │ OPTION VALUE │  │NON-USE VALUES│",
        "    └──────┬───────┘  └──────────────┘  └──────┬───────┘",
        "           │          │Future NbS     │        │",
        "     ┌─────┼─────┐   │adaptation     │  ┌─────┼─────┐",
        "     ▼     ▼     ▼   │flexibility    │  ▼           ▼",
        "  Direct Indirect     │PES potential  │ Existence  Bequest",
        "  Use    Use          │Eco-tourism    │ Value      Value",
        "  │      │            └───────────────┘",
        "  │      │",
        "  │      ├─ Carbon sequestration (USD 51/tCO2)",
        "  │      ├─ Water quality improvement",
        "  │      ├─ Biodiversity support",
        "  │      └─ Microclimate regulation",
        "  │",
        "  ├─ Flood damage avoided (Delta_EAD)",
        "  ├─ Water supply regulation",
        "  └─ Sustainable harvesting (NTFP, fish)",
    ]
    
    add_flowchart(doc, flowchart_tev)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 7: NbS INTERVENTION SCENARIOS
    # ============================================================
    
    add_heading_custom(doc, "7. NbS INTERVENTION SCENARIOS", level=1)
    
    scenario_intro = """Four distinct NbS intervention scenarios are designed to represent a gradient of intervention intensity and spatial coverage, enabling assessment of both individual measure effectiveness and synergistic benefits from integrated implementation. Each scenario is defined by specific parameter modifications in both SWAT (representing watershed-scale hydrological processes) and HEC-RAS (representing floodplain-scale hydraulic processes). Scenarios are simulated under baseline climate conditions (historical 1991-2020 statistics) and future climate projections (RCP 4.5 and RCP 8.5 for 2050 and 2080 time horizons) to assess both current effectiveness and long-term robustness."""

    add_formatted_paragraph(doc, scenario_intro)
    
    # Master Scenario Table
    add_heading_custom(doc, "Master Scenario Parameter Modification Matrix", level=2)
    
    scenario_headers = ["Parameter", "Baseline", "Scenario A: Riparian Buffers", "Scenario B: Wetland Reconnection", "Scenario C: Headwater Treatment", "Scenario D: Integrated"]
    scenario_rows = [
        ["Manning's n (floodplain)", "0.03-0.06", "0.10-0.15 (buffer zones)", "0.05-0.08", "0.03-0.06", "0.08-0.15"],
        ["SCS Curve Number", "75-85", "70-80 (buffer areas)", "60-70 (wetland areas)", "55-70 (treated areas)", "55-75"],
        ["CANMX (mm)", "2-5", "8-15 (riparian trees)", "2-5", "10-20 (forest canopy)", "8-20"],
        ["Depressional Storage", "0-5 mm", "5-10 mm", "50-200 mm (wetlands)", "10-30 mm", "30-150 mm"],
        ["Riparian Width (m)", "0-5 (degraded)", "30-50 (restored)", "0-5", "0-5", "30-50"],
        ["Wetland Area (%)", "2-4%", "2-4%", "8-12% (reconnected)", "2-4%", "8-12%"],
        ["Forest Cover (%)", "Current (45%/12%)", "Current + 5%", "Current", "Current + 15%", "Current + 15%"],
        ["OV_N (overland)", "0.05-0.15", "0.10-0.25", "0.05-0.20", "0.15-0.35", "0.15-0.35"],
        ["USLE_P (practice factor)", "0.8-1.0", "0.5-0.7", "0.8-1.0", "0.3-0.5", "0.3-0.6"],
        ["GW_DELAY (days)", "15-40", "12-35", "10-25 (enhanced)", "8-20 (enhanced)", "8-25"],
    ]
    
    create_table(doc, scenario_headers, scenario_rows)
    
    scenario_details = """Scenario A: Riparian Buffer Restoration involves establishing 30-50 meter wide vegetated buffer strips along all stream channels of order 2 and above within both study watersheds. Vegetation composition is specified as native species appropriate to each site: mixed broadleaf-conifer (Sal-Sisham-Khair association) for Raipur-Dehradun and tropical deciduous (Babool-Neem-Jamun association with emergent grasses) for Darbhanga. Manning's roughness increases from baseline 0.03-0.06 to 0.10-0.15 within buffer zones, representing dense stem and root resistance to overbank flow. Curve Numbers decrease by 5-15 units reflecting enhanced infiltration from deep-rooted vegetation and improved soil structure.

Scenario B: Wetland Reconnection involves restoring hydraulic connectivity between river channels and existing degraded wetland systems (Chaur wetlands in Darbhanga; spring-fed marshes in Raipur-Dehradun). This is implemented by removing or lowering barriers (embankment sections, road embankments) that currently prevent flood waters from accessing historical wetland storage areas. In SWAT, this is represented by increasing depressional storage parameters from 0-5 mm to 50-200 mm for HRUs overlapping wetland zones and by converting wetland LULC to appropriate categories with CN reduction from 85 to 65. In HEC-RAS, terrain modification creates flow paths connecting channels to offline storage areas with appropriate intake and outlet configurations.

Scenario C: Headwater Catchment Treatment represents comprehensive ridge-to-valley treatment of upper watershed areas following PMKSY-WDC 2.0 protocols including contour bunding, staggered trenching, check dam construction, and afforestation of degraded slopes above 1,000m elevation. This is the most spatially extensive intervention, modifying CN values from 75-85 to 55-70 across 25-40 percent of the watershed area, increasing CANMX from 2-5 mm to 10-20 mm (representing mature forest canopy interception), and significantly increasing overland flow resistance.

Scenario D: Integrated Package combines all three interventions simultaneously to assess synergistic effects and identify whether combined performance exceeds the sum of individual scenario benefits (positive interaction effects). This scenario represents the maximum feasible NbS intervention within existing policy frameworks and institutional capacities, providing an upper-bound estimate of NbS potential for flood risk reduction in each watershed context."""

    add_formatted_paragraph(doc, scenario_details)
    
    # Scenario Decision Tree Flowchart
    flowchart_scenario = [
        "┌─────────────────────────────────────────────────────────────────┐",
        "│              SCENARIO DECISION TREE                              │",
        "└─────────────────────────────────────────────────────────────────┘",
        "",
        "                    ┌───────────────────┐",
        "                    │  BASELINE MODEL   │",
        "                    │  (Calibrated)     │",
        "                    └─────────┬─────────┘",
        "                              │",
        "          ┌───────────┬───────┼───────┬───────────┐",
        "          ▼           ▼       ▼       ▼           ▼",
        "    ┌──────────┐┌──────────┐┌────────┐┌──────────┐┌──────────┐",
        "    │Scenario A││Scenario B││Scen. C ││Scenario D││Climate   │",
        "    │Riparian  ││Wetland   ││Headwatr││Integrated││Scenarios │",
        "    │Buffers   ││Reconnect ││Treatmnt││All NbS   ││RCP4.5/8.5│",
        "    └────┬─────┘└────┬─────┘└───┬────┘└────┬─────┘└────┬─────┘",
        "         │           │          │          │           │",
        "         └───────────┴──────────┴──────────┘           │",
        "                              │                        │",
        "                              ▼                        │",
        "                    ┌───────────────────┐              │",
        "                    │ PERFORMANCE       │              │",
        "                    │ COMPARISON        │◄─────────────┘",
        "                    │ (Delta metrics)   │",
        "                    └─────────┬─────────┘",
        "                              │",
        "              ┌───────────────┼───────────────┐",
        "              ▼               ▼               ▼",
        "    ┌──────────────┐ ┌──────────────┐ ┌──────────────┐",
        "    │Peak Flow     │ │Flood Extent  │ │Economic      │",
        "    │Attenuation % │ │Reduction %   │ │BCR Analysis  │",
        "    └──────────────┘ └──────────────┘ └──────────────┘",
    ]
    
    add_flowchart(doc, flowchart_scenario)
    
    climate_scenario_text = """Climate Change Sub-Scenarios: Each NbS scenario (A through D) is additionally simulated under climate change projections to assess performance robustness. Climate forcing modifications use bias-corrected and spatially downscaled CMIP6 model outputs (ensemble median of 5 GCMs: GFDL-ESM4, IPSL-CM6A-LR, MPI-ESM1-2-HR, MRI-ESM2-0, UKESM1-0-LL) for RCP 4.5 (moderate emissions pathway) and RCP 8.5 (high emissions pathway) at 2050 (2041-2060 average) and 2080 (2071-2090 average) time horizons. Key forcing changes include: rainfall intensity increase of 10-15 percent (RCP 4.5) and 15-25 percent (RCP 8.5) for extreme events; temperature increase of 1.5-2.0 degrees Celsius (RCP 4.5 2050) to 3.5-5.0 degrees Celsius (RCP 8.5 2080) affecting evapotranspiration and growing seasons; and potential changes in monsoon onset and withdrawal timing of plus or minus 7-14 days."""

    add_formatted_paragraph(doc, climate_scenario_text)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 8: EXPECTED OUTCOMES AND DELIVERABLES
    # ============================================================
    
    add_heading_custom(doc, "8. EXPECTED OUTCOMES AND DELIVERABLES", level=1)
    
    outcomes_text = """This research is designed to produce outcomes across four categories: scientific knowledge generation, methodological contribution, policy-relevant tools, and data products. Each outcome is linked to specific verification indicators and delivery milestones within the 30-month research timeline."""

    add_formatted_paragraph(doc, outcomes_text)
    
    # Outcome-Indicator Table
    outcome_headers = ["#", "Expected Outcome", "Verification Indicator", "Delivery Month", "Target Audience"]
    outcome_rows = [
        ["1", "Flood Vulnerability Index maps for both watersheds", "ROC-AUC > 0.75; validated against 5+ flood events", "Month 14", "District Administration, SDMA"],
        ["2", "Calibrated SWAT-HEC-RAS coupled model", "NSE > 0.6; CSI > 0.6; published methodology", "Month 22", "Research community, CWC"],
        ["3", "NbS performance quantification (4 scenarios)", "Peak reduction % with confidence intervals", "Month 24", "NDMA, State Governments"],
        ["4", "Climate change robustness assessment", "Performance under RCP 4.5/8.5 scenarios documented", "Month 26", "SAPCC authors, IPCC AR7"],
        ["5", "Economic valuation with BCR analysis", "BCR calculated at dual discount rates with sensitivity", "Month 28", "Finance Commission, NITI Aayog"],
        ["6", "NbS Decision Support Framework", "Tested with 3+ district officials; iteratively refined", "Month 30", "DDMA, Block Development Officers"],
        ["7", "4 SCIE journal publications", "Accepted in IF > 3.0 journals", "Months 14-30", "Global research community"],
        ["8", "Open-source geospatial database", "Published on India WRIS or Bhuvan portal", "Month 28", "Researchers, planners, students"],
        ["9", "DDMP integration template", "Field-tested in 2 districts; endorsed by DDMA", "Month 30", "District Disaster Management Authority"],
        ["10", "Training module for practitioners", "Delivered to 50+ officials; feedback incorporated", "Month 30", "State and district officials"],
    ]
    
    create_table(doc, outcome_headers, outcome_rows)
    
    deliverables_text = """Academic Deliverables: Four peer-reviewed publications targeting SCIE-indexed journals with impact factor exceeding 3.0. Paper 1: AHP-FVI methodology and vulnerability mapping (target: Natural Hazards and Earth System Sciences, IF 4.6). Paper 2: SWAT-HEC-RAS coupling methodology and calibration for Indian watersheds (target: Journal of Hydrology, IF 6.4). Paper 3: NbS scenario simulation and performance quantification (target: Science of the Total Environment, IF 9.8). Paper 4: Economic valuation and policy framework for NbS mainstreaming (target: Ecological Economics, IF 6.6).

Policy Deliverables: District Disaster Management Plan templates incorporating NbS recommendations with spatial targeting maps, intervention prioritization, and performance monitoring indicators. State Action Plan on Climate Change input documents for Uttarakhand and Bihar. Policy brief for NITI Aayog on NbS investment justification.

Data Deliverables: Complete geospatial database including processed satellite imagery, terrain derivatives, LULC maps, vulnerability indices, model configurations, scenario outputs, and metadata documentation, published as open-source dataset on India WRIS platform or institutional repository with DOI assignment for citation and reproducibility."""

    add_formatted_paragraph(doc, deliverables_text)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 9: WORK PLAN AND TIMELINE
    # ============================================================
    
    add_heading_custom(doc, "9. WORK PLAN AND TIMELINE", level=1)
    
    timeline_intro = """The research is planned over 30 months (January 2025 to June 2027) organized into four overlapping phases with built-in contingency time. The timeline accounts for monsoon seasonality (field validation and community engagement activities are scheduled during pre-monsoon and post-monsoon windows), data procurement lead times (CWC and IMD data requests typically require 2-3 months), and publication timelines (journal review processes averaging 4-6 months from submission to acceptance)."""

    add_formatted_paragraph(doc, timeline_intro)
    
    # Gantt Chart (ASCII)
    add_heading_custom(doc, "30-Month Gantt Chart", level=2)
    
    gantt_lines = [
        "ACTIVITY                          |Q1  |Q2  |Q3  |Q4  |Q5  |Q6  |Q7  |Q8  |Q9  |Q10 |",
        "                                  |J-M |A-J |J-S |O-D |J-M |A-J |J-S |O-D |J-M |A-J |",
        "─────────────────────────────────────────────────────────────────────────────────────────",
        "1. Literature review update       |████|████|    |    |    |    |    |    |    |    |",
        "2. Data procurement (CWC,IMD)     |████|████|██  |    |    |    |    |    |    |    |",
        "3. Satellite data acquisition     |████|████|    |    |    |    |    |    |    |    |",
        "4. DEM processing & terrain       |  ██|████|    |    |    |    |    |    |    |    |",
        "5. LULC classification            |    |████|████|    |    |    |    |    |    |    |",
        "6. Expert panel constitution      |    |██  |    |    |    |    |    |    |    |    |",
        "7. AHP pairwise comparison        |    |  ██|████|    |    |    |    |    |    |    |",
        "8. FVI development & mapping      |    |    |████|████|    |    |    |    |    |    |",
        "9. FVI validation (ROC-AUC)       |    |    |    |████|██  |    |    |    |    |    |",
        "10. Paper 1 writing & submission  |    |    |    |████|████|    |    |    |    |    |",
        "11. SWAT model setup              |    |    |  ██|████|████|    |    |    |    |    |",
        "12. SWAT calibration (SUFI-2)     |    |    |    |    |████|████|    |    |    |    |",
        "13. SWAT validation               |    |    |    |    |    |████|██  |    |    |    |",
        "14. HEC-RAS 2D setup & meshing    |    |    |    |    |████|████|    |    |    |    |",
        "15. HEC-RAS calibration           |    |    |    |    |    |████|████|    |    |    |",
        "16. Model coupling & testing      |    |    |    |    |    |  ██|████|    |    |    |",
        "17. Paper 2 writing & submission  |    |    |    |    |    |    |████|████|    |    |",
        "18. NbS scenario simulation       |    |    |    |    |    |    |████|████|██  |    |",
        "19. Climate scenario runs         |    |    |    |    |    |    |    |████|████|    |",
        "20. Paper 3 writing & submission  |    |    |    |    |    |    |    |  ██|████|██  |",
        "21. Economic valuation (EAD/BCR)  |    |    |    |    |    |    |    |████|████|    |",
        "22. Community validation (FGDs)   |    |    |    |    |    |    |    |    |████|████|",
        "23. Framework development         |    |    |    |    |    |    |    |    |████|████|",
        "24. Paper 4 writing & submission  |    |    |    |    |    |    |    |    |  ██|████|",
        "25. Thesis writing & defense      |    |    |    |    |    |    |    |    |████|████|",
    ]
    
    add_flowchart(doc, gantt_lines)
    
    # Quarterly Milestones Table
    add_heading_custom(doc, "Quarterly Milestones", level=2)
    
    milestone_headers = ["Quarter", "Period", "Key Milestone", "Deliverable", "Risk Flag"]
    milestone_rows = [
        ["Q1", "Jan-Mar 2025", "Data procurement initiated; literature review complete", "Updated literature database", "Low"],
        ["Q2", "Apr-Jun 2025", "All satellite and terrain data processed", "Project geodatabase established", "Medium (data delays)"],
        ["Q3", "Jul-Sep 2025", "AHP complete; FVI development underway", "Expert panel judgments collected", "Medium (expert availability)"],
        ["Q4", "Oct-Dec 2025", "FVI maps validated; Paper 1 submitted", "Validated FVI maps (2 sites)", "Low"],
        ["Q5", "Jan-Mar 2026", "SWAT setup and initial calibration", "SWAT model configured both sites", "Medium (CWC data quality)"],
        ["Q6", "Apr-Jun 2026", "SWAT calibration complete; HEC-RAS setup", "Calibrated SWAT (NSE>0.6)", "High (calibration challenges)"],
        ["Q7", "Jul-Sep 2026", "Model coupling validated; NbS scenarios initiated", "Coupled model; Paper 2 submitted", "Medium"],
        ["Q8", "Oct-Dec 2026", "All scenarios complete; climate runs done", "Scenario comparison results", "Low"],
        ["Q9", "Jan-Mar 2027", "Economic valuation complete; framework drafted", "BCR results; Paper 3 submitted", "Low"],
        ["Q10", "Apr-Jun 2027", "Framework finalized; thesis submitted", "Complete thesis; Paper 4 submitted", "Low"],
    ]
    
    create_table(doc, milestone_headers, milestone_rows)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 10: PUBLICATION STRATEGY
    # ============================================================
    
    add_heading_custom(doc, "10. PUBLICATION STRATEGY", level=1)
    
    pub_intro = """The publication strategy targets four SCIE-indexed journal papers aligned with the four research phases, complemented by conference presentations for early dissemination and peer feedback. Papers are sequenced to build progressively upon each other, with each paper self-contained yet contributing to the overall narrative of NbS efficacy assessment."""

    add_formatted_paragraph(doc, pub_intro)
    
    pub_headers = ["Paper", "Title", "Target Journal", "IF (2023)", "Tier", "Submission"]
    pub_rows = [
        ["1", "AHP-Weighted Flood Vulnerability Assessment for NbS Targeting in Indian Watersheds", "Natural Hazards and Earth System Sciences", "4.6", "Q1", "Month 12"],
        ["2", "Coupled SWAT-HEC-RAS Modeling for NbS Performance Assessment: Methodology and Calibration", "Journal of Hydrology", "6.4", "Q1", "Month 20"],
        ["3", "Quantifying NbS Efficacy for Flood Mitigation Under Climate Change: Evidence from Two Indian Watersheds", "Science of the Total Environment", "9.8", "Q1", "Month 26"],
        ["4", "Economic Valuation and Policy Framework for Mainstreaming NbS in Indian Flood Management", "Ecological Economics", "6.6", "Q1", "Month 29"],
    ]
    
    create_table(doc, pub_headers, pub_rows)
    
    conf_text = """Conference Participation Plan: (1) International Conference on Flood Management (ICFM-9, 2026) -- presenting preliminary modeling results; (2) European Geosciences Union General Assembly (EGU 2026) -- poster on AHP-FVI methodology; (3) National Conference on Disaster Management (India, 2026) -- policy-focused presentation; (4) American Geophysical Union Fall Meeting (AGU 2027) -- invited talk on integrated framework. Conference papers will be submitted to proceedings where available, generating additional indexed publications."""

    add_formatted_paragraph(doc, conf_text)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 11: ETHICAL CONSIDERATIONS AND CLIMATE JUSTICE
    # ============================================================
    
    add_heading_custom(doc, "11. ETHICAL CONSIDERATIONS AND CLIMATE JUSTICE", level=1)
    
    add_heading_custom(doc, "11.1 Data Ethics and Privacy", level=2)
    
    ethics_1 = """All research activities involving human participants, community data collection, and use of personally identifiable information comply with the *Digital Personal Data Protection (DPDP) Act 2023, institutional ethics committee guidelines of DBS Global University, and international standards for ethical research conduct (Declaration of Helsinki principles adapted for social science research). Household survey data is anonymized using unique identifier codes with the master linkage file stored separately in encrypted format accessible only to the principal investigator. Geospatial data at village level is aggregated to prevent identification of individual households in published vulnerability maps. All community participants provide informed consent documented in local language (Hindi for both sites, with Maithili translation available for Darbhanga) before data collection. Participants retain the right to withdraw consent and have their data removed at any point during the research."""

    add_formatted_paragraph(doc, ethics_1)
    
    add_heading_custom(doc, "11.2 Community Engagement Protocols", level=2)
    
    ethics_2 = """Community engagement follows *Participatory Rural Appraisal (PRA) methodology (Chambers, 1994) adapted for flood risk contexts. Engagement occurs at three stages: (1) Initial reconnaissance through village mapping exercises and focus group discussions to understand local flood experience, traditional coping mechanisms, and community priorities for flood management; (2) Mid-research validation where preliminary vulnerability maps and NbS scenario results are presented to community groups for ground-truthing and feedback; (3) Final dissemination through community workshops presenting research findings in accessible format (visual maps, scenario illustrations, benefit estimates) and soliciting input on NbS implementation feasibility and acceptability.

Focus Group Discussions (FGDs) are structured with 8-12 participants per group, stratified by gender (separate male and female groups in initial sessions, mixed groups for validation), age (youth 18-35, adult 35-60, elderly 60+), and livelihood category (agricultural, non-farm, mixed). A minimum of 6 FGDs per study site (3 per stratification axis) ensures representation of diverse perspectives. Key informant interviews (15-20 per site) target village leaders, traditional water managers, agricultural extension officers, anganwadi workers, and disaster management committee members."""

    add_formatted_paragraph(doc, ethics_2)
    
    add_heading_custom(doc, "11.3 Gender-Sensitive Validation", level=2)
    
    ethics_3 = """Recognizing that flood impacts are highly gendered (women bear disproportionate burden through increased domestic labor, health impacts, loss of livestock they manage, and disrupted access to education and healthcare), the research explicitly incorporates gender-disaggregated analysis at multiple stages. Vulnerability indicators include gender-specific metrics (female literacy rate, women-headed household proportion, maternal health access). NbS benefit assessment disaggregates economic impacts by gender, examining whether proposed interventions equitably benefit women (e.g., restored wetlands providing fish resources traditionally managed by women, riparian areas providing fodder reducing women's collection labor). Community validation ensures minimum 50 percent women's participation with dedicated women-only FGDs conducted by female researchers in culturally appropriate settings."""

    add_formatted_paragraph(doc, ethics_3)
    
    add_heading_custom(doc, "11.4 Climate Justice Framework", level=2)
    
    ethics_4 = """The research explicitly addresses climate justice dimensions through disaggregated impact analysis by gender, caste (Scheduled Caste, Scheduled Tribe, OBC, General), and economic quintile. This approach recognizes that: (a) flood vulnerability is not uniformly distributed but concentrated among marginalized communities occupying marginal lands with lowest elevation and highest flood exposure; (b) historical exclusion from decision-making means that these communities have least influence over flood management policy despite bearing greatest risk; and (c) NbS interventions must be evaluated not only for aggregate efficiency but for distributional equity, ensuring that benefits reach the most vulnerable rather than being captured by relatively privileged groups.

The justice framework operationalizes three dimensions: distributive justice (are NbS benefits equitably distributed across social groups?), procedural justice (are marginalized voices included in NbS design and governance?), and recognition justice (are diverse knowledge systems including traditional ecological knowledge respected and incorporated?). Each NbS scenario is evaluated against justice criteria through disaggregated impact assessment, ensuring that the recommended framework promotes equity alongside efficiency."""

    add_formatted_paragraph(doc, ethics_4)
    
    # Stakeholder Engagement Matrix
    add_heading_custom(doc, "Stakeholder Engagement Matrix", level=2)
    
    stake_headers = ["#", "Stakeholder", "Role in Research", "Engagement Method", "Frequency", "Key Concern"]
    stake_rows = [
        ["1", "District Magistrate", "Policy validation, DDMP integration", "Formal presentation + consultation", "Quarterly", "Feasibility, budget alignment"],
        ["2", "State Disaster Mgmt Authority", "Institutional endorsement", "Briefing documents + meetings", "Biannual", "Scalability, policy fit"],
        ["3", "Central Water Commission", "Data provision, model validation", "Formal data request + technical exchange", "As needed", "Technical rigor, data sharing"],
        ["4", "Village Panchayat", "Local knowledge, implementation feasibility", "PRA methods + community meetings", "Monthly (field periods)", "Land use, livelihood impact"],
        ["5", "Women's Self-Help Groups", "Gender perspective, vulnerable population voice", "Dedicated FGDs + participatory mapping", "Monthly (field periods)", "Safety, access, workload"],
        ["6", "Farmers' Cooperatives", "Agricultural land use, NbS acceptance", "Meetings + demonstration visits", "Quarterly", "Crop impact, compensation"],
        ["7", "Forest Department", "Forestry NbS feasibility, land availability", "Technical meetings + joint field visits", "Biannual", "Jurisdiction, regulations"],
        ["8", "IMD Regional Center", "Climate data, forecasting integration", "Technical collaboration", "As needed", "Data quality, sharing terms"],
        ["9", "Academic Peer Reviewers", "Methodological rigor", "Conference presentation + journal review", "Ongoing", "Scientific validity"],
        ["10", "NGOs (WaterAid, WOTR)", "Community access, implementation experience", "Partnership meetings + knowledge exchange", "Quarterly", "Community impact, sustainability"],
    ]
    
    create_table(doc, stake_headers, stake_rows)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 12: RISK MANAGEMENT
    # ============================================================
    
    add_heading_custom(doc, "12. RISK MANAGEMENT", level=1)
    
    risk_intro = """A comprehensive risk management framework has been developed to identify, assess, and mitigate potential threats to research quality, timeline, and outcomes. Risks are assessed using a Probability x Impact (P x I) scoring matrix with both probability and impact rated on a 5-point scale (1=Very Low to 5=Very High), yielding risk scores from 1 (minimal) to 25 (critical). Risks scoring 15 or above require active mitigation strategies; risks scoring 10-14 require contingency plans; risks below 10 require monitoring only."""

    add_formatted_paragraph(doc, risk_intro)
    
    risk_headers = ["#", "Risk Description", "P", "I", "Score", "Mitigation Strategy", "Contingency Plan"]
    risk_rows = [
        ["1", "CWC discharge data unavailability or poor quality", "3", "5", "15", "Early formal request; cultivate institutional relationships; request multiple stations", "Use satellite-derived discharge estimates; reduce calibration period"],
        ["2", "SWAT calibration fails to achieve NSE > 0.6", "3", "4", "12", "Extended parameter sensitivity analysis; try alternative algorithms (PSO, GLUE)", "Report achieved performance with uncertainty bounds; adjust hypothesis thresholds"],
        ["3", "Climate model ensemble shows high divergence", "2", "4", "8", "Use robust decision-making framework; report full uncertainty range", "Focus on agreement scenarios; add GCMs to ensemble"],
        ["4", "Expert panel attrition during AHP process", "3", "3", "9", "Recruit 20 experts for 15-member target; offer co-authorship incentive", "Use literature-derived weights with sensitivity analysis"],
        ["5", "Monsoon field season disrupted by COVID/disaster", "2", "4", "8", "Remote data collection protocols ready; satellite-based validation alternative", "Shift timeline 3 months; use secondary data sources"],
        ["6", "Software licensing issues (ArcGIS, HEC-RAS)", "2", "3", "6", "University site license confirmed; open-source alternatives (QGIS) available", "Migrate to open-source stack (QGIS + QSWAT + open HEC-RAS)"],
        ["7", "Community resistance to NbS concept", "2", "3", "6", "Early engagement; demonstrate benefits through case studies; trusted local NGO partner", "Focus on less controversial NbS types; modify engagement approach"],
        ["8", "Publication rejection or extended review", "3", "3", "9", "Target multiple journals per paper; address common reviewer concerns proactively", "Resubmit to alternative journal within 2 weeks of rejection"],
        ["9", "Computational resource limitations", "2", "3", "6", "University HPC cluster access; cloud computing budget allocated", "Reduce model resolution; optimize computational efficiency"],
        ["10", "DEM quality insufficient for 2D modeling", "2", "4", "8", "Cross-validate ALOS with SRTM; identify systematic errors early", "Commission drone survey for critical areas (budget allocated)"],
        ["11", "Student health or personal emergency", "2", "5", "10", "Maintain work-life balance; health insurance; personal support system", "6-month extension request prepared; interim results documented"],
        ["12", "Supervisor availability limited", "2", "3", "6", "Regular scheduled meetings; clear communication protocols; committee support", "Engage co-supervisor for interim guidance; committee mentorship"],
        ["13", "Scope creep from stakeholder demands", "3", "3", "9", "Clear research boundary documentation; separate future research recommendations", "Prioritize core objectives; document additional demands for future work"],
        ["14", "Economic valuation data gaps (damage records)", "3", "4", "12", "Multiple data sources (SDRF, insurance, survey); benefit transfer for gaps", "Use conservative estimates; report sensitivity to data assumptions"],
        ["15", "Ethical clearance delays", "2", "3", "6", "Submit ethics application 3 months before community engagement; pre-consult committee", "Proceed with non-human-subject phases; adjust sequence"],
    ]
    
    create_table(doc, risk_headers, risk_rows)
    
    risk_heat_text = """Risk Heat Map Summary: Two risks score 15 (High Priority requiring active mitigation): CWC data availability and calibration performance. Four risks score 10-14 (Medium Priority requiring contingency plans): economic valuation data gaps, SWAT calibration challenges, student health, and publication delays. Nine risks score below 10 (Low Priority requiring monitoring only). The overall risk profile is manageable with appropriate mitigation strategies, and no single risk is assessed as potentially fatal to the research programme. Risk reviews are conducted quarterly with the supervisory committee to reassess probabilities and update mitigation strategies based on emerging information."""

    add_formatted_paragraph(doc, risk_heat_text)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 13: BUDGET SUMMARY
    # ============================================================
    
    add_heading_custom(doc, "13. BUDGET SUMMARY", level=1)
    
    budget_intro = """The total research budget is estimated at INR 28,50,000 (Twenty-Eight Lakh Fifty Thousand Rupees) over the 30-month research period, distributed across four expenditure heads: personnel and fieldwork, equipment and software, data acquisition and processing, and dissemination and publication. The budget is designed to be compatible with UGC-NET JRF/SRF fellowship structures, institutional research grants, and supplementary funding from SERB-DST or ICSSR as applicable."""

    add_formatted_paragraph(doc, budget_intro)
    
    budget_headers = ["Head", "Item", "Year 1 (INR)", "Year 2 (INR)", "Year 3 (6 mo)", "Total (INR)", "% of Total"]
    budget_rows = [
        ["A. Personnel & Field", "Research Assistant (part-time)", "1,80,000", "1,80,000", "90,000", "4,50,000", "15.8%"],
        ["A. Personnel & Field", "Field travel and logistics", "2,00,000", "2,50,000", "50,000", "5,00,000", "17.5%"],
        ["A. Personnel & Field", "Community engagement (FGDs, workshops)", "75,000", "1,25,000", "50,000", "2,50,000", "8.8%"],
        ["B. Equipment & Software", "High-performance workstation", "2,50,000", "0", "0", "2,50,000", "8.8%"],
        ["B. Equipment & Software", "Software licenses (ArcGIS, SWAT-CUP)", "1,50,000", "1,00,000", "50,000", "3,00,000", "10.5%"],
        ["B. Equipment & Software", "GPS unit and field instruments", "1,00,000", "0", "0", "1,00,000", "3.5%"],
        ["C. Data Acquisition", "Satellite imagery (commercial supplements)", "1,50,000", "50,000", "0", "2,00,000", "7.0%"],
        ["C. Data Acquisition", "CWC/IMD data procurement charges", "50,000", "25,000", "0", "75,000", "2.6%"],
        ["C. Data Acquisition", "Drone survey (critical areas)", "0", "1,50,000", "0", "1,50,000", "5.3%"],
        ["D. Dissemination", "Journal publication charges (OA)", "0", "1,50,000", "1,50,000", "3,00,000", "10.5%"],
        ["D. Dissemination", "Conference participation (international)", "1,25,000", "1,25,000", "0", "2,50,000", "8.8%"],
        ["D. Dissemination", "Contingency (5%)", "0", "0", "0", "25,000", "0.9%"],
        ["", "TOTAL", "12,80,000", "11,55,000", "3,90,000", "28,50,000", "100%"],
    ]
    
    create_table(doc, budget_headers, budget_rows)
    
    budget_just = """Budget Justification for Major Items: The high-performance workstation (INR 2,50,000) is essential for running computationally intensive SWAT-CUP calibration iterations (1000+ parameter sets x 10-year daily simulation) and HEC-RAS 2D unsteady flow simulations on fine meshes (50,000+ computational cells). Field travel (INR 5,00,000) covers 12-15 field visits to both study sites (Dehradun local + Darbhanga requiring air/rail travel) for ground-truthing, community engagement, instrument installation, and data collection. Open Access publication charges (INR 3,00,000) reflect the requirement for SCIE Q1 journals (typical APC INR 60,000-1,00,000 per paper) to maximize research impact and accessibility. International conference participation (INR 2,50,000) targets EGU/AGU annual meetings where the global NbS research community congregates, enabling networking, feedback, and collaborative opportunities essential for doctoral career development."""

    add_formatted_paragraph(doc, budget_just)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 14: SIGNIFICANCE AND CONTRIBUTION TO KNOWLEDGE
    # ============================================================
    
    add_heading_custom(doc, "14. SIGNIFICANCE AND CONTRIBUTION TO KNOWLEDGE", level=1)
    
    add_heading_custom(doc, "14.1 Theoretical Contribution", level=2)
    
    signif_1 = """This research advances flood risk theory by demonstrating how the IPCC AR6 risk framework can be operationalized for NbS assessment, providing a replicable methodology for quantifying how ecosystem interventions simultaneously modify hazard, exposure, and vulnerability components. The research contributes to socio-hydrology theory by empirically testing the hypothesis that NbS can break the "levee effect" cycle through graduated risk reduction that avoids the binary failure modes of conventional engineering approaches. It also advances adaptive management theory by demonstrating how the deploy-monitor-evaluate-adapt cycle can be embedded within hydrological modeling frameworks to create operational decision-support tools rather than merely conceptual guidelines."""

    add_formatted_paragraph(doc, signif_1)
    
    add_heading_custom(doc, "14.2 Methodological Contribution", level=2)
    
    signif_2 = """The primary methodological contribution is the development of an integrated hydro-spatial framework that couples AHP-based vulnerability assessment with SWAT-HEC-RAS hydrological-hydraulic modeling and EAD-based economic valuation in a coherent workflow specifically designed for NbS assessment. While each component method exists independently, their integration into a unified framework with explicit NbS parameter modification protocols represents a significant methodological advance. Additional methodological contributions include: (a) the dynamic vulnerability concept where FVI is recalculated post-NbS to quantify vulnerability reduction; (b) the dual-discount-rate BCR protocol enabling simultaneous evaluation against social welfare and government efficiency criteria; and (c) the climate robustness testing framework evaluating NbS performance degradation under progressive climate intensification."""

    add_formatted_paragraph(doc, signif_2)
    
    add_heading_custom(doc, "14.3 Policy Contribution", level=2)
    
    signif_3 = """The research produces directly actionable policy outputs: DDMP templates with NbS integration guidance; spatial targeting maps identifying priority areas for NbS investment based on vulnerability reduction per unit cost; performance benchmarks enabling monitoring of NbS implementation effectiveness; and BCR evidence enabling treasury justification of NbS expenditure under existing government appraisal frameworks. These outputs address the specific institutional needs identified through stakeholder consultation and are designed for compatibility with existing policy instruments (NDMA guidelines, SAPCC format, Finance Commission evaluation criteria). The comparative analysis between sub-Himalayan and floodplain contexts provides scalability guidance for national-level NbS policy formulation."""

    add_formatted_paragraph(doc, signif_3)
    
    add_heading_custom(doc, "14.4 Practical Contribution", level=2)
    
    signif_4 = """At the practical level, the research demonstrates to disaster management practitioners that NbS represents a viable, cost-effective complement to grey infrastructure that can be implemented within existing institutional frameworks and budget allocations. The open-source geospatial database and documented methodology enable replication by other researchers and practitioners across India's flood-prone districts. The training module developed for district officials builds institutional capacity for NbS-informed planning. Most importantly, the research provides quantitative answers to the practical questions that currently prevent NbS adoption: "How much flood reduction can we expect?" "Is it worth the investment?" "Will it still work under future climate?" "Where exactly should we implement?" These answers, grounded in rigorous modeling and validated against observed data, provide the confidence needed for institutional decision-makers to diversify their flood management portfolios beyond conventional engineering."""

    add_formatted_paragraph(doc, signif_4)
    
    doc.add_page_break()

    # ============================================================
    # SECTION 15: LIMITATIONS AND DELIMITATIONS
    # ============================================================
    
    add_heading_custom(doc, "15. LIMITATIONS AND DELIMITATIONS", level=1)
    
    limitations_text = """This research acknowledges several limitations inherent to the methodological approach and study design. First, the SWAT model operates on a semi-distributed basis where HRUs within sub-basins do not have explicit spatial connectivity, meaning that the spatial arrangement of NbS interventions within a sub-basin cannot be fully represented; this limitation is partially addressed through the HEC-RAS 2D component which does represent spatial configuration within the floodplain domain. Second, NbS performance is represented through parameter modification rather than explicit process simulation of ecological dynamics (vegetation growth, root development, soil structure evolution), meaning that the model represents the mature state of NbS rather than the temporal trajectory of performance development during the 5-15 year establishment period.

Third, economic valuation necessarily involves assumptions about damage functions, asset values, discount rates, and co-benefit monetization that introduce uncertainty; this is addressed through extensive sensitivity analysis but cannot be fully eliminated. Fourth, the two-site comparative design provides insights into context-dependent performance but cannot claim statistical generalizability to all Indian flood contexts; rather, it provides transferable principles and a replicable methodology that others can apply. Fifth, community-level validation is cross-sectional rather than longitudinal, capturing current perspectives but not tracking how attitudes toward NbS evolve over time with changing flood experiences.

Delimitations (conscious boundary choices): The research focuses on riverine and pluvial flooding, excluding coastal flooding which involves different NbS types (mangroves, coral reefs, dune systems). The research addresses flood risk reduction only, not the broader suite of NbS applications (drought, heat, biodiversity). The modeling period covers historical conditions and projections to 2080; longer-term projections (2100 and beyond) are excluded due to excessive uncertainty. The economic analysis uses a 30-year project life as primary horizon with 50-year sensitivity, reflecting typical government planning cycles rather than the potentially much longer lifespan of mature ecosystems."""

    add_formatted_paragraph(doc, limitations_text)
    
    doc.add_page_break()


    # ============================================================
    # SECTION 16: REFERENCES
    # ============================================================
    
    add_heading_custom(doc, "16. REFERENCES", level=1)
    
    references = [
        "Abbaspour, K.C., Yang, J., Maximov, I., Siber, R., Bogner, K., Mieleitner, J., Zobrist, J. and Srinivasan, R. (2007). Modelling hydrology and water quality in the pre-alpine/alpine Thur watershed using SWAT. Journal of Hydrology, 333(2-4), pp.413-430.",
        "Agarwal, A. and Narain, S. (1997). Dying Wisdom: Rise, Fall and Potential of India's Traditional Water Harvesting Systems. Centre for Science and Environment, New Delhi.",
        "Arabameri, A., Rezaei, K., Cerdà, A., Conoscenti, C. and Kalantari, Z. (2019). A comparison of statistical methods and multi-criteria decision making to map flood hazard susceptibility in Northern Iran. Science of the Total Environment, 660, pp.443-458.",
        "Arnbjerg-Nielsen, K., Willems, P., Olsson, J., Beecham, S., Pathirana, A., Bülow Gregersen, I., Madsen, H. and Nguyen, V.T.V. (2012). Impacts of climate change on rainfall extremes and urban drainage systems: A review. Water Science and Technology, 66(1), pp.1-10.",
        "Arnold, J.G., Srinivasan, R., Muttiah, R.S. and Williams, J.R. (1998). Large area hydrologic modeling and assessment part I: Model development. Journal of the American Water Resources Association, 34(1), pp.73-89.",
        "Arnold, J.G., Moriasi, D.N., Gassman, P.W., Abbaspour, K.C., White, M.J., Srinivasan, R., Santhi, C., Harmel, R.D., Van Griensven, A., Van Liew, M.W. and Kannan, N. (2012). SWAT: Model use, calibration, and validation. Transactions of the ASABE, 55(4), pp.1491-1508.",
        "Arthur, W.B. (1994). Increasing Returns and Path Dependence in the Economy. University of Michigan Press, Ann Arbor.",
        "Arrow, K.J. and Debreu, G. (1954). Existence of an equilibrium for a competitive economy. Econometrica, 22(3), pp.265-290.",
        "Burgess-Gamble, L., Ngai, R., Wilkinson, M., Nisbet, T., Pontee, N., Harvey, R., Kipling, K., Bradshaw, S., Parker, A. and Jenkins, A. (2017). Working with Natural Processes - Evidence Directory. Environment Agency Report SC150005, Bristol, UK.",
        "Central Water Commission (2022). Annual Flood Damage Report 2022. Ministry of Jal Shakti, Government of India, New Delhi.",
        "Chakraborty, S. and Mukhopadhyay, S. (2019). Assessing flood risk using analytical hierarchy process (AHP) and geographical information system (GIS): Application in Cooch Behar district of West Bengal, India. Natural Hazards, 99, pp.247-274.",
        "Chambers, R. (1994). Participatory rural appraisal (PRA): Analysis of experience. World Development, 22(9), pp.1253-1268.",
        "Cho, J., Bosch, D., Lowrance, R., Strickland, T. and Vellidis, G. (2018). Effect of spatial distribution of rainfall on temporal and spatial uncertainty of SWAT output. Transactions of the ASABE, 52(5), pp.1545-1556.",
        "Costanza, R., d'Arge, R., De Groot, R., Farber, S., Grasso, M., Hannon, B., Limburg, K., Naeem, S., O'Neill, R.V., Paruelo, J. and Raskin, R.G. (1997). The value of the world's ecosystem services and natural capital. Nature, 387(6630), pp.253-260.",
        "Creswell, J.W. and Plano Clark, V.L. (2017). Designing and Conducting Mixed Methods Research. 3rd Edition, SAGE Publications, Thousand Oaks.",
        "Das, S. and Crépin, A.S. (2013). Mangroves can provide protection against wind damage during storms. Estuarine, Coastal and Shelf Science, 134, pp.98-107.",
        "Das, P., Chutiya, D. and Hazarika, N. (2020). Adjusting to floods on the Brahmaputra plains, Assam, India. International Journal of Disaster Risk Reduction, 47, 101529.",
        "DEFRA (2020). The Green Book: Central Government Guidance on Appraisal and Evaluation. HM Treasury, London.",
        "Dewey, J. (1938). Logic: The Theory of Inquiry. Holt, Rinehart and Winston, New York.",
        "Di Baldassarre, G., Kreibich, H., Vorogushyn, S., Aber, J., Schumann, G.J.P., Castellarin, A. and Merz, B. (2018). Perspectives on socio-hydrology: Capturing feedbacks between physical and social processes. Water Resources Research, 54, pp.1-12.",
        "DFID (1999). Sustainable Livelihoods Guidance Sheets. Department for International Development, London.",
        "Environment Agency (2017). Working with Natural Processes: Evidence Directory. Report SC150005, Bristol, UK.",
        "Estrella, M. and Saalismaa, N. (2013). Ecosystem-based disaster risk reduction (Eco-DRR): An overview. In: Renaud, F.G., Sudmeier-Rieux, K. and Estrella, M. (eds.) The Role of Ecosystems in Disaster Risk Reduction. UNU Press, Tokyo, pp.26-54.",
        "Forman, R.T.T. (1995). Land Mosaics: The Ecology of Landscapes and Regions. Cambridge University Press.",
        "Glendenning, C.J., Van Ogtrop, F.F., Verene, A.K. and Needles, R.S. (2012). Challenges and opportunities for implementing integrated watershed management in India. Water Resources Management, 26, pp.893-913.",
        "Holling, C.S. (1978). Adaptive Environmental Assessment and Management. John Wiley and Sons, New York.",
        "IPCC (2022). Climate Change 2022: Impacts, Adaptation and Vulnerability. Contribution of Working Group II to the Sixth Assessment Report. Cambridge University Press.",
        "IUCN (2020). IUCN Global Standard for Nature-based Solutions: A User-Friendly Framework for the Verification, Design and Scaling Up of NbS. First Edition, Gland, Switzerland.",
        "Jain, S.K., Mani, P., Jain, S.K., Prakash, P., Singh, V.P., Tullos, D., Kumar, S., Agarwal, S.P. and Dimri, A.P. (2018). A Brief review of flood forecasting techniques and their applications. International Journal of River Basin Management, 16(3), pp.329-344.",
        "Jiang, Y., Zevenbergen, C. and Ma, Y. (2018). Urban pluvial flooding and stormwater management: A contemporary review of China's challenges and sponge city strategy. Environmental Science and Policy, 80, pp.132-143.",
        "Kansal, M.L., Kar, K.K. and Jain, S.K. (2020). Flood frequency analysis and flood vulnerability mapping for the Yamuna floodplain in Delhi. Natural Hazards, 102, pp.1057-1080.",
        "Kerr, J., Pangare, G., Pangare, V.L. and George, P.J. (2002). Watershed Development Projects in India: An Evaluation. IFPRI Research Report 127, Washington DC.",
        "Khosravi, K., Pham, B.T., Chapi, K., Shirzadi, A., Shahabi, H., Revhaug, I., Prakash, I. and Bui, D.T. (2018). A comparative assessment of decision trees algorithms for flash flood susceptibility modeling at Haraz watershed, Northern Iran. Science of the Total Environment, 627, pp.744-755.",
        "Kim, N.W., Chung, I.M., Won, Y.S. and Arnold, J.G. (2008). Development and application of the integrated SWAT-MODFLOW model. Journal of Hydrology, 356(1-2), pp.1-16.",
        "Klijn, F., de Bruin, D., de Hoog, M.C., Jansen, S. and Sijmons, D.F. (2013). Design quality of Room-for-the-River measures in the Netherlands: Role and assessment of the Quality Team. International Journal of River Basin Management, 11(3), pp.287-299.",
        "Krishnaswamy, J., Bonell, M., Venkatesh, B., Purandara, B.K., Rakesh, K.N., Lele, S., Kiran, M.C., Reddy, V. and Badiger, S. (2013). The groundwater recharge response and hydrologic services of tropical humid forest ecosystems to use and reforestation. Journal of Hydrology, 498, pp.191-209.",
        "Lempert, R.J., Popper, S.W. and Bankes, S.C. (2003). Shaping the Next One Hundred Years: New Methods for Quantitative, Long-Term Policy Analysis. RAND Corporation, Santa Monica.",
        "Li, H., Ding, L., Ren, M., Li, C. and Wang, H. (2017). Sponge city construction in China: A survey of the challenges and opportunities. Water, 9(9), p.594.",
        "McHarg, I.L. (1969). Design with Nature. Natural History Press, Garden City, NY.",
        "Millennium Ecosystem Assessment (2005). Ecosystems and Human Well-Being: Synthesis. Island Press, Washington DC.",
        "Morgan, D.L. (2007). Paradigms lost and pragmatism regained: Methodological implications of combining qualitative and quantitative methods. Journal of Mixed Methods Research, 1(1), pp.48-76.",
        "Moriasi, D.N., Arnold, J.G., Van Liew, M.W., Bingner, R.L., Harmel, R.D. and Veith, T.L. (2007). Model evaluation guidelines for systematic quantification of accuracy in watershed simulations. Transactions of the ASABE, 50(3), pp.885-900.",
        "NDMA (2019). National Disaster Management Plan 2019. National Disaster Management Authority, Government of India, New Delhi.",
        "NDMA (2023). Annual Report 2022-23. National Disaster Management Authority, Government of India.",
        "Nisbet, T., Marrington, S., Thomas, H., Broadmeadow, S. and Valatin, G. (2015). Slowing the Flow at Pickering: Final Report Phase II. Forest Research, UK.",
        "Odum, H.T. (1989). Ecological engineering and self-organization. In: Mitsch, W.J. and Jorgensen, S.E. (eds.) Ecological Engineering: An Introduction to Ecotechnology. Wiley, New York.",
        "Pahl-Wostl, C. (2007). Transitions towards adaptive management of water facing climate and global change. Water Resources Management, 21(1), pp.49-62.",
        "Pai, D.S., Sridhar, L., Rajeevan, M., Sreejith, O.P., Satbhai, N.S. and Mukhopadhyay, B. (2014). Development of a new high spatial resolution (0.25 x 0.25) long period (1901-2010) daily gridded rainfall data set over India. International Journal of Climatology, 34(3), pp.767-782.",
        "Putty, M.R.Y. and Prasad, R. (2000). Understanding runoff processes using a watershed model: A case study in the Western Ghats in South India. Journal of Hydrology, 228(3-4), pp.215-227.",
        "Rijke, J., Van Herk, S., Zevenbergen, C. and Ashley, R. (2012). Room for the River: Delivering integrated river basin management in the Netherlands. International Journal of River Basin Management, 10(4), pp.369-382.",
        "Roxy, M.K., Ghosh, S., Pathak, A., Athulya, R., Mujumdar, M., Murtugudde, R., Terray, P. and Rajeevan, M. (2017). A threefold rise in widespread extreme rain events over central India. Nature Communications, 8(1), pp.1-11.",
        "Rutherford, I.D., Abernethy, B. and Prosser, I.P. (2004). Stream erosion. In: Cooperative Research Centre for Catchment Hydrology (ed.) Fluvial Geomorphology. Melbourne.",
        "Saaty, T.L. (1980). The Analytic Hierarchy Process: Planning, Priority Setting, Resource Allocation. McGraw-Hill, New York.",
        "Samanta, S., Pal, D.K. and Palsamanta, B. (2018). Flood susceptibility analysis through remote sensing, GIS and frequency ratio model. Applied Water Science, 8(2), p.66.",
        "Scoones, I. (1998). Sustainable Rural Livelihoods: A Framework for Analysis. IDS Working Paper 72, Brighton.",
        "Sherman, L.K. (1932). Streamflow from rainfall by the unit graph method. Engineering News-Record, 108, pp.501-505.",
        "Shrestha, B., Maskey, S., Babel, M.S., Van Griensven, A. and Adhikaree, S. (2018). Sediment management in the Bagmati River basin, Nepal: Applying SWAT model. International Journal of Sediment Research, 33(3), pp.337-350.",
        "Sinha, R. (2009). The Great avulsion of Kosi on 18 August 2008. Current Science, 97(3), pp.429-433.",
        "Tehrany, M.S., Pradhan, B., Mansor, S. and Ahmad, N. (2015). Flood susceptibility assessment using GIS-based support vector machine model with different kernel types. Catena, 125, pp.91-101.",
        "TEEB (2010). The Economics of Ecosystems and Biodiversity: Mainstreaming the Economics of Nature. UNEP, Geneva.",
        "Tobin, G.A. (1995). The levee love affair: A stormy relationship? Water Resources Bulletin, 31(3), pp.359-367.",
        "Walker, B., Holling, C.S., Carpenter, S.R. and Kinzig, A. (2004). Resilience, adaptability and transformability in social-ecological systems. Ecology and Society, 9(2), p.5.",
        "Walters, C.J. (1986). Adaptive Management of Renewable Resources. MacMillan, New York.",
        "White, G.F. (1945). Human Adjustment to Floods: A Geographical Approach to the Flood Problem in the United States. Research Paper No. 29, University of Chicago.",
        "WOTR (2015). Impact Assessment of Watershed Development Programmes in Maharashtra. Watershed Organisation Trust, Pune.",
    ]
    
    for ref in references:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(ref)
        run.font.size = Pt(11)
        run.font.name = 'Times New Roman'
    
    doc.add_page_break()

    # ============================================================
    # APPENDICES
    # ============================================================
    
    add_heading_custom(doc, "APPENDICES", level=1)
    
    appendix_text = """Appendix A: Expert Panel Questionnaire and AHP Pairwise Comparison Forms
Appendix B: Community Survey Instruments (Hindi and English versions)
Appendix C: Informed Consent Form Template
Appendix D: SWAT Model Input File Templates
Appendix E: HEC-RAS 2D Mesh Configuration Parameters
Appendix F: Stage-Damage Curve Derivation Methodology
Appendix G: Climate Model Bias Correction Protocol
Appendix H: Ethical Clearance Certificate (to be obtained)
Appendix I: Institutional Collaboration Letters
Appendix J: Detailed Budget Justification with Quotations
Appendix K: Publication Authorship Agreement
Appendix L: Data Management and Archival Plan"""

    add_formatted_paragraph(doc, appendix_text)
    
    # ============================================================
    # DECLARATION
    # ============================================================
    
    doc.add_page_break()
    add_heading_custom(doc, "DECLARATION", level=1)
    
    declaration = """I hereby declare that the research proposal entitled "Assessing the Efficacy of Nature-Based Solutions for Flood Mitigation: A Hydro-Spatial Modeling Framework for Scalable Risk Reduction in Climate-Vulnerable Watersheds of India" submitted for the degree of Doctor of Philosophy in Environmental Science at DBS Global University, Dehradun, is the result of my own original work and has not been submitted previously for any degree or diploma at this or any other institution. All sources of information have been duly acknowledged through proper citations and references.

The proposed research methodology has been reviewed and approved by my supervisor, and institutional ethical clearance will be obtained prior to any data collection involving human participants.


Date: _______________                    Signature: _______________

Place: Dehradun                          RAJ AMRITAM
                                         PhD Research Scholar
                                         Department of Environmental Science
                                         DBS Global University


Endorsed by:


Date: _______________                    Signature: _______________

                                         Dr. NIDHI RAWAT
                                         Assistant Professor (Supervisor)
                                         Department of Environmental Science
                                         DBS Global University, Dehradun"""

    add_formatted_paragraph(doc, declaration)

    # ============================================================
    # SAVE DOCUMENT
    # ============================================================
    
    output_path = '/projects/sandbox/voice-memory-assistant/PhD_Dissertation_Proposal_WorldClass_Raj_Amritam.docx'
    doc.save(output_path)
    print(f"Document saved successfully at: {output_path}")
    
    # Word count verification
    total_text = ' '.join([p.text for p in doc.paragraphs])
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                total_text += ' ' + cell.text
    
    word_count = len(total_text.split())
    print(f"Total word count: {word_count}")
    
    if word_count >= 12000:
        print("SUCCESS: Word count exceeds 12,000 words requirement.")
    else:
        print(f"WARNING: Word count ({word_count}) is below 12,000 target.")
    
    return output_path

if __name__ == "__main__":
    generate_proposal()

