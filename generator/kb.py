"""Knowledge base for the on-site chat assistant.

build_kb() turns everything already on the site (data.py, posts, news) into a list of
entries that the browser searches. FAQS below are the hand-written answers: EDIT THEM
to say exactly what you want visitors to hear (they are drafts built from site facts).
"""
import html
import re

import data
import metrics

# Keep in sync with the Work paragraph on the home page (build.py: home_page).
ABOUT = (
    "Yawar Hussain is a geophysicist specialising in near-surface geophysics and infrastructure "
    "hazard monitoring, with particular expertise in Distributed Fibre-Optic Sensing and passive "
    "seismic methods. With over 15 years of experience, he has held research and postdoctoral "
    "positions in Brazil, Belgium, Italy, and the United States. He is currently a Specialist in "
    "Infrastructure Hazard Monitoring at HydroResearch, Sweden. His work focuses on investigating "
    "geological instability and assessing the safety of natural and engineered environments, "
    "including rock slopes, subsurface cavities, volcanic flanks, soil collapse, archaeological "
    "structures, and groundwater dynamics."
)

# (question shown as title, answer, link, extra trigger words)
FAQS = [
    ("What is your current job?",
     "Yawar is a Specialist in Infrastructure Hazard Monitoring at HydroResearch in Stockholm, Sweden (since January 2026). He supports the expansion of fibre-optic monitoring technologies (DTS, DSS, DAS) through integrated field measurements, system operation and data evaluation.",
     "works/", "current job position role employer company work now hydroresearch specialist"),
    ("What are your skills?",
     "Core skills: distributed fibre-optic sensing (DAS, DTS, DSS), passive seismic and ambient-noise interferometry, MASW, GPR, ERT, seismic node deployments, and geohazard and dam-safety monitoring, processed with a mix of open-source and commercial software.",
     "works/", "skills skill expertise expert competence capabilities can do strengths specialities specialisation"),
    ("Are you available for work or collaboration?",
     "Yawar works about 60% of his time on field research and has about 40% availability for other tasks or consultancy work. To discuss a task, email him with a short description, timeline and location.",
     "mailto:yawar.pgn@gmail.com", "available availability free capacity time hire hiring consulting consultant collaborate collaboration freelance work together task job part-time"),
    ("What consultancy tasks can you take on?",
     "Relevant experience includes planning and running fibre-optic monitoring (DAS, DTS, DSS) of dams and embankments, MASW and ambient-noise surveys, GPR and ERT investigations, slope and landslide monitoring, and geohazard assessment. For a specific task, email Yawar with the details.",
     "mailto:yawar.pgn@gmail.com", "consultancy consulting services offer tasks projects clients industry commercial advice assessment survey design"),
    ("What are your rates?",
     "Rates depend on the task, scope and location, so please email Yawar with the details for a quote.",
     "mailto:yawar.pgn@gmail.com", "rate rates price pricing cost fee fees charge quote budget salary"),
    ("Can you help with scientific writing?",
     "Yawar has authored 35+ peer-reviewed papers (H-index {H_INDEX} on OpenAlex) and acts as editor or reviewer for journals including Seismica, IJEEG, Discover Geosciences and Frontiers in Earth Science. Enquiries about scientific writing or manuscript feedback are welcome by email.",
     "publications/", "writing write manuscript review my paper reviewer editing editor proofreading feedback thesis grant proposal"),
    ("Can you run courses, workshops or teaching?",
     "Teaching experience includes a seismology seminar at the University of Texas at Dallas, a graduate course on structural health monitoring, and a Postdoctoral Teaching Certificate. Enquiries about courses and workshops are welcome by email.",
     "works/", "teach teaching course workshop training lecture seminar class instructor"),
    ("Do you work with students?",
     "Mentoring early-career researchers is one of Yawar's interests, and he has taught university students in Brazil, Belgium, Italy and the United States. For supervision or student projects, please email him.",
     "mailto:yawar.pgn@gmail.com", "student students supervise supervision supervising mentor mentoring thesis master phd intern internship"),
    ("Can you give a talk or speak at an event?",
     "Yawar has presented at conferences including EGU, SAGEEP, Eurock, the European Seismological Commission (ESC) and AIGAA. Invitations to talk are welcome by email.",
     "works/", "talk speaker speak keynote invited event conference webinar present presentation"),
    ("What are your degrees?",
     "Ph.D. in Geotechnical Engineering (University of Brasilia, Brazil); M.Phil in HydroGeophysics and M.Sc. in Geophysics (both Quaid-i-Azam University, Islamabad, Pakistan).",
     "works/", "degrees degree education studied university phd msc mphil master doctorate qualification qualifications"),
    ("How much experience do you have?",
     "More than 15 years of experience in applied and research geophysics, including postdoctoral and research positions in Brazil, Belgium, Italy and the United States, and industry work in Sweden.",
     "works/", "experience years long career background"),
    ("Which countries have you worked in?",
     "Employment and research in Sweden, Brazil, Belgium, Italy and the United States, with fieldwork also in Spain (El Hierro) and projects in Greece.",
     "works/", "countries country abroad international worked europe america brazil belgium italy sweden spain usa greece"),
    ("Where have you worked before?",
     "University of Texas at Dallas (USA), Sapienza University of Rome (Italy), University of Brasilia (Brazil), University of Liege (Belgium), Clemson University (USA) and CECAV-ICMBio (Brazil).",
     "works/", "previous employers universities institutions postdoc postdoctoral worked history employment"),
    ("How many publications do you have?",
     "Over 35 peer-reviewed publications, an H-index of {H_INDEX} and {CITATIONS} citations (OpenAlex), in climate and water resources, geophysics for geohazards, hydrogeophysics and karst studies.",
     "publications/", "publications papers articles h-index hindex citations scopus scholar how many number metrics"),
    ("What do you research?",
     "Near-surface geophysics and infrastructure hazard monitoring: fibre-optic sensing, passive seismic methods, landslides and slope instability, karst and caves, volcanic flank instability, groundwater, and archaeological and monumental structure stability.",
     "publications/", "research topics interests areas focus themes study publications publication papers about"),
    ("Do you have experience with DAS (distributed acoustic sensing)?",
     "Yes. Yawar has installed and operated DAS in the field (for example at the Y1 mine in Sweden), and recorded ambient noise on an embankment dam with Silixa multi-gauge-length interrogators, processed with open-source and commercial software.",
     "fieldwork/", "das distributed papers publications articles acoustic sensing fibre fiber optic interrogator silixa idas"),
    ("Do you have experience with DTS and DSS (fibre-optic temperature and strain sensing)?",
     "Yes. Yawar supports DTS, DSS and DAS monitoring from field deployment through to interpretation, including DTS installations at Boliden mining sites in Sweden.",
     "fieldwork/", "dts dss temperature strain fibre fiber optic dfos distributed sensing boliden"),
    ("Do you do passive seismic and ambient-noise work?",
     "Yes. Ambient-noise interferometry (for example dv/v and resonance-frequency tracking), passive seismic monitoring, nanoseismic and slidequake analysis, and seismic node deployments.",
     "works/", "passive seismic ambient papers publications articles noise interferometry dv/v nodes seismometer microseismic monitoring"),
    ("Do you do MASW surveys?",
     "Yes. Yawar uses active-source MASW for shear-wave velocity characterisation, including dam and landslide work, and recently completed MASW training with the Kansas Geological Survey.",
     "news/", "masw multichannel surface waves shear wave velocity vs30 dispersion"),
    ("Do you use GPR and ERT?",
     "Yes. Experience with GPR (PulseEKKO series from Sensor & Software and GSSI) and electrical resistivity tomography (ERT) for caves, landslides, karst, aquifers and archaeology.",
     "fieldwork/", "gpr ground papers publications articles penetrating radar georadar ert electrical resistivity tomography resistivity"),
    ("Do you work on landslides and slope stability?",
     "Yes. Landslide and slope work includes the Sobradinho landslide (Brazil), the San Andres mega-landslide on El Hierro (Spain), slopes in San Vito Romano and Pays de Herve, and multiparametric slope monitoring with Sapienza University of Rome.",
     "publications/", "landslide landslides papers publications articles slope slopes stability instability rockfall rock cliff mass movement geohazard"),
    ("Do you work on dams and embankments?",
     "Yes. Yawar monitors dams and embankments with fibre-optic sensing (DAS, DTS, DSS), passive ambient seismic noise, interferometry and MASW, from field deployment through to interpretation.",
     "works/", "dam dams papers publications articles embankment embankments tailings levee seepage dam safety stability"),
    ("Do you have experience in mining?",
     "Yes. Field DAS installation at the Y1 mine, DTS installations at Boliden mining sites, and hanging-wall stability monitoring by DAS combining ambient-noise interferometry and MASW.",
     "fieldwork/", "mining mine papers publications articles mines hanging wall boliden underground open pit"),
    ("Do you work on karst and caves?",
     "Yes. GPR, ERT and geotechnical characterisation of subsurface caves, sinkholes and dolines in Brazilian karst (CECAV-ICMBio), with several publications in Karst Studies.",
     "publications/", "karst cave caves papers publications articles cavity cavities sinkhole doline cavern"),
    ("Do you work on groundwater and hydrogeophysics?",
     "Yes. M.Phil in HydroGeophysics, aquifer work in Pakistan, Brazil's Federal District and the Pecos Valley Aquifer in Texas, plus 11 hydrogeophysics publications.",
     "publications/", "groundwater water papers publications articles aquifer hydrogeophysics hydrogeology resources well"),
    ("Do you work on volcanoes?",
     "Yes. Geophysical investigation of the San Andres landslide, an incipient volcanic flank collapse on El Hierro (Canary Islands), including internal structure and geotechnical rock properties.",
     "publications/", "volcano volcanic papers publications articles volcanoes el hierro flank collapse canary"),
    ("Do you work on archaeological sites and cultural heritage?",
     "Yes. Engineering-geological and geophysical surveys for archaeological risk assessment at Aegina Kolonna (Greece), seismic response at Epidaurus, Kalapodi and Nafplio, and slope instabilities affecting cultural heritage in Italy.",
     "publications/", "archaeology archaeological papers publications articles heritage monument monuments cultural greece historic"),
    ("How do you assess the stability of a structure or slope?",
     "Typical approaches in Yawar's work combine fibre-optic monitoring (DAS, DTS, DSS), passive seismic and ambient-noise interferometry, MASW and other seismic surveys, GPR and ERT imaging, and multiparametric monitoring data. See the related publications and projects.",
     "works/", "assess assessment method methods approach stability condition conditions monitoring how evaluate risk hazard"),
    ("What instruments and equipment have you used?",
     "Silixa DAS interrogators, SmartSolo seismic nodes, Kinemetrics Q330 digitisers, PulseEKKO GPR (Sensor & Software, GSSI), ERT systems, strainmeters, and DTS/DSS fibre-optic units.",
     "fieldwork/", "instruments equipment hardware tools devices sensors nodes interrogator smartsolo kinemetrics q330 pulseekko"),
    ("What software do you use?",
     "A mix of open-source codes and commercial software, for example Silixa's SeiBer for DAS processing. Yawar has about ten years of experience with open-source code.",
     "blog/", "software code programs tools processing seiber python matlab open source commercial"),
    ("What editorial and reviewing roles do you hold?",
     "Handling Editor at Seismica; Associate Editor at IJEEG; Topic Editor at Discover Geosciences (Springer) and Frontiers in Earth Science; Review Editor for Geohazards and Georisk; Young Editorial Board Member for Natural Hazards Research and Discover Hazards; reviewer for Geoscience Communication.",
     "works/", "editor editorial journal reviewer reviewing peer review board seismica ijeeg springer frontiers"),
    ("What grants and awards have you received?",
     "CAPESPrint international mobility grant, Wallonia-Brussels International (WBI) Excellence Grant, a CAPES postdoctoral grant, and an ICMBio and Vale S.A. postdoctoral grant.",
     "works/", "grants grant awards award funding scholarship fellowship prize honours"),
    ("What projects are you working on?",
     "Recent projects include embankment dam monitoring with ambient seismic noise, interferometry and MASW; hanging-wall monitoring by DAS; and a submitted CNPq proposal on coastal cliffs and urban slopes in north-eastern Brazil.",
     "works/", "projects project current ongoing recent working on research"),
    ("What conferences have you presented at?",
     "Recent ones include the 2025 NSF GAGE/SAGE Community Science Workshop, ESC 2024 (Corfu), AIGAA Napoli 2024, Eurock 2025, GNGTS 2025, EGU 2022 and SAGEEP 2019.",
     "works/", "conferences conference presented talks posters egu sagepp eurock meetings"),
    ("What training or certificates do you have?",
     "A Postdoctoral Teaching Certificate (advanced level, University of Texas at Dallas) and recent MASW training with the Kansas Geological Survey.",
     "news/", "training certificate certificates certification courses completed qualification"),
    ("Who have you collaborated with?",
     "Collaborations include the University of Texas at Dallas, Sapienza University of Rome, University of Liege, University of Brasilia, Clemson University, CECAV-ICMBio, Silixa (DAS software), and the Kansas Geological Survey (training).",
     "works/", "collaborations collaborators partners cooperation networks colleagues supervisors"),
    ("Do you work remotely or on site?",
     "Field research is a large part of Yawar's work. For a specific task, please email him with the location and timeline.",
     "mailto:yawar.pgn@gmail.com", "remote onsite site travel relocate abroad location work from"),
    ("How can I contact you?",
     "Email is best: yawar.pgn@gmail.com.",
     "mailto:yawar.pgn@gmail.com", "contact email reach mail phone talk message linkedin"),
    ("Where are you based?",
     "Stockholm, Sweden. Fieldwork has taken place in Sweden, Italy, Belgium, Spain, Brazil and the United States.",
     "fieldwork/", "where based location live stockholm sweden country city"),
    ("Do you have a CV?",
     "Yes, it opens as a PDF.",
     "files/cv.pdf", "cv resume curriculum vitae download"),
]


def _text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def build_kb(posts, news):
    kb = []

    def add(title, text, url, tags="", faq=False):
        kb.append({"t": title, "x": text, "u": url, "k": tags, "f": 1 if faq else 0})

    add("About Yawar Hussain", ABOUT, "", "about who biography background introduction profile summary")
    m = metrics.load()
    for q, a, u, tags in FAQS:
        add(q, a.replace("{H_INDEX}", str(m["h_index"])).replace("{CITATIONS}", str(m["citations"])), u, tags, faq=True)
    for bold, desc in data.EMPLOYMENT:
        add(bold.rstrip(":, ").strip(), desc.strip(), "works/", "employment job position role career work experience")
    for _icon, title, desc in data.PROJECTS:
        add(title, desc, "works/", "project projects grant funding")
    for role, org, url in data.EDITORIAL:
        add(f"{role} - {org}", f"{role}, {org}.", url or "works/", "editor editorial reviewer journal board")
    for deg, place in data.EDUCATION:
        add(deg, f"{deg}, {place}.", "works/", "education degree study university phd msc mphil studied")
    for role, desc, url in data.TEACHING:
        add(role, desc, url or "works/", "teaching teach course seminar")
    for c in data.CONFERENCES:
        add(c.split(",")[0][:90], c, "works/", "conference talk poster presentation")
    for item in data.FIELDWORK:
        add(item.rstrip("."), item, "fieldwork/", "fieldwork field survey installation acquisition")
    for cat, items in data.PUBLICATIONS.items():
        for text, url in items:
            add(re.sub(r"^.*?\)\.\s*", "", text, count=1) or text, text, url or "publications/", f"publication paper article journal {cat}")
    for p in posts:
        add(p["title"], p["summary"] + " " + _text(p["body_html"]), f"blog/{p['slug']}/", "blog post article")
    for n in news:
        add(n["title"], n["summary"] + " " + _text(n["body_html"]), f"news/{n['slug']}/", "news announcement")
    return kb
