# ---------------------------------------------------------------------------
# COURSE SETTINGS: edit this file, then run  python3 build.py
# Everything on the course page comes from here. Text is plain; use **bold** for emphasis.
# Keep the page about organisation and readings: do not give away lecture content or quiz answers.
# ---------------------------------------------------------------------------

# Short name used in the web address: https://mhm-lab.github.io/<SLUG>/
# Must match the GitHub repository name and the `id` of the course on the lab Teaching page.
SLUG = 'parsing-individual-differences'

TITLE = 'Parsing Individual Differences in Brain Disorders'
SUBTITLE = 'Fourteen sessions, four speakers, one question: how different is each patient?'
LEAD = ('Two people can share a diagnosis and have very different brains. This course follows that idea '
        'from the clinic to the scanner, building up to normative modeling: reading each person against the '
        'healthy range instead of a group average.')
META = 'Winter term · weekly through the semester · Friedrich Schiller University Jena · taught by the MHM Lab'
TEACHING_ID = 'parsing-individual-differences'   # the course's id on the lab Teaching page
SESSION_WORD = 'Session'                         # 'Session' or 'Lecture'; reading IDs become S1·C1 or L1·C1

# Key facts shown as four boxes under the title: (label, value)
FACTS = [
    ('Sessions', '14, weekly, one topic each'),
    ('Format', 'Lectures, discussions and Python workshops'),
    ('Preparation', 'Read the core readings'),
    ('Grade', 'Participation, a presentation and a written reflection'),
]

# Optional: the small growth-chart picture beside the title (True / False).
HERO_FIGURE = True

# About the course: a short paragraph and what students can do by the end.
ABOUT = ('Psychiatry still diagnoses by symptoms, and most brain research compares **groups**: patients versus '
         'controls. But people with the same diagnosis can differ more from one another than from healthy people. '
         'The course moves from the clinical picture of **bipolar disorder and schizophrenia**, through what '
         'structural and functional **brain biomarkers** can measure, to **normative modeling**, which charts the '
         'healthy brain across the lifespan and asks where each individual sits on that chart. '
         'Sessions and readings are updated regularly.')
OUTCOMES = [
    'explain why group averages can hide the variation that matters clinically',
    'describe what structural and functional MRI measure, and what makes a good biomarker',
    'explain centiles, z-scores and how a normative model is built and checked',
    'read an individual deviation map and judge what it can and cannot tell you',
]

# Session format. FORMAT_TEXT is shown above the time bar; each block is (minutes, label).
# Leave BLOCKS empty ([]) if the course has no fixed session rhythm (for example weekend blocks).
FORMAT_TITLE = 'How the sessions work'
FORMAT_TEXT = ('The course runs **weekly through the semester**: fourteen sessions, one topic each. '
               'Across the semester you meet three kinds of session:')
BLOCKS = []
FORMAT_STEPS = [  # (small label, bold title, description)
    ('Lectures', 'Talks', 'each lecture introduces one topic, with time for questions'),
    ('Discussion', 'Lived experience and papers', 'the discussion of *An Unquiet Mind* (session 3) and student-led discussions of research papers'),
    ('Hands-on', 'Python workshops', 'you work with real brain data in notebooks; no prior neuroimaging experience is needed'),
]
FORMAT_NOTE = ('Slides are shown in the sessions and are not published online. '
               'Come prepared by reading the core readings for each session.')

# Assessment: (component, what it involves)
ASSESSMENT_INTRO = 'The course can be taken with or without a grade. If you want a grade, it is based on:'
ASSESSMENT = [
    ('Active participation', 'Contributing to discussions and hands-on workshops across the semester'),
    ('Presentation', 'A presentation during the course'),
    ('Written reflection', 'A written reflection on what you have learned during the course'),
]
ASSESSMENT_NOTE = 'Length, deadline and submission details are announced in the first session.'

# Optional extra section (for example a guide to the written assignment). Set to None to leave it out.
EXTRA = {
    'id': 'prepare',
    'title': 'How to prepare',
    'pill': 'Prepare',  # short label for the menu at the top
    'text': 'Three things help you get the most out of the sessions:',
    'items': [
        '**Session 3:** read Kay Redfield Jamison’s *An Unquiet Mind*, or at least its first part. The discussion builds on it.',
        '**Workshops:** bring a laptop that can run Python notebooks. Notebooks and setup steps are shared in class.',
        '**Before sessions 10–13:** refresh the normal distribution, percentiles and linear regression.',
    ],
}

# Speakers. TAGS colours each session by its speaker; SPEAKERS adds the photos and short bios.
TAG_LABEL = 'Speaker'   # column name in the schedule
TAGS = {'Thomas': '#4f7a37', 'Mebin': '#2d6f8e', 'Athu': '#a8651f', 'Nitin': '#7b4a92'}
SPEAKERS = {  # tag: (first name, last name, role, photo file in photos/, short bio)
    'Thomas': ('Thomas', 'Wolfers', 'Principal Investigator', 'thomas.jpg',
               'Leads the MHM Lab; develops machine-learning approaches to find individual-level factors in mental and '
               'neurological disorders. PhD, Radboud University; research posts in the Netherlands, Norway and the UK.'),
    'Mebin': ('Mebin Muhammed', 'Hamzakoya Sulaikha', 'PhD Candidate', 'mebin.jpg',
              'Builds longitudinal normative models for neuroimaging and other modalities, drawing on dynamic modeling. '
              'M.Tech, IIT Ropar.'),
    'Athu': ('Atharva (Athu)', 'Kand', 'PhD Candidate', 'athu.jpg',
             'Models how individual brain structure and function diverge over time, with stochastic, biologically '
             'informed models of uncertainty. MSc Cognitive Neuroscience, Donders Institute.'),
    'Nitin': ('Nitin', 'Sharma', 'PhD Candidate', 'nitin.jpg',
              'Develops transferable conditional brain charts linking brain structure to Alzheimer’s progression; '
              'domain adaptation for multi-site data. MSc Neural Information Processing, Tübingen.'),
}

READINGS_INTRO = ('Each session lists its guiding question and its readings. **Core** readings are for everyone, before the '
                  'session. **Optional** readings go deeper.')
READING_ID_USE = 'Use them to refer to papers in class.'

# Hands-on workshops: (small label, title, one line). Keep it to what students need, not what the notebooks teach.
WORKSHOPS = [
    ('Notebook 1 · fMRI basics', 'From raw fMRI data to a signal you can read', 'Load a single-subject scan and work with its signal.'),
    ('Notebook 2 · decoding', 'From voxels to regions to a classifier', 'A task dataset of a person viewing faces and houses.'),
    ('Interactive tutorial', 'Normative modeling: a visual story', 'An interactive walk-through to explore at your own pace.'),
]

# Parts and sessions. Each session: title, subtitle, guiding question, tag (a key of TAGS),
# core and optional readings. A reading: (citation, title, journal, link, note). Leave the link '' to search Google Scholar;
# the note (one line on what the paper does) is optional.
# Optional per session: about='one short line shown above the guiding question'.
PARTS = [
    ('Why the brain?', [
        dict(title='Introduction', short='Why the brain?', sub='Why Psychiatry Needs the Brain', tag='Thomas',
             question='What could brain measurements add to how psychiatric disorders are diagnosed today?',
             core=[('Insel & Cuthbert (2015)', 'Brain disorders? Precisely', 'Science', '', 'Argues that precise diagnosis in psychiatry needs dimensions grounded in brain and behaviour.'),
                   ('Kapur, Phillips & Insel (2012)', 'Why has it taken so long for biological psychiatry to develop clinical tests and what to do about it?', 'Molecular Psychiatry', '', 'Asks why biological psychiatry still has no clinical tests and proposes ways forward.')],
             opt=[('Insel et al. (2010)', 'Research Domain Criteria (RDoC): toward a new classification framework for research on mental disorders', 'American Journal of Psychiatry', ''),
                  ('Kotov et al. (2017)', 'The Hierarchical Taxonomy of Psychopathology (HiTOP): a dimensional alternative to traditional nosologies', 'Journal of Abnormal Psychology', '')]),
        dict(title='Bipolar Disorder & Schizophrenia', short='Clinical portrait', sub='A Clinical Portrait', tag='Thomas',
             question='How do the two disorders present, and how alike are patients who share a label?',
             core=[('Grande, Berk, Birmaher & Vieta (2016)', 'Bipolar disorder', 'The Lancet', '', 'Overview of the presentation, course, causes and treatment of bipolar disorder.'),
                   ('Jauhar, Johnstone & McKenna (2022)', 'Schizophrenia', 'The Lancet', '', 'Overview of the clinical picture, causes and treatment of schizophrenia.')],
             opt=[('McCutcheon, Reis Marques & Howes (2020)', 'Schizophrenia: an overview', 'JAMA Psychiatry', '')]),
        dict(title='Discussion: An Unquiet Mind', short='An Unquiet Mind', sub='Hearing Illness from the Inside', tag='Thomas',
             question='What does lived experience tell us that a diagnosis, or a scan, cannot?',
             core=[('Jamison (1995)', 'An Unquiet Mind: A Memoir of Moods and Madness', 'Alfred A. Knopf (book)', '', 'A psychologist’s memoir of living with bipolar disorder.')],
             opt=[]),
    ]),
    ('Individual differences', [
        dict(title='Mapping and Modeling Individual Differences I', short='Beyond the average', sub='Beyond the Average Patient', tag='Thomas',
             question='What does a difference between group averages tell us about any single patient?',
             core=[('Marquand et al. (2016)', 'Beyond lumping and splitting: a review of computational approaches for stratifying psychiatric disorders', 'Biological Psychiatry: Cognitive Neuroscience and Neuroimaging', '', 'Reviews computational methods for finding subgroups within psychiatric disorders.'),
                   ('Feczko et al. (2019)', 'The heterogeneity problem: approaches to identify psychiatric subtypes', 'Trends in Cognitive Sciences', '', 'Explains why patient groups are heterogeneous and how subtypes can be identified.')],
             opt=[('Segal et al. (2023)', 'Regional, circuit and network heterogeneity of brain abnormalities in psychiatric disorders', 'Nature Neuroscience', '')]),
        dict(title='Mapping and Modeling Individual Differences II', short='Variation to insight', sub='From Variation to Insight', tag='Thomas',
             question='How can variation between patients become information rather than noise?',
             core=[('Marquand, Rezek, Buitelaar & Beckmann (2016)', 'Understanding heterogeneity in clinical cohorts using normative models: beyond case-control studies', 'Biological Psychiatry', '', 'Introduces normative modeling as an alternative to case–control comparisons.'),
                   ('Wolfers et al. (2018)', 'Mapping the heterogeneous phenotype of schizophrenia and bipolar disorder using normative models', 'JAMA Psychiatry', '', 'Shows that people with the same diagnosis deviate from the norm in very different brain regions.')],
             opt=[('Wolfers et al. (2020)', 'Individual differences v. the average patient: mapping the heterogeneity in ADHD using normative models', 'Psychological Medicine', '')]),
    ]),
    ('Brain biomarkers', [
        dict(title='What Is a Structural Brain Biomarker? I', short='Structural I', sub='Reading the Brain’s Architecture', tag='Mebin',
             question='What does structural MRI measure, and what turns a measurement into a biomarker?',
             core=[('Fischl (2012)', 'FreeSurfer', 'NeuroImage', '', 'Describes FreeSurfer, widely used software for measuring brain structure from MRI.'),
                   ('van Erp et al. (2018)', 'Cortical brain abnormalities in 4474 individuals with schizophrenia and 5098 control subjects via the Enhancing Neuro Imaging Genetics Through Meta Analysis (ENIGMA) Consortium', 'Biological Psychiatry', '', 'Maps cortical thickness and surface area in schizophrenia across thousands of people.')],
             opt=[('Hibar et al. (2018)', 'Cortical abnormalities in bipolar disorder: an MRI analysis of 6503 individuals from the ENIGMA Bipolar Disorder Working Group', 'Molecular Psychiatry', '')]),
        dict(title='What Is a Structural Brain Biomarker? II', short='Structural II', sub='From Scans to Signals', tag='Mebin',
             question='What can go wrong between a raw scan and a number you can analyse?',
             core=[('Marek et al. (2022)', 'Reproducible brain-wide association studies require thousands of individuals', 'Nature', '', 'Tests how many participants brain-wide association studies need to be reproducible.'),
                   ('Fortin et al. (2018)', 'Harmonization of cortical thickness measurements across scanners and sites', 'NeuroImage', '', 'Removes scanner and site differences from cortical thickness data with ComBat.')],
             opt=[('Rosen et al. (2018)', 'Quantitative assessment of structural image quality', 'NeuroImage', '')]),
        dict(title='What Is a Functional Brain Biomarker? I', short='Functional I', sub='The Brain in Action', tag='Athu',
             question='What does fMRI actually measure, and what can it not tell us?',
             core=[('Logothetis (2008)', 'What we can do and what we cannot do with fMRI', 'Nature', '', 'Explains what the fMRI signal reflects and where its limits lie.'),
                   ('Biswal, Yetkin, Haughton & Hyde (1995)', 'Functional connectivity in the motor cortex of resting human brain using echo-planar MRI', 'Magnetic Resonance in Medicine', '', 'The first report of coordinated activity in the resting human brain.')],
             opt=[('Haxby et al. (2001)', 'Distributed and overlapping representations of faces and objects in ventral temporal cortex', 'Science', '')]),
        dict(title='What Is a Functional Brain Biomarker? II', short='Functional II', sub='Networks, Connectivity & Clinical Promise', tag='Athu',
             question='Can patterns of brain connectivity identify individuals, and do they hold up clinically?',
             core=[('Finn et al. (2015)', 'Functional connectome fingerprinting: identifying individuals using patterns of brain connectivity', 'Nature Neuroscience', '', 'Shows that a person’s connectivity pattern can identify them like a fingerprint.'),
                   ('Woo, Chang, Lindquist & Wager (2017)', 'Building better biomarkers: brain models in translational neuroimaging', 'Nature Neuroscience', '', 'Sets out how to build and test brain-based predictive models for clinical use.')],
             opt=[('Drysdale et al. (2017)', 'Resting-state connectivity biomarkers define neurophysiological subtypes of depression', 'Nature Medicine', ''),
                  ('Dinga et al. (2019)', 'Evaluating the evidence for biotypes of depression: methodological replication and extension of Drysdale et al. (2017)', 'NeuroImage: Clinical', '')]),
    ]),
    ('Normative modeling', [
        dict(title='What Is Normative Modeling?', short='What is it?', sub='Charting the Healthy Brain', tag='Nitin',
             question='What would a growth chart for the brain look like, and what is “normal”?',
             core=[('Marquand et al. (2019)', 'Conceptualizing mental disorders as deviations from normative functioning', 'Molecular Psychiatry', '', 'Frames mental disorders as deviations from a normative range.'),
                   ('Bethlehem et al. (2022)', 'Brain charts for the human lifespan', 'Nature', '', 'Builds reference charts of brain structure across the lifespan from over 100,000 scans.')],
             opt=[('Rutherford et al. (2022)', 'Charting brain growth and aging at high spatial precision', 'eLife', '')]),
        dict(title='How to Do Normative Modeling I', short='Data & design', sub='Data, Cohorts & Design', tag='Nitin',
             question='Which data does a normative model need, and who belongs in the reference group?',
             core=[('Rutherford et al. (2022)', 'The normative modeling framework for computational psychiatry', 'Nature Protocols', '', 'A step-by-step protocol for building normative models.'),
                   ('Bayer et al. (2022)', 'Site effects how-to and when: an overview of retrospective techniques to accommodate site effects in multi-site neuroimaging analyses', 'Frontiers in Neurology', '', 'Compares methods for handling site effects in multi-site imaging data.')],
             opt=[('Kia et al. (2020)', 'Hierarchical Bayesian regression for multi-site normative modeling of neuroimaging data', 'MICCAI 2020', '')]),
        dict(title='How to Do Normative Modeling II', short='Building the model', sub='Building the Model', tag='Nitin',
             question='How do we choose and check a model for the healthy range?',
             core=[('Fraza et al. (2021)', 'Warped Bayesian linear regression for normative modelling of big data', 'NeuroImage', '', 'A fast normative model for large datasets that handles non-Gaussian data.'),
                   ('Dinga et al. (2021)', 'Normative modeling of neuroimaging data using generalized additive models of location scale and shape', 'bioRxiv', '', 'Models the full distribution of brain measures, not only the mean.')],
             opt=[('Rigby & Stasinopoulos (2005)', 'Generalized additive models for location, scale and shape', 'Journal of the Royal Statistical Society: Series C', ''),
                  ('Ziegler et al. (2014)', 'Individualized Gaussian process-based prediction and detection of local and global gray matter abnormalities in elderly subjects', 'NeuroImage', '')]),
        dict(title='How to Do Normative Modeling III', short='Deviations', sub='Deviations, Interpretation & Application', tag='Nitin',
             question='What does it mean for one person to deviate from the norm, and what can we do with it?',
             core=[('Rutherford et al. (2023)', 'Evidence for embracing normative modeling', 'eLife', '', 'Compares normative deviations with raw brain data across several benchmark tasks.'),
                   ('Di Biase et al. (2023)', 'Mapping human brain charts cross-sectionally and longitudinally', 'PNAS', '', 'Tests whether charts built from single scans capture how individuals change over time.')],
             opt=[]),
    ]),
    ('Frontiers', [
        dict(title='The Newest Work from the Lab', short='Newest lab work', sub='Frontiers in Precision Psychiatry', tag='Thomas',
             about='A tour of current lab projects and where precision psychiatry goes next.',
             question='Where is precision psychiatry heading next?',
             core=[('Sharma et al. (2026)', 'Transferable conditional brain charts link cortico-subcortical structure to Alzheimer’s disease progression', 'arXiv', '', 'Brain charts that transfer across datasets and link brain structure to Alzheimer’s progression.')],
             opt=[]),
    ]),
]
