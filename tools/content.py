"""Site content: contact details, links and every text, in French and English.

Edit this file, then run `python3 tools/build.py` to regenerate the pages.
"""

EMAIL = 'contact@vpavocat.com'
SITE = 'https://www.ottavilawfirm.com'
PHONE = '+1 579-372-8150'
PHONE_TEL = '+15793728150'
CALENDLY = 'https://calendly.com/vanessa-poughon-avocat/consultation-immigration-canadienne-60-mn'
CALENDLY_FLASH = 'https://calendly.com/vanessa-poughon-avocat/consultation-flash-20mn-150-taxes'
AUDIT = 'https://a5c6-contact.systeme.io/commande-22ec70a7'
AUDIT_STUDENT = 'https://a5c6-contact.systeme.io/d4acbe58-5b116c48'
GUIDE_FREE = 'https://a5c6-contact.systeme.io/guidegratuit'
# systeme.io page of the "S'installer au Canada" guide, to come; while empty, its buttons go to the contact page.
INSTALL_GUIDE = 'https://a5c6-contact.systeme.io/sinstaller-au-canada'
CV_FREE = 'https://a5c6-contact.systeme.io/cvcanadien-e5451c58-4a4b1be3'
NEWSLETTER = 'https://a5c6-contact.systeme.io/newsletter'
EBOOK = 'https://a5c6-contact.systeme.io/guidealbertaachat-ee964b16'
INSTA = 'https://www.instagram.com/poughon_immigration'
# Same address as T[...]['address'], split for the structured data.
ADDRESS = dict(street='204, rue du Saint-Sacrement, bureau 300', city='Montréal', region='QC', postcode='H2Y 2S9', country='CA')

PAGES = ['home', 'services', 'ressources', 'cabinet', 'contact']
LEGAL_PAGES = ['cgv', 'privacy']
# Reachable only by a link Me Poughon sends: noindex, not in the nav, the sitemap or robots-allowed paths.
HIDDEN_PAGES = ['form', 'formRP', 'outil']
# French only: no English version is generated.
FR_ONLY = ['form', 'formRP', 'outil']
URL = {
    'fr': {'home': '/', 'services': '/services/', 'ressources': '/ressources/', 'cabinet': '/cabinet/', 'contact': '/contact/', 'cgv': '/cgv/', 'privacy': '/confidentialite/', 'form': '/formulaire/mobilite-francophone/', 'formRP': '/formulaire/immigration-permanente/', 'outil': '/outil/mobilite-francophone/'},
    'en': {'home': '/en/', 'services': '/en/services/', 'ressources': '/en/resources/', 'cabinet': '/en/firm/', 'contact': '/en/contact/', 'cgv': '/en/terms/', 'privacy': '/en/privacy/', 'form': '/en/', 'formRP': '/en/', 'outil': '/en/'},
}
T = {
    'fr': dict(
        legalNav={'cgv': 'CGV', 'privacy': 'Confidentialité'}, legalEyebrow='Informations légales',
        nav={'home': 'Accueil', 'services': 'Services', 'ressources': 'Ressources', 'cabinet': 'Le cabinet', 'contact': 'Contact'},
        homeLabel='Ottavi Law Firm — accueil', navLabel='Principale', langLabel='Langue', cta='Consultation',
        skip='Aller au contenu', footNav='Pied de page', footNavTitle='Navigation', footContact='Nous joindre',
        address='204, rue du Saint-Sacrement, bureau 300<br>Montréal (Québec) H2Y 2S9',
        legal="Me Vanessa Poughon, avocate au Barreau du Québec · n° de membre 381467&#8209;0 · Non membre du Barreau de l'Alberta.",
        bar="Avocate au Barreau du Québec · Numéro de membre 381467&#8209;0",
        notAlberta="(Non membre du Barreau de l'Alberta)",
        photo='[Photo actuelle du site]', photoLabel='Me Vanessa Poughon, avocate en immigration canadienne',
        audit="Audit Éclair — Travailleur", auditBlurb="Un questionnaire de 3 minutes, une analyse personnelle de vos réponses et un bilan détaillé sous 48 h.",
        auditSteps=["Réglez votre audit en toute sécurité.", "Répondez au questionnaire personnalisé (3 minutes).", "J'analyse personnellement votre profil.", "Recevez votre bilan stratégique détaillé sous 48 h (points forts, points faibles, programmes ciblés)."],
        auditPrice='49 $', auditUnit='CAD + taxes applicables', auditEuro='Crédité en cas de consultation ultérieure', auditCta="Réserver mon audit", auditCardCta='Obtenir un audit', heroAudit='Audit Éclair · 49 $ CAD',
        auditHook="Immigrer au Canada : connaissez vos options avant de vous lancer.",
        auditPitch="Votre projet d'immigration est un investissement. Mieux vaut savoir quelles voies correspondent à votre profil avant de vous engager.",
        auditStakes=["Avant de dépenser des milliers de dollars inutilement ou de perdre des mois précieux, assurez-vous de prendre la bonne voie.",
                     "Avant d'investir temps et argent, vérifiez que la voie envisagée correspond à votre profil."],
        auditWhyTitle='Pourquoi cet audit est indispensable',
        auditWhy=[('timer', "Allez à l'essentiel :", 'repérez les programmes qui ne correspondent pas à votre situation.'),
                  ('money', "Gagnez du temps et de l'argent :", 'concentrez-vous sur les démarches adaptées à votre profil.'),
                  ('search', 'Gagnez en clarté :', 'un avis franc et motivé sur votre situation.')],
        auditBonus="Votre audit est <strong>entièrement crédité</strong> sur votre première consultation stratégique complète. Si vous décidez de poursuivre avec nous, <strong>le prix de l'audit est déduit de celui de la consultation.</strong>",
        auditDisclaimer="Cet audit constitue une pré-évaluation d'éligibilité indicative sur la base de vos déclarations et ne remplace pas une consultation stratégique approfondie sur pièces.",
        auditImg="Brochure de l'Audit Éclair d'Ottavi Law Firm ouverte sur un bureau, avec ses quatre étapes",
        howTitle='Un processus simple et sécurisé',
        tagline="Un accompagnement juridique pour concrétiser votre projet d'immigration au Canada.",
        bio=["Avocate franco-canadienne, forte de neuf années d'expérience en droit criminel et immigration en France, Me Vanessa Poughon a poursuivi son engagement juridique au Canada en obtenant son admission au Barreau du Québec.", "Aujourd'hui établie en Alberta après avoir vécu six ans au Québec, elle met son expérience au service des personnes et des familles souhaitant concrétiser leur projet d'immigration canadienne.", "À travers son cabinet Ottavi Law Firm, elle offre un accompagnement juridique stratégique, rigoureux et humain dans le droit de l'immigration canadienne.", "Ses domaines de prédilection sont les programmes d'immigration fédéraux et provinciaux, notamment l'Entrée express et la Mobilité francophone.", "L'accompagnement juridique dans votre projet d'immigration au Canada, d'un océan à l'autre."],
        phoneLabel='Téléphone', mailLabel='Courriel',
        consult='Consultation stratégique 1&nbsp;h', heroConsult='Consultation stratégique',
        consultBlurb="Avec Vanessa Poughon. Ce rendez-vous s'adresse à toute personne souhaitant faire le point sur sa situation, évaluer la faisabilité d'un projet d'immigration au Canada et définir une stratégie adaptée à sa situation.",
        consultPrice='260 $', taxes='CAD + tx',
        flash='Consultation Flash 20 min', flashPrice='150 $',
        mandate='Mandat complet', mandatePrice='Sur devis', mandateCta='Nous contacter',
        mandateBlurb="Nous prenons en charge la stratégie de votre projet d'immigration au Canada et la préparation de votre dossier, de la façon la plus complète et la plus rigoureuse possible. Avant le dépôt, nous vérifions que votre dossier est complet et conforme aux exigences d'IRCC. La décision finale appartient à IRCC.",
        flashBlurb="Avec Vanessa Poughon. Cette consultation express est idéale si vous avez des questions précises sur votre éligibilité, le choix d'un programme ou un doute stratégique sur vos démarches auprès d'IRCC.", consultCta='Réserver sur Calendly', withV='Avec Vanessa Poughon',
        ebook='Ebook : Immigrer en Alberta en 2026', ebookPrice='19,99 $', ebookCta="Acheter l'ebook", ebookValue='Valeur totale : 39 $',
        ebookSub='Guide express pour les francophones', ebookCover="Couverture de l'ebook « Guide express : immigrer en Alberta en 2026 »",
        ebookBlurb="Ce guide pratique vous offre un aperçu des programmes actuels dédiés à l'immigration en Alberta pour les francophones.",
        ebookPitch="Vous souhaitez immigrer en Alberta et sécuriser votre projet d'avenir ? Ne gaspillez plus des heures à chercher des informations dispersées ou obsolètes. Ce guide pratique vous offre un aperçu des programmes actuels dédiés à l'immigration en Alberta pour les francophones. Découvrez les critères d'éligibilité de chaque programme et les étapes pour structurer votre démarche en toute confiance.",
        ebookListTitle='Ce que vous allez découvrir dans ce guide',
        ebookPoints=["Programme pilote d'immigration dans les communautés rurales (PPICR 2026)", "Les critères d'éligibilité et exigences linguistiques", "Des ressources indispensables pour vos procédures d'immigration", "Comment obtenir la résidence temporaire et permanente", "Un modèle de CV canadien", "Accès instantané au format PDF téléchargeable"],
        ebookBonus="<strong>En cadeau :</strong> 20 $ CAD de réduction sur votre consultation individuelle de stratégie d'immigration. Vous recevrez votre code de réduction par courriel.",
        guide='Guide «&nbsp;Immigrer au Canada&nbsp;» (édition 2026)',
        guidePoints=["Les 5 principales voies d'immigration", "Le fonctionnement d'Entrée express", "Les 5 erreurs qui coûtent cher aux candidats"],
        installGuide="Guide «&nbsp;S'installer au Canada&nbsp;» : les 5 premières démarches",
        installPoints=["Les 5 premières démarches, dans le bon ordre", "Carte santé et permis de conduire, province par province", "Les fournisseurs d'eau, d'électricité, de gaz, d'assurance, de banque, de téléphone et d'Internet"],
        guideCta='Recevoir le guide', free='Gratuit', cv='Modèle de CV au format canadien', cvCta='Recevoir le modèle',
        eyebrow='Me Vanessa Poughon, avocate', h1='Immigration <span>canadienne</span>',
        mailMe='Contactez-moi par courriel', facts='Coordonnées professionnelles',
        nlBlurb='Abonnez-vous à notre newsletter pour vous tenir informé des derniers changements en immigration canadienne.',
        subscribe="S'abonner", barLabel='Barreau', addrLabel='Adresse', specialty='Immigration canadienne',
        titles={'cgv': 'Conditions générales de vente', 'privacy': 'Politique de confidentialité', 'home': 'Avocate en immigration canadienne — Ottavi Law Firm', 'services': 'Audit et consultation en immigration', 'ressources': 'Guide gratuit pour immigrer au Canada', 'cabinet': 'Me Vanessa Poughon, avocate', 'contact': 'Contacter une avocate en immigration'},
        descs={
            'home': "Avocate en immigration canadienne à Montréal, membre du Barreau du Québec. Audit de profil dès 49 $ et consultation stratégique à distance, partout au Canada.",
            'services': "Audit Éclair travailleur ou étudiant, consultation stratégique, mandat complet et ebook Alberta : l'accompagnement en immigration canadienne qu'il vous faut.",
            'ressources': "Guide gratuit « Immigrer au Canada » (édition 2026) : voies d'immigration, Entrée express, erreurs à éviter. Et un modèle de CV au format canadien.",
            'cabinet': "Me Vanessa Poughon, avocate au Barreau du Québec, 9 ans d'expérience : programmes fédéraux et provinciaux, Entrée express, Mobilité francophone.",
            'contact': "Écrivez à Me Vanessa Poughon ou réservez une consultation en immigration canadienne, à distance, où que vous soyez dans le monde.",
            'cgv': "Conditions générales de vente d'Ottavi Law Firm pour les achats en ligne : audits, consultations et ebook.",
            'privacy': "Politique de confidentialité d'Ottavi Law Firm : renseignements recueillis, utilisation, conservation et vos droits.",
        },
    ),
    'en': dict(
        legalNav={'cgv': 'Terms of sale', 'privacy': 'Privacy'}, legalEyebrow='Legal',
        nav={'home': 'Home', 'services': 'Services', 'ressources': 'Resources', 'cabinet': 'The firm', 'contact': 'Contact'},
        homeLabel='Ottavi Law Firm — home', navLabel='Main', langLabel='Language', cta='Consultation',
        skip='Skip to content', footNav='Footer', footNavTitle='Navigate', footContact='Contact',
        address='204 Saint-Sacrement Street, Suite 300<br>Montréal, QC H2Y 2S9',
        legal='Vanessa Poughon, lawyer, member of the Barreau du Québec · no. 381467&#8209;0 · Not a member of the Law Society of Alberta.',
        bar='Member of the Barreau du Québec · Member no. 381467&#8209;0',
        notAlberta='(Not a member of the Law Society of Alberta)',
        photo='[Current site photo]', photoLabel='Vanessa Poughon, Canadian immigration lawyer',
        audit='Express Audit — Worker', auditBlurb='A 3-minute questionnaire, a personal analysis of your answers and a detailed report within 48 hours.',
        auditSteps=['Pay for your audit securely.', 'Answer the personalized questionnaire (3 minutes).', 'I personally analyze your profile.', 'Receive your detailed strategic report within 48 hours (strengths, weaknesses, programs to target).'],
        auditPrice='$49', auditUnit='CAD + applicable taxes', auditEuro='Credited toward a later consultation', auditCta='Book my audit', auditCardCta='Get an audit', heroAudit='Express audit · CAD $49',
        auditHook='Immigrating to Canada: know your options before you start.',
        auditPitch="Your immigration project is an investment. It is best to know which pathways fit your profile before you commit.",
        auditStakes=['Before spending thousands of dollars for nothing or losing precious months, make sure you are on the right path.',
                     'Before investing time and money, check that the path you have in mind fits your profile.'],
        auditWhyTitle='Why this audit is essential',
        auditWhy=[('timer', 'Focus on what matters:', 'spot the programs that do not fit your situation.'),
                  ('money', 'Save time and money:', 'focus on the options suited to your profile.'),
                  ('search', 'Gain clarity:', 'a frank, reasoned opinion on your situation.')],
        auditBonus='Your audit is <strong>fully credited</strong> toward your first full strategy consultation. If you decide to continue with us, <strong>the cost of the audit is deducted from the consultation fee.</strong>',
        auditDisclaimer='This audit is an indicative pre-assessment of eligibility based on your own statements. It does not replace an in-depth strategy consultation based on documents.',
        auditImg='Ottavi Law Firm Express Audit brochure open on a desk, showing its four steps',
        howTitle='A simple, secure process',
        tagline='Legal support to make your immigration project to Canada a reality.',
        bio=['A French-Canadian lawyer with nine years of experience in criminal and immigration law in France, Vanessa Poughon continued her legal career in Canada by being admitted to the Barreau du Québec.', 'Now based in Alberta after living six years in Québec, she helps individuals and families make their Canadian immigration plans a reality.', 'Through her firm Ottavi Law Firm, she offers strategic, rigorous and human legal support in Canadian immigration law.', 'Her areas of focus are federal and provincial immigration programs, including Express Entry and Francophone Mobility.', 'Legal support for your immigration project in Canada, from coast to coast.'],
        phoneLabel='Phone', mailLabel='Email',
        consult='1-hour strategy consultation', heroConsult='Strategy consultation',
        consultBlurb='With Vanessa Poughon. This appointment is for anyone who wants to take stock of their situation, assess whether an immigration project to Canada is feasible, and define a strategy suited to their situation.',
        consultPrice='$260', taxes='CAD + tax',
        flash='20-minute flash consultation', flashPrice='$150',
        mandate='Full mandate', mandatePrice='On quote', mandateCta='Contact us',
        mandateBlurb="We handle the strategy of your immigration project to Canada and the preparation of your application, as completely and rigorously as possible. Before it is submitted, we check that your application is complete and meets IRCC's requirements. The final decision rests with IRCC.",
        flashBlurb='With Vanessa Poughon. This express consultation is ideal if you have specific questions about your eligibility, the choice of a program, or a strategic doubt about your applications with IRCC.', consultCta='Book on Calendly', withV='With Vanessa Poughon',
        ebook='Ebook: Immigrating to Alberta in 2026', ebookPrice='$19.99', ebookCta='Buy the ebook', ebookValue='Total value: $39',
        ebookSub='Express guide for French speakers (in French)', ebookCover='Cover of the ebook “Guide express : immigrer en Alberta en 2026”',
        ebookBlurb='This practical guide gives you an overview of the current immigration programs in Alberta for French speakers.',
        ebookPitch='Want to immigrate to Alberta and secure your future? Stop wasting hours looking for scattered or outdated information. This practical guide gives you an overview of the current immigration programs in Alberta for French speakers. Discover the eligibility criteria of each program and the steps to plan your application with confidence.',
        ebookListTitle="What you'll find in this guide",
        ebookPoints=['Rural Community Immigration Pilot (RCIP 2026)', 'Eligibility criteria and language requirements', 'Essential resources for your immigration procedures', 'How to obtain temporary and permanent residence', 'A Canadian CV template', 'Instant access as a downloadable PDF'],
        ebookBonus='<strong>Bonus:</strong> CAD $20 off your individual immigration strategy consultation. You will receive your discount code by email.',
        guide='“Immigrating to Canada” guide (2026 edition)',
        guidePoints=['The 5 main immigration pathways', 'How Express Entry works', 'The 5 costliest mistakes applicants make'],
        installGuide='“Settling in Canada” guide: the first 5 steps (in French)',
        installPoints=['The first 5 steps, in the right order', 'Health card and driver’s licence, province by province', 'Providers for water, power, gas, insurance, banking, phone and internet'],
        guideCta='Get the guide', free='Free', cv='Canadian-format CV template', cvCta='Get the template',
        eyebrow='Vanessa Poughon, lawyer', h1='Canadian <span>immigration</span>',
        mailMe='Contact me by email', facts='Professional details',
        nlBlurb='Subscribe to our newsletter to stay informed about the latest changes in Canadian immigration.',
        subscribe='Subscribe', barLabel='Bar', addrLabel='Address', specialty='Canadian immigration',
        titles={'cgv': 'Terms of sale', 'privacy': 'Privacy policy', 'home': 'Canadian Immigration Lawyer — Ottavi Law Firm', 'services': 'Immigration audit and consultation', 'ressources': 'Free guide to immigrating to Canada', 'cabinet': 'Vanessa Poughon, lawyer', 'contact': 'Contact an immigration lawyer'},
        descs={
            'home': 'Canadian immigration lawyer in Montréal, member of the Barreau du Québec. Profile audit from $49 and remote strategy consultations, anywhere in Canada.',
            'services': 'Express Audit for workers and students, strategy consultation, full mandate and Alberta ebook: the Canadian immigration support that fits your situation.',
            'ressources': 'Free “Immigrating to Canada” guide (2026 edition): immigration pathways, Express Entry, mistakes to avoid. Plus a Canadian-format CV template.',
            'cabinet': 'Vanessa Poughon, member of the Barreau du Québec, 9 years of experience: federal and provincial programs, Express Entry, Francophone Mobility.',
            'contact': 'Write to Vanessa Poughon or book a Canadian immigration consultation, remotely, wherever you are in the world.',
            'cgv': 'Terms of sale of Ottavi Law Firm for online purchases: audits, consultations and ebook.',
            'privacy': 'Privacy policy of Ottavi Law Firm: what information is collected, how it is used and kept, and your rights.',
        },
    ),
}

# Texts added with the Ivoire redesign.
T['fr'].update(
    heroTitle="Immigrer au Canada,<br><em>accompagné par une avocate.</em>",
    heroPrimary='Réserver une consultation', heroSecondary="Faire l'Audit Éclair · 49 $",
    trust=["Membre du Barreau du Québec · n°&nbsp;381467&#8209;0", "Accompagnement à distance, où que vous soyez dans le monde"],
    chooseEyebrow='Services', chooseTitle='Par où commencer&nbsp;?',
    chooseLead="Choisissez l'accompagnement qui correspond à votre situation.",
    needs={'audit': "Je veux savoir si mon profil intéresse le Canada", 'student': "Je veux étudier au Canada", 'flash': "J'ai quelques questions précises",
           'consult': "Je veux évaluer mon projet et définir ma stratégie", 'mandate': "Je veux être accompagné de A à&nbsp;Z"},
    seeAll='Voir le détail des services',
    aboutEyebrow='Votre avocate', aboutCta='Découvrir le cabinet',
    ebookEyebrow='Ebook', ebookMore="Découvrir l'ebook",
    resEyebrow='Ressources gratuites', resTitle='Préparez votre projet',
    resLead='Des documents gratuits pour bien démarrer.',
    finalTitle='Votre projet mérite une stratégie solide.',
    finalLead="Réservez un rendez-vous avec Me Poughon ou écrivez-nous : nous vous répondons rapidement.",
    servicesLead="De la première vérification à la prise en charge complète : choisissez le niveau d'accompagnement dont vous avez besoin.",
    servicesTitle='Nos services en immigration canadienne', resourcesTitle='Ressources gratuites pour immigrer au Canada', contactTitle='Contacter votre avocate en immigration',
    jump='Aller à', mandateMore='Sur devis, selon votre dossier.',
    menu='Menu', close='Fermer', mobileBook='Consultation', mobileAudit='Audit 49 $',
    contactLead='Une question sur votre projet ? Écrivez-nous ou réservez directement un rendez-vous.',
    remote='Consultations à distance, où que vous soyez dans le monde.',
    bookTitle='Réserver un rendez-vous', writeTitle='Nous écrire', findTitle='Nous trouver',
    areasTitle='Domaines de prédilection',
    areas=['Entrée express', 'Mobilité francophone', "Programmes d'immigration fédéraux"],
    cabinetLead="Un accompagnement juridique stratégique, rigoureux et humain en droit de l'immigration canadienne.",
    affEyebrow='Affiliations',
    affTitle="Membre du Barreau du Québec et des associations en droit de l'immigration canadienne",
    affiliations=[
        ('barreau-du-quebec', 'Logo du Barreau du Québec', 575, 171, 'Membre du Barreau du Québec', 'https://www.barreau.qc.ca/fr/trouver-un-avocat/membre/?id=1a98d38602211a4c099e6c84482e4f6abdf1a2d61cd007e1affc97580604c684&amp;backUrl=%2Ffr%2Ftrouver-un-avocat%2Fresultats%2F%3Fn%3DPoughon%252C%2BVanessa'),
        ('aqaadi', "Logo de l'AQAADI", 587, 158, "Membre de l'Association québécoise des avocats et avocates en droit de l'immigration (AQAADI)", 'https://www.aqaadi.com/fr'),
        ('cila-acai', "Logo de l'ACAI / CILA", 410, 191, "Membre de l'Association canadienne des avocats en immigration (ACAI / CILA)", 'https://cila.co/fr/?lang=fr'),
    ],
    affVisit='Visiter le site',
    resourcesLead='Des ressources gratuites pour préparer votre projet en toute confiance.',
    per='', priceFrom='',
)
T['en'].update(
    heroTitle='Immigrate to Canada,<br><em>with a lawyer by your side.</em>',
    heroPrimary='Book a consultation', heroSecondary='Take the Express Audit · $49',
    trust=['Member of the Barreau du Québec · no.&nbsp;381467&#8209;0', 'Remote support, wherever you are in the world'],
    chooseEyebrow='Services', chooseTitle='Where to start?',
    chooseLead='Pick the support that fits your situation.',
    needs={'audit': "I want to know whether Canada is interested in my profile", 'student': 'I want to study in Canada', 'flash': 'I have a few specific questions',
           'consult': 'I want to assess my project and set my strategy', 'mandate': 'I want support from start to finish'},
    seeAll='See all services in detail',
    aboutEyebrow='Your lawyer', aboutCta='About the firm',
    ebookEyebrow='Ebook', ebookMore='Discover the ebook',
    resEyebrow='Free resources', resTitle='Prepare your project',
    resLead='Free documents to get started.',
    finalTitle='Your project deserves a solid strategy.',
    finalLead='Book an appointment with Vanessa Poughon or write to us: we reply quickly.',
    servicesLead='From a first check to full support: choose the level of help you need.',
    servicesTitle='Our Canadian immigration services', resourcesTitle='Free resources for immigrating to Canada', contactTitle='Contact your immigration lawyer',
    jump='Jump to', mandateMore='On quote, depending on your file.',
    menu='Menu', close='Close', mobileBook='Consultation', mobileAudit='Audit $49',
    contactLead='A question about your project? Write to us or book an appointment directly.',
    remote='Remote consultations, wherever you are in the world.',
    bookTitle='Book an appointment', writeTitle='Write to us', findTitle='Find us',
    areasTitle='Areas of focus',
    areas=['Express Entry', 'Francophone Mobility', 'Federal immigration programs'],
    cabinetLead='Strategic, rigorous and human legal support in Canadian immigration law.',
    affEyebrow='Affiliations',
    affTitle='Member of the Barreau du Québec and of Canadian immigration law associations',
    affiliations=[
        ('barreau-du-quebec', 'Barreau du Québec logo', 575, 171, 'Member of the Barreau du Québec', 'https://www.barreau.qc.ca/fr/trouver-un-avocat/membre/?id=1a98d38602211a4c099e6c84482e4f6abdf1a2d61cd007e1affc97580604c684&amp;backUrl=%2Ffr%2Ftrouver-un-avocat%2Fresultats%2F%3Fn%3DPoughon%252C%2BVanessa'),
        ('aqaadi', 'AQAADI logo', 587, 158, 'Member of the Association québécoise des avocats et avocates en droit de l\'immigration (AQAADI)', 'https://www.aqaadi.com/fr'),
        ('cila-acai', 'CILA / ACAI logo', 410, 191, 'Member of the Canadian Immigration Lawyers Association (CILA / ACAI)', 'https://cila.co/'),
    ],
    affVisit='Visit website',
    resourcesLead='Free resources to prepare your project with confidence.',
    per='', priceFrom='',
)

# Free resources and student audit: visitors continue on her systeme.io pages.
T['fr'].update(
    resNote='Indiquez votre courriel sur la page suivante pour recevoir le document.',
    student='Audit Éclair — Étudiant', studentCardCta='Obtenir un audit', studentCta='Réserver votre audit',
    studentBlurb="Sécurisez votre projet d'études avant d'investir des milliers de dollars. Bilan détaillé sous 48 h.",
    studentPitch="Vous souhaitez faire des études au Canada ? Un dossier incomplet ou mal préparé peut entraîner un refus de votre demande. Faites le point sur votre projet d'études avant d'y investir des milliers de dollars.",
    studentListTitle="Que contient l'audit",
    studentPoints=["Diagnostic d'admissibilité stratégique", "Détection des points faibles de votre dossier", "Feuille de route personnalisée", "Conseils pour votre demande de permis", "Votre bilan détaillé sous 48 h"],
    studentBonus="<strong>Le petit plus :</strong> si vous nous confiez ensuite la prise en charge complète de votre dossier, vos 49 $ sont intégralement déduits de votre prestation.",
)
T['en'].update(
    resNote='Enter your email on the next page to receive the document.',
    student='Express Audit — Student', studentCardCta='Get an audit', studentCta='Book your audit',
    studentBlurb='Secure your study project before investing thousands of dollars. Detailed report within 48 hours.',
    studentPitch="Want to study in Canada? An incomplete or poorly prepared application may lead to a refusal. Take stock of your study project before investing thousands of dollars in it.",
    studentListTitle="What the audit includes",
    studentPoints=['Strategic eligibility diagnosis', 'Identifying the weak points of your application', 'A personalized roadmap', 'Advice for your permit application', 'Your detailed report within 48 hours'],
    studentBonus="<strong>A little extra:</strong> if you then entrust us with your entire application, your $49 is fully deducted from our fee.",
)

# Intake form page (/formulaire/mobilite-francophone/, French only for now): the questions are in assets/formulaire/form-def.js.
T['fr'].update(
    formEyebrow='Questionnaire client', formTitle="Votre questionnaire",
    formLead="Répondez à votre rythme : vos réponses s'enregistrent sur votre appareil et ne sont envoyées nulle part. À la fin, vous créez un PDF et vous l'envoyez à Me Poughon par courriel.",
    formNoscript="Ce questionnaire a besoin de JavaScript. Activez-le dans votre navigateur, ou écrivez-nous à",
)
T['fr']['titles']['form'] = 'Questionnaire client'
T['fr']['descs']['form'] = "Questionnaire client d'Ottavi Law Firm : vos réponses restent sur votre appareil."
T['en'].update(
    formEyebrow='Client questionnaire', formTitle='Your questionnaire',
    formLead='Answer at your own pace: your answers are saved on your device and sent nowhere. At the end, you create a PDF and email it to Ms. Poughon.',
    formNoscript='This questionnaire needs JavaScript. Turn it on in your browser, or write to us at',
)
# Permanent residence questionnaire (/formulaire/immigration-permanente/): same page, questions in assets/formulaire/form-def-rp.js.
T['fr']['titles']['formRP'] = T['fr']['titles']['form']
T['fr']['descs']['formRP'] = T['fr']['descs']['form']
T['en']['titles']['form'] = 'Client questionnaire'
T['en']['descs']['form'] = 'Ottavi Law Firm client questionnaire: your answers stay on your device.'
T['en']['titles']['formRP'] = T['en']['titles']['form']
T['en']['descs']['formRP'] = T['en']['descs']['form']

# Private tool page (/outil/mobilite-francophone/), French only: Me Poughon turns a client's questionnaire PDF into the filled IMM 5710 (in Canada) or IMM 1295 (outside Canada).
T['fr']['titles']['outil'] = 'Mobilité francophone : IMM 5710 ou IMM 1295'
T['fr']['descs']['outil'] = 'Outil interne : remplir le formulaire IMM 5710 ou IMM 1295 à partir du questionnaire d’un client.'
T['fr'].update(
    outilEyebrow='Outil interne', outilTitle='Mobilité francophone : IMM 5710 ou IMM 1295',
    outilLead="Déposez le PDF du questionnaire envoyé par le client : le formulaire d’IRCC est rempli dans votre navigateur : IMM 5710 si le client est au Canada, IMM 1295 s’il est à l’extérieur. Rien n'est envoyé sur Internet.",
)

# Under the audit buttons, FAQ and short bio on the services page (owner's list, 2026-11-26).
T['fr'].update(
    auditAfter=["<strong>Délai :</strong> votre bilan sous 48 h ouvrables après réception du questionnaire complété.",
                "<strong>Remboursement :</strong> aucun, sauf si votre bilan ne vous est jamais envoyé.",
                "<strong>Ensuite :</strong> après le paiement, vous recevez un questionnaire à remplir, puis votre bilan par courriel."],
    shortBioTitle='Qui analyse votre dossier',
    shortBio="Me Vanessa Poughon, avocate au Barreau du Québec, neuf ans d'expérience en droit de l'immigration et en droit criminel en France. Elle analyse personnellement chaque questionnaire et rédige votre bilan.",
    shortBioCta='Découvrir le cabinet',
    faqEyebrow='FAQ', faqTitle="Questions fréquentes sur l'Audit Éclair",
    faq=[
        ("Qu'est-ce que l'Audit Éclair ?", "<p>C'est une analyse rapide de votre situation, faite par une avocate en immigration canadienne : vous recevez un bilan écrit qui fait le point sur les options possibles pour votre projet.</p>"),
        ("Combien ça coûte ?", "<p>49 $ CAD + taxes applicables. Ce montant est crédité si vous prenez ensuite une consultation avec moi.</p>"),
        ("Comment ça se passe ?", "<ol><li>Vous réglez l'audit en ligne.</li><li>Vous remplissez le questionnaire.</li><li>Vous recevez votre bilan par courriel, sous 48 h ouvrables.</li></ol>"),
        ("Quel est le délai pour recevoir mon bilan ?", "<p>48 h ouvrables après réception du questionnaire complété.</p>"),
        ("Puis-je être remboursé(e) ?", "<p>Pas de remboursement, sauf si l'audit n'est jamais envoyé. Si je prouve que votre bilan vous a été adressé, il n'est pas remboursé.</p>"),
        ("Est-ce un avis juridique ?", "<p>Le bilan est une première analyse personnalisée, préparée par une avocate à partir de vos seules déclarations, sans examen de vos documents. Pour un avis juridique complet sur votre dossier, il faut prendre une consultation.</p>"),
        ("Je vis en France / hors du Canada : puis-je faire l'audit ?", "<p>Oui, l'audit se fait entièrement en ligne, quel que soit votre pays de résidence.</p>"),
        ("Mes documents et informations sont-ils confidentiels ?", "<p>Oui, les informations que vous transmettez sont traitées de façon confidentielle et ne servent qu'à préparer votre bilan.</p>"),
        ("Puis-je choisir la consultation directement, sans audit ?", f'<p>Oui, vous pouvez <a href="{CALENDLY}" rel="noopener">réserver une consultation de 60 minutes</a>.</p>'),
        ("Garantissez-vous un résultat ?", "<p>Non. Personne ne peut garantir l'issue d'une demande d'immigration : la décision revient toujours à IRCC. Mon rôle est de vous aider à choisir la bonne voie et à présenter un dossier solide.</p>"),
    ],
)
T['en'].update(
    auditAfter=["<strong>Timeframe:</strong> your report within 48 business hours of receiving your completed questionnaire.",
                "<strong>Refunds:</strong> none, unless your report is never sent to you.",
                "<strong>Next:</strong> after payment, you receive a questionnaire to fill in, then your report by email."],
    shortBioTitle='Who reviews your file',
    shortBio="Vanessa Poughon, member of the Barreau du Québec, with nine years of experience in immigration and criminal law in France. She personally reviews every questionnaire and writes your report.",
    shortBioCta='About the firm',
    faqEyebrow='FAQ', faqTitle='Express Audit: frequently asked questions',
    faq=[
        ("What is the Express Audit?", "<p>A quick review of your situation by a Canadian immigration lawyer: you receive a written report that sets out the possible options for your project.</p>"),
        ("How much does it cost?", "<p>CAD $49 + applicable taxes. This amount is credited if you then book a consultation with me.</p>"),
        ("How does it work?", "<ol><li>You pay for the audit online.</li><li>You fill in the questionnaire.</li><li>You receive your report by email, within 48 business hours.</li></ol>"),
        ("How long until I get my report?", "<p>48 business hours after we receive your completed questionnaire.</p>"),
        ("Can I get a refund?", "<p>No refund, unless the audit is never sent. If I can show that your report was sent to you, it is not refunded.</p>"),
        ("Is this legal advice?", "<p>The report is a first personalized analysis, prepared by a lawyer from your own statements only, without reviewing your documents. For full legal advice on your file, you need to book a consultation.</p>"),
        ("I live in France / outside Canada: can I take the audit?", "<p>Yes, the audit is done entirely online, whatever your country of residence.</p>"),
        ("Are my documents and information confidential?", "<p>Yes, the information you send is treated confidentially and is used only to prepare your report.</p>"),
        ("Can I book a consultation directly, without the audit?", f'<p>Yes, you can <a href="{CALENDLY}" rel="noopener">book a 60-minute consultation</a>.</p>'),
        ("Do you guarantee a result?", "<p>No. No one can guarantee the outcome of an immigration application: the decision always rests with IRCC. My role is to help you choose the right path and present a strong application.</p>"),
    ],
)

# Dedicated worker audit page (/audit-eclair-travailleur/, owner 2026-11-30): built from the audit texts above; the texts
# below are new (to be reread by Me Poughon, see FOLLOW-UP.md). Not in the main nav (DECISIONS.md).
OFFER_PAGES = ['auditWorker']
URL['fr']['auditWorker'] = '/audit-eclair-travailleur/'
URL['en']['auditWorker'] = '/en/express-audit-worker/'
T['fr']['titles']['auditWorker'] = "Audit Éclair Travailleur : bilan de votre profil d'immigration"
T['fr']['descs']['auditWorker'] = ("Audit Éclair Travailleur, 49 $ CAD : une avocate du Barreau du Québec analyse votre profil et vous envoie "
                                   "un bilan écrit sous 48 h ouvrables : points forts, points faibles, programmes à cibler.")
T['en']['titles']['auditWorker'] = 'Worker Express Audit: a review of your immigration profile'
T['en']['descs']['auditWorker'] = ('Worker Express Audit, CAD $49: a member of the Barreau du Québec reviews your profile and sends you '
                                   'a written report within 48 business hours: strengths, weaknesses, programs to target.')
T['fr'].update(
    awMore="Tout savoir sur l'Audit Éclair Travailleur",
    awForEyebrow='Pour qui', awForTitle="À qui s'adresse cet audit ?",
    awFor=[('globe', "Vous travaillez à l'étranger", "et vous souhaitez immigrer au Canada pour y travailler ou vous y établir."),
           ('pin', 'Vous êtes travailleur temporaire au Canada', "et vous envisagez la résidence permanente."),
           ('search', 'Vous hésitez entre plusieurs programmes', "(Entrée express, programmes provinciaux, Mobilité francophone…) et vous voulez savoir lesquels correspondent à votre profil."),
           ('money', 'Vous voulez y voir clair avant de dépenser', "en tests de langue, en évaluation de diplômes ou en démarches."),
           ],
    awStudentNote="Votre projet porte sur des études au Canada ? L'Audit Éclair — Étudiant est fait pour vous.",
    awGetEyebrow='Votre bilan', awGetTitle='Ce que contient votre bilan',
    awGetLead="Un bilan écrit, rédigé personnellement par Me Poughon à partir de vos réponses au questionnaire, et envoyé par courriel.",
    awGet=[('Vos points forts', "les éléments de votre profil qui jouent en votre faveur."),
           ('Vos points faibles', "les éléments qui peuvent freiner votre projet."),
           ('Les programmes à cibler', "les voies d'immigration qui semblent correspondre à votre situation, et celles qui ne lui correspondent pas.")],
    awHowEyebrow='En 4 étapes', awWhyEyebrow='Pourquoi',
    awAfterTitle='Et après votre audit ?',
    awAfter="Votre bilan en main, vous décidez de la suite&nbsp;: avancer par vous-même, réserver une consultation stratégique complète pour un avis sur pièces, ou nous confier votre dossier.",
    awFinalTitle="Faites le point sur votre profil avant d'investir.",
    awFinalLead="49 $ CAD + taxes applicables, crédités sur votre consultation stratégique si vous poursuivez avec nous.",
)
T['en'].update(
    awMore='Everything about the Worker Express Audit',
    awForEyebrow="Who it's for", awForTitle='Who is this audit for?',
    awFor=[('globe', 'You work abroad', 'and want to immigrate to Canada to work or settle there.'),
           ('pin', 'You are a temporary worker in Canada', 'and are considering permanent residence.'),
           ('search', 'You are hesitating between several programs', '(Express Entry, provincial programs, Francophone Mobility…) and want to know which ones fit your profile.'),
           ('money', 'You want a clear picture before spending', 'on language tests, credential assessments or applications.'),
           ],
    awStudentNote='Planning to study in Canada? The Express Audit — Student is made for you.',
    awGetEyebrow='Your report', awGetTitle='What your report covers',
    awGetLead='A written report, personally prepared by Vanessa Poughon from your answers to the questionnaire, and sent by email.',
    awGet=[('Your strengths', 'the parts of your profile that work in your favour.'),
           ('Your weaknesses', 'the parts that may hold your project back.'),
           ('The programs to target', 'the immigration pathways that seem to fit your situation, and those that do not.')],
    awHowEyebrow='In 4 steps', awWhyEyebrow='Why',
    awAfterTitle='What happens after your audit?',
    awAfter='With your report in hand, you decide what comes next: move forward on your own, book a full strategy consultation for an opinion based on your documents, or entrust us with your application.',
    awFinalTitle='Take stock of your profile before you invest.',
    awFinalLead='CAD $49 + applicable taxes, credited toward your strategy consultation if you continue with us.',
)

# Ethics review (2026-12-03): fees note (Code de déontologie des avocats, art. 146-150) and a site-wide disclaimer.
T['fr'].update(
    feesTitle='À savoir sur nos honoraires',
    feesNote=["Les prix affichés sont nos honoraires, en dollars canadiens, taxes applicables en sus.",
              "Ils ne comprennent pas les frais gouvernementaux exigés par IRCC (frais de traitement, données biométriques, droit de résidence permanente…) ni les autres débours (traductions, tests de langue, évaluation des diplômes…), que vous payez directement.",
              "Selon votre situation, d'autres services, comme une consultation stratégique ou un mandat complet, peuvent être nécessaires. Ils ne sont pas compris dans le prix d'un audit ou d'une consultation et sont facturés séparément."],
    disclaimer="Le contenu de ce site est de l'information générale et ne constitue pas un avis juridique. Un avis juridique suppose l'analyse de votre situation dans le cadre d'une consultation ou d'un mandat.",
)
T['en'].update(
    feesTitle='About our fees',
    feesNote=["Prices shown are our professional fees, in Canadian dollars, plus applicable taxes.",
              "They do not include government fees charged by IRCC (processing fees, biometrics, right of permanent residence fee…) or other disbursements (translations, language tests, credential assessments…), which you pay directly.",
              "Depending on your situation, other services, such as a strategy consultation or full representation, may be needed. They are not included in the price of an audit or a consultation and are billed separately."],
    disclaimer="The content of this site is general information and does not constitute legal advice. Legal advice requires an analysis of your situation in a consultation or under a mandate.",
)

# Free tool « Quel programme d'immigration pour vous ? » (2026-12-08): public, indexed, not in the main nav; linked from
# Resources and the home resources section. Runs only in the visitor's browser (nothing sent). The questions, the
# program texts and the rules are in assets/outil-programmes/programmes.js (to be reviewed by Me Poughon, FOLLOW-UP.md).
TOOL_PAGES = ['quiz']
URL['fr']['quiz'] = '/quel-programme/'
URL['en']['quiz'] = '/en/which-program/'
T['fr']['titles']['quiz'] = "Quel programme d'immigration pour vous ?"
T['fr']['descs']['quiz'] = ("Outil gratuit : répondez à quelques questions et voyez quels programmes d'immigration canadienne explorer "
                            "(Entrée express, Mobilité francophone, PVT, parrainage…). Vos réponses restent dans votre navigateur.")
T['en']['titles']['quiz'] = 'Which immigration program could fit you?'
T['en']['descs']['quiz'] = ('Free tool: answer a few questions and see which Canadian immigration programs to explore '
                            '(Express Entry, Francophone Mobility, working holiday, sponsorship…). Your answers stay in your browser.')
T['fr'].update(
    quizEyebrow='Outil gratuit', quizCrumb='Quel programme ?',
    quizTitle="Quel programme d'immigration pour vous&nbsp;?",
    quizLead="Répondez à quelques questions courtes : vous obtenez tout de suite une liste de programmes canadiens à explorer, selon votre situation.",
    quizNoscript="Cet outil a besoin de JavaScript. Activez-le dans votre navigateur, ou réservez une consultation.",
    quizCard="Quel programme d'immigration pour vous&nbsp;?", quizThumb='Quel programme ?', quizThumbSub='Outil gratuit',
    quizPoints=["Quelques questions courtes, environ 3 minutes", "Des pistes à explorer, affichées tout de suite", "Vos réponses restent dans votre navigateur : rien n'est envoyé automatiquement"],
    quizCta="Commencer l'outil",
    freeBadge='100&nbsp;% gratuit',  # big badge on the tool page, its cards and the teaser (owner: « le gratuit doit être en gros »)
)
T['en'].update(
    quizEyebrow='Free tool', quizCrumb='Which program?',
    quizTitle='Which immigration program could fit you?',
    quizLead='Answer a few short questions and get an immediate list of Canadian programs to explore, based on your situation.',
    quizNoscript='This tool needs JavaScript. Turn it on in your browser, or book a consultation.',
    quizCard='Which immigration program could fit you?', quizThumb='Which program?', quizThumbSub='Free tool',
    quizPoints=['A few short questions, about 3 minutes', 'Pathways to explore, shown right away', 'Your answers stay in your browser: nothing is sent automatically'],
    quizCta='Start the tool',
    freeBadge='100% free',
)

# Discreet teaser for the tool, bottom of the screen, once per visitor (owner, 2026-12-08), and a link in the home hero.
T['fr'].update(
    teaserLabel='Outil gratuit', teaserTitle="Quel programme d'immigration pour vous&nbsp;?",
    teaserText='Quelques questions, des pistes à explorer tout de suite.', teaserCta='Faire le test', teaserClose='Fermer',
    heroQuiz='Quel programme pour vous ? Faites le test gratuit',
)
T['en'].update(
    teaserLabel='Free tool', teaserTitle='Which immigration program could fit you?',
    teaserText='A few questions, pathways to explore right away.', teaserCta='Take the test', teaserClose='Close',
    heroQuiz='Which program could fit you? Take the free test',
)
