"""Site content: contact details, links and every text, in French and English.

Edit this file, then run `python3 tools/build.py` to regenerate the pages.
"""

EMAIL = 'contact@vpavocat.com'
# Her secure client portal (login page); the questionnaires' last step shows a button to it once this is set.
PORTAL = ''
SITE = 'https://www.ottavilawfirm.com'
PHONE = '+1 579-372-8150'
PHONE_TEL = '+15793728150'
CALENDLY = 'https://calendly.com/vanessa-poughon-avocat/consultation-immigration-canadienne-60-mn'
# Free 15-minute first call (owner, 2026-12-30).
DISCOVERY = 'https://calendly.com/vanessa-poughon-avocat/appel-decouverte-15-mn-gratuit'
CALENDLY_FLASH = 'https://calendly.com/vanessa-poughon-avocat/consultation-flash-20mn-150-taxes'
AUDIT = 'https://a5c6-contact.systeme.io/commande-22ec70a7'
# Gift voucher order page (Canada, valid 3 months): same path for everyone, from the audit page.
GIFT = 'https://a5c6-contact.systeme.io/commande-22ec70a7-5cb49b03'
GUIDE_IMMIGRER = 'https://a5c6-contact.systeme.io/guide-immigrer-canada'
# systeme.io page of the "S'installer au Canada" guide, to come; while empty, its buttons go to the contact page.
INSTALL_GUIDE = 'https://a5c6-contact.systeme.io/sinstaller-au-canada'
CV_FREE = 'https://a5c6-contact.systeme.io/cvcanadien-e5451c58-4a4b1be3'
NEWSLETTER = 'https://a5c6-contact.systeme.io/newsletter'
EBOOK = 'https://a5c6-contact.systeme.io/guidealbertaachat-ee964b16'
INSTA = 'https://www.instagram.com/poughon_immigration'
# Same address as T[...]['address'], split for the structured data.
ADDRESS = dict(street='236 Paint Horse Drive', city='Cochrane', region='AB', postcode='T4C 0X1', country='CA')

PAGES = ['home', 'services', 'guidesPdf', 'ressources', 'cabinet', 'contact']
LEGAL_PAGES = ['cgv', 'privacy']
# Reachable only by a link Me Poughon sends: noindex, not in the nav, the sitemap or robots-allowed paths.
HIDDEN_PAGES = ['form', 'formRP', 'formHV', 'formIEC', 'outil']
# French only: no English version is generated.
FR_ONLY = ['form', 'formRP', 'formHV', 'formIEC', 'outil', 'ebookEmploi']
URL = {
    'fr': {'home': '/', 'services': '/services/', 'guidesPdf': '/guides-pdf/', 'ressources': '/ressources/', 'cabinet': '/cabinet/', 'contact': '/contact/', 'cgv': '/cgv/', 'privacy': '/confidentialite/', 'form': '/formulaire/mobilite-francophone/', 'formRP': '/formulaire/immigration-permanente/', 'formHV': '/formulaire/historique-voyages/', 'formIEC': '/formulaire/pvt-jeunes-professionnels/', 'outil': '/outil/mobilite-francophone/'},
    'en': {'home': '/en/', 'services': '/en/services/', 'guidesPdf': '/en/pdf-guides/', 'ressources': '/en/resources/', 'cabinet': '/en/firm/', 'contact': '/en/contact/', 'cgv': '/en/terms/', 'privacy': '/en/privacy/', 'form': '/en/', 'formRP': '/en/', 'formHV': '/en/', 'formIEC': '/en/', 'outil': '/en/'},
}
T = {
    'fr': dict(
        legalNav={'cgv': 'CGV', 'privacy': 'Confidentialité'}, legalEyebrow='Informations légales',
        nav={'home': 'Accueil', 'services': 'Services', 'guidesPdf': 'Guides PDF', 'ressources': 'Ressources gratuites', 'ebookEmploi': 'Trouver un emploi', 'cabinet': 'Le cabinet', 'contact': 'Contact'},
        homeLabel='Ottavi Law Firm — accueil', navLabel='Principale', langLabel='Langue', cta='Consultation',
        skip='Aller au contenu', footNav='Pied de page', footNavTitle='Navigation', footContact='Nous joindre',
        address='236 Paint Horse Drive<br>Cochrane (Alberta) T4C 0X1',
        legal="Me Vanessa Poughon, avocate au Barreau du Québec · n° de membre 381467&#8209;0 · Non membre du Barreau de l'Alberta.",
        bar="Avocate au Barreau du Québec · Numéro de membre 381467&#8209;0",
        notAlberta="(Non membre du Barreau de l'Alberta)",
        photo='[Photo actuelle du site]', photoLabel='Me Vanessa Poughon, avocate en immigration canadienne',
        audit="Audit Éclair", auditBlurb="Un questionnaire de <strong class=hl>3 minutes</strong>, une analyse personnelle de vos réponses et un <strong class=hl>bilan détaillé sous 24/48 h</strong>.",
        auditSteps=["Réglez votre audit en toute sécurité.", "Répondez au questionnaire personnalisé (3 minutes).", "Me Poughon analyse personnellement votre profil.", "Recevez votre bilan stratégique détaillé sous 24/48 h (points forts, points faibles, programmes ciblés)."],
        auditPrice='49 $', auditUnit='CAD + taxes applicables', auditEuro='', auditCta="Réserver mon audit", giftCta="Offrir l'audit", giftNote='Un bon cadeau valable 3 mois, à offrir par courriel ou à imprimer.', auditCardCta='Obtenir un audit', heroAudit='Audit Éclair · 49 $ CAD',
        auditHook="Immigrer au Canada : connaissez vos options avant de vous lancer.",
        auditPitch="Votre projet d'immigration est <strong class=hl>un investissement</strong>. Mieux vaut savoir <strong class=hl>quelles voies correspondent à votre profil</strong> avant de vous engager.",
        auditStakes=["Avant de dépenser <strong class=hl>des milliers de dollars</strong> inutilement ou de perdre <strong class=hl>des mois précieux</strong>, assurez-vous de prendre la bonne voie.",
                     "Avant d'investir <strong class=hl>temps et argent</strong>, vérifiez que la voie envisagée correspond à votre profil."],
        auditWhyTitle='Pourquoi cet audit est indispensable', auditWhyH2='Pourquoi faire un audit Éclair ?',
        auditWhy=[('timer', "Allez à l'essentiel :", 'repérez les programmes qui ne correspondent pas à votre situation.'),
                  ('money', "Gagnez du temps et de l'argent :", 'concentrez-vous sur les démarches adaptées à votre profil.'),
                  ('search', 'Gagnez en clarté :', 'un avis franc et motivé sur votre situation.')],
        auditBonus="Votre audit est <strong>entièrement crédité</strong> sur votre première consultation stratégique complète.",
        auditDisclaimer="Cet audit constitue une pré-évaluation d'éligibilité indicative sur la base de vos déclarations et ne remplace pas une analyse approfondie de vos documents, réalisée dans le cadre d'un mandat.",
        auditImg="Brochure de l'Audit Éclair d'Ottavi Law Firm ouverte sur un bureau, avec ses quatre étapes",
        howTitle='Un processus simple et sécurisé',
        tagline="Un accompagnement à l'écoute et disponible à chaque étape.",
        bio=["Avocate franco-canadienne, forte de <strong class=hl>neuf années d'expérience</strong> en droit criminel et immigration en France, Me Vanessa Poughon a poursuivi son engagement juridique au Canada en obtenant son admission au <strong class=hl>Barreau du Québec</strong>.", "Aujourd'hui établie en Alberta après avoir vécu <strong class=hl>six ans au Québec</strong>, elle met son expérience au service des personnes et des familles souhaitant concrétiser <strong class=hl>leur projet d'immigration canadienne</strong>.", "À travers son cabinet Ottavi Law Firm, elle offre un accompagnement juridique <strong class=hl>stratégique, rigoureux et humain</strong> dans le droit de l'immigration canadienne.", "Ses domaines de prédilection sont les programmes d'immigration fédéraux et provinciaux, notamment <strong class=hl>l'Entrée express</strong> et <strong class=hl>la Mobilité francophone</strong>.", "L'accompagnement juridique dans votre projet d'immigration au Canada, d'un océan à l'autre."],
        phoneLabel='Téléphone', mailLabel='Courriel',
        consult='Consultation stratégique 1&nbsp;h', heroConsult='Consultation stratégique',
        consultBlurb="Avec Vanessa Poughon. Un rendez-vous pour <strong class=hl>faire le point</strong>, <strong class=hl>comprendre vos options</strong> et <strong class=hl>choisir la bonne stratégie</strong>. La préparation et le suivi de votre dossier relèvent du mandat complet.",
        consultPrice='260 $', taxes='CAD + tx',
        flash='Consultation Flash 20 min', flashPrice='150 $',
        mandate='Mandat complet', mandatePrice='Sur devis', mandateCta='Nous contacter',
        mandateBlurb="Nous prenons en charge <strong class=hl>la stratégie</strong> de votre projet d'immigration au Canada et <strong class=hl>la préparation de votre dossier</strong>, de la façon la plus complète et la plus rigoureuse possible. Avant le dépôt, nous vérifions que votre dossier est complet et conforme aux exigences d'IRCC. La décision finale appartient à IRCC.",
        flashBlurb="Avec Vanessa Poughon. Cette consultation express est idéale si vous avez des <strong class=hl>questions précises</strong> sur votre éligibilité, le choix d'un programme ou un doute stratégique sur vos démarches auprès d'IRCC.", consultCta='Réserver sur Calendly', withV='Avec Vanessa Poughon',
        ebook='Ebook : Immigrer en Alberta en 2026', ebookPrice='19,99 $', ebookCta="Acheter l'ebook", ebookValue='Valeur totale : 39 $',
        ebookSub='Guide express pour les francophones', ebookCover="Couverture de l'ebook « Guide express : immigrer en Alberta en 2026 »",
        ebookBlurb="Ce guide pratique vous offre un aperçu des programmes actuels dédiés à l'immigration en Alberta pour les francophones.",
        ebookPitch="Vous souhaitez immigrer en Alberta et sécuriser votre projet d'avenir ? Ne gaspillez plus des heures à chercher des informations dispersées ou obsolètes. Ce guide pratique vous offre un aperçu des programmes actuels dédiés à l'immigration en Alberta pour les francophones. Découvrez les critères d'éligibilité de chaque programme et les étapes pour structurer votre démarche en toute confiance.",
        ebookListTitle='Ce que vous allez découvrir dans ce guide',
        ebookPoints=["Programme pilote d'immigration dans les communautés rurales (PPICR 2026)", "Les critères d'éligibilité et exigences linguistiques", "Des ressources indispensables pour vos procédures d'immigration", "Comment obtenir la résidence temporaire et permanente", "Un modèle de CV canadien", "Accès instantané au format PDF téléchargeable"],
        ebookBonus="<strong>En cadeau :</strong> 20 $ CAD de réduction sur votre consultation individuelle de stratégie d'immigration. Vous recevrez votre code de réduction par courriel.",
        guide='Guide «&nbsp;Immigrer au Canada&nbsp;» (édition 2026-2027)',
        guidePrice='19 $ CAD + taxes', guideNote='Paiement sécurisé sur la page suivante. Téléchargement du PDF juste après l’achat.',
        guidePoints=["Les 5 principales voies d'immigration", "Le fonctionnement d'Entrée express", "Les 5 erreurs qui coûtent cher aux candidats", "Les documents à réunir pour Entrée express depuis la France", "Une fois arrivé : vos 5 premières démarches, province par province"],
        appTitle="CanImmiKit : l'appli pour suivre votre projet d'immigration",
        appPoints=["Un chercheur de code CNP pour trouver le code de votre métier", "Les rondes d'invitations Entrée express et les délais de traitement d'IRCC", "Des questions pour vous exercer au test de citoyenneté et au test des valeurs du Québec", "Une appli bilingue, en français et en anglais"],
        appAndroid="Télécharger sur Android", appIos="Télécharger sur iPhone", appThumb="Appli mobile",
        installGuide="Guide «&nbsp;S'installer au Canada&nbsp;» : les 5 premières démarches",
        installPoints=["Les 5 premières démarches, dans le bon ordre", "L'essentiel en 2 pages : téléphone, NAS, banque, carte santé, permis de conduire"],
        guideCta='Obtenir le guide', free='Gratuit', cv='Modèle de CV au format canadien', cvCta='Recevoir le modèle',
        eyebrow='Me Poughon, avocate en immigration', h1='Immigration <span>canadienne</span>',
        mailMe='Contactez-moi par courriel', facts='Coordonnées professionnelles',
        nlBlurb='Abonnez-vous à notre newsletter pour vous tenir informé des derniers changements en immigration canadienne.',
        subscribe="S'abonner", barLabel='Barreau', addrLabel='Adresse', specialty='Immigration canadienne',
        titles={'guidesPdf': "Guides PDF sur l'immigration au Canada", 'cgv': 'Conditions générales de vente', 'privacy': 'Politique de confidentialité', 'home': 'Avocate immigration Canada — Ottavi Law Firm', 'services': 'Consultation en immigration canadienne', 'ressources': 'Guide immigrer au Canada et CV canadien', 'cabinet': 'Vanessa Poughon, avocate en immigration', 'contact': 'Contacter une avocate en immigration'},
        descs={
            'guidesPdf': "Guides PDF écrits par une avocate en immigration : immigrer au Canada, emploi depuis l'Europe, immigrer en Alberta. Paiement sécurisé, PDF immédiat.",
            'home': "Avocate en immigration canadienne, membre du Barreau du Québec. Questionnaire gratuit et consultation stratégique à distance, partout au Canada.",
            'services': "Consultation stratégique, consultation Flash, mandat complet et ebook Alberta : l'accompagnement en immigration canadienne qu'il vous faut.",
            'ressources': "Guide « Immigrer au Canada » 2026-2027 : voies d'immigration, Entrée express, documents depuis la France. Et un modèle de CV canadien gratuit.",
            'cabinet': "Me Vanessa Poughon, avocate au Barreau du Québec, 9 ans d'expérience : programmes fédéraux et provinciaux, Entrée express, Mobilité francophone.",
            'contact': "Écrivez à Me Vanessa Poughon ou réservez une consultation en immigration canadienne, à distance, où que vous soyez dans le monde.",
            'cgv': "Conditions générales de vente d'Ottavi Law Firm pour les achats en ligne : audits, consultations et ebook.",
            'privacy': "Politique de confidentialité d'Ottavi Law Firm : renseignements recueillis, utilisation, conservation et vos droits.",
        },
    ),
    'en': dict(
        legalNav={'cgv': 'Terms of sale', 'privacy': 'Privacy'}, legalEyebrow='Legal',
        nav={'home': 'Home', 'services': 'Services', 'guidesPdf': 'PDF guides', 'ressources': 'Free resources', 'cabinet': 'The firm', 'contact': 'Contact'},
        homeLabel='Ottavi Law Firm — home', navLabel='Main', langLabel='Language', cta='Consultation',
        skip='Skip to content', footNav='Footer', footNavTitle='Navigate', footContact='Contact',
        address='236 Paint Horse Drive<br>Cochrane, AB T4C 0X1',
        legal='Vanessa Poughon, lawyer, member of the Barreau du Québec · no. 381467&#8209;0 · Not a member of the Law Society of Alberta.',
        bar='Member of the Barreau du Québec · Member no. 381467&#8209;0',
        notAlberta='(Not a member of the Law Society of Alberta)',
        photo='[Current site photo]', photoLabel='Vanessa Poughon, Canadian immigration lawyer',
        audit='Express Audit', auditBlurb='A <strong class=hl>3-minute questionnaire</strong>, a personal analysis of your answers and a <strong class=hl>detailed report within 24-48 hours</strong>.',
        auditSteps=['Pay for your audit securely.', 'Answer the personalized questionnaire (3 minutes).', 'Me Poughon personally analyzes your profile.', 'Receive your detailed strategic report within 24-48 hours (strengths, weaknesses, programs to target).'],
        auditPrice='$49', auditUnit='CAD + applicable taxes', auditEuro='', auditCta='Book my audit', giftCta='Give the audit', giftNote='A gift voucher valid for 3 months, to send by email or print.', auditCardCta='Get an audit', heroAudit='Express audit · CAD $49',
        auditHook='Immigrating to Canada: know your options before you start.',
        auditPitch="Your immigration project is <strong class=hl>an investment</strong>. It is best to know <strong class=hl>which pathways fit your profile</strong> before you commit.",
        auditStakes=['Before spending <strong class=hl>thousands of dollars</strong> for nothing or losing <strong class=hl>precious months</strong>, make sure you are on the right path.',
                     'Before investing <strong class=hl>time and money</strong>, check that the path you have in mind fits your profile.'],
        auditWhyTitle='Why this audit is essential', auditWhyH2='Why take an Express Audit?',
        auditWhy=[('timer', 'Focus on what matters:', 'spot the programs that do not fit your situation.'),
                  ('money', 'Save time and money:', 'focus on the options suited to your profile.'),
                  ('search', 'Gain clarity:', 'a frank, reasoned opinion on your situation.')],
        auditBonus='Your audit is <strong>fully credited</strong> toward your first full strategy consultation.',
        auditDisclaimer='This audit is an indicative pre-assessment of eligibility based on your own statements. It does not replace an in-depth review of your documents, carried out under a mandate.',
        auditImg='Ottavi Law Firm Express Audit brochure open on a desk, showing its four steps',
        howTitle='A simple, secure process',
        tagline='Human, attentive support, available at every step.',
        bio=['A French-Canadian lawyer with <strong class=hl>nine years of experience</strong> in criminal and immigration law in France, Vanessa Poughon continued her legal career in Canada by being admitted to the Barreau du Québec.', 'Now based in Alberta after living <strong class=hl>six years in Québec</strong>, she helps individuals and families make their Canadian immigration plans a reality.', 'Through her firm Ottavi Law Firm, she offers <strong class=hl>strategic, rigorous and human</strong> legal support in Canadian immigration law.', 'Her areas of focus are federal and provincial immigration programs, including <strong class=hl>Express Entry</strong> and <strong class=hl>Francophone Mobility</strong>.', 'Legal support for your immigration project in Canada, from coast to coast.'],
        phoneLabel='Phone', mailLabel='Email',
        consult='1-hour strategy consultation', heroConsult='Strategy consultation',
        consultBlurb='With Vanessa Poughon. A meeting to <strong class=hl>take stock</strong>, <strong class=hl>understand your options</strong> and <strong class=hl>choose the right strategy</strong>. Preparing and following your application is part of the full mandate.',
        consultPrice='$260', taxes='CAD + tax',
        flash='20-minute flash consultation', flashPrice='$150',
        mandate='Full mandate', mandatePrice='On quote', mandateCta='Contact us',
        mandateBlurb="We handle <strong class=hl>the strategy</strong> of your immigration project to Canada and <strong class=hl>the preparation of your application</strong>, as completely and rigorously as possible. Before it is submitted, we check that your application is complete and meets IRCC's requirements. The final decision rests with IRCC.",
        flashBlurb='With Vanessa Poughon. This express consultation is ideal if you have <strong class=hl>specific questions</strong> about your eligibility, the choice of a program, or a strategic doubt about your applications with IRCC.', consultCta='Book on Calendly', withV='With Vanessa Poughon',
        ebook='Ebook: Immigrating to Alberta in 2026', ebookPrice='$19.99', ebookCta='Buy the ebook', ebookValue='Total value: $39',
        ebookSub='Express guide for French speakers (in French)', ebookCover='Cover of the ebook “Guide express : immigrer en Alberta en 2026”',
        ebookBlurb='This practical guide gives you an overview of the current immigration programs in Alberta for French speakers.',
        ebookPitch='Want to immigrate to Alberta and secure your future? Stop wasting hours looking for scattered or outdated information. This practical guide gives you an overview of the current immigration programs in Alberta for French speakers. Discover the eligibility criteria of each program and the steps to plan your application with confidence.',
        ebookListTitle="What you'll find in this guide",
        ebookPoints=['Rural Community Immigration Pilot (RCIP 2026)', 'Eligibility criteria and language requirements', 'Essential resources for your immigration procedures', 'How to obtain temporary and permanent residence', 'A Canadian CV template', 'Instant access as a downloadable PDF'],
        ebookBonus='<strong>Bonus:</strong> CAD $20 off your individual immigration strategy consultation. You will receive your discount code by email.',
        guide='“Immigrating to Canada” guide (2026-2027 edition, in French)',
        guidePrice='CAD $19 + taxes', guideNote='Secure payment on the next page. Download the PDF right after your purchase.',
        guidePoints=['The 5 main immigration pathways', 'How Express Entry works', 'The 5 costliest mistakes applicants make', 'Documents to gather for Express Entry from France', 'Once you land: your first 5 steps, province by province (in French)'],
        appTitle='CanImmiKit: the app to follow your immigration project',
        appPoints=['An NOC code finder to identify the code for your occupation', 'Express Entry draws and IRCC processing times', 'Practice questions for the citizenship test and the Quebec values test', 'A bilingual app, in French and English'],
        appAndroid='Get it on Android', appIos='Get it on iPhone', appThumb='Mobile app',
        installGuide='“Settling in Canada” guide: the first 5 steps (in French)',
        installPoints=['The first 5 steps, in the right order', 'The essentials in 2 pages: phone, SIN, banking, health card, driver’s licence'],
        guideCta='Get the guide', free='Free', cv='Canadian-format CV template', cvCta='Get the template',
        eyebrow='Me Poughon, immigration lawyer', h1='Canadian <span>immigration</span>',
        mailMe='Contact me by email', facts='Professional details',
        nlBlurb='Subscribe to our newsletter to stay informed about the latest changes in Canadian immigration.',
        subscribe='Subscribe', barLabel='Bar', addrLabel='Address', specialty='Canadian immigration',
        titles={'guidesPdf': 'PDF guides on immigrating to Canada', 'cgv': 'Terms of sale', 'privacy': 'Privacy policy', 'home': 'Canadian Immigration Lawyer — Ottavi Law Firm', 'services': 'Canadian immigration consultation', 'ressources': 'Immigrate to Canada guide and CV template', 'cabinet': 'Vanessa Poughon, Canadian immigration lawyer', 'contact': 'Contact an immigration lawyer'},
        descs={
            'guidesPdf': 'PDF guides written by an immigration lawyer: immigrating to Canada, finding a job from Europe, immigrating to Alberta. Secure payment, instant PDF.',
            'home': 'Canadian immigration lawyer, member of the Barreau du Québec. Free quiz and remote strategy consultations, anywhere in Canada.',
            'services': 'Strategy consultation, Flash consultation, full mandate and Alberta ebook: the Canadian immigration support that fits your situation.',
            'ressources': '“Immigrating to Canada” guide 2026-2027 (in French): immigration pathways, Express Entry, documents from France. Plus a free Canadian CV template.',
            'cabinet': 'Vanessa Poughon, member of the Barreau du Québec, 9 years of experience: federal and provincial programs, Express Entry, Francophone Mobility.',
            'contact': 'Write to Vanessa Poughon or book a Canadian immigration consultation, remotely, wherever you are in the world.',
            'cgv': 'Terms of sale of Ottavi Law Firm for online purchases: audits, consultations and ebook.',
            'privacy': 'Privacy policy of Ottavi Law Firm: what information is collected, how it is used and kept, and your rights.',
        },
    ),
}

# Texts added with the Ivoire redesign.
T['fr'].update(
    heroTitle="L'humain au cœur<br><em>de votre projet d'immigration.</em>",
    heroPrimary='Réserver une consultation', heroSecondary="Faire l'Audit Éclair · 49 $", pillConsult='Consultation', pillAudit='Audit · 49 $', pillTool='Test gratuit',
    trust=["Membre du Barreau du Québec · n°&nbsp;381467&#8209;0", "Accompagnement à distance, où que vous soyez dans le monde"],
    chooseEyebrow='Services', chooseTitle='Par où commencer&nbsp;?',
    chooseLead="Choisissez l'accompagnement qui correspond à votre situation.",
    needs={'audit': "Votre profil convient-il au&nbsp;Canada&nbsp;?", 'flash': "Vous avez une question précise&nbsp;?",
           'consult': "Quelle stratégie pour votre projet&nbsp;?", 'mandate': "Vous voulez être accompagné de A&nbsp;à&nbsp;Z, ou en&nbsp;partie&nbsp;?"},
    seeAll='Voir le détail des services',
    aboutEyebrow='Votre avocate', aboutCta='Découvrir le cabinet',
    ebookEyebrow='Ebook', ebookMore="Découvrir l'ebook",
    resEyebrow='Ressources', resTitle='Préparez votre projet',
    resLead='Des documents et des outils pour bien démarrer.',
    finalTitle='Votre projet mérite une stratégie solide.',
    finalLead="Réservez un rendez-vous avec Me Poughon ou écrivez-nous : nous vous répondons rapidement.",
    servicesLead="De la première vérification à la prise en charge complète : choisissez le niveau d'accompagnement dont vous avez besoin.",
    guidesPdfTitle='Guides PDF pour préparer votre projet', guidesPdfLead='Des guides pratiques écrits par une avocate en immigration. Paiement sécurisé, PDF téléchargé juste après l’achat.',
    guidesPdfFree='Vous cherchez du gratuit ? Retrouvez le modèle de CV, l’outil « Quel programme » et les guides pratiques dans les',
    guidesPdfFreeLink='ressources gratuites', guidesPdfFreeEnd='.',
    jobBlurb="Un guide pratique pour préparer votre recherche d’emploi au Canada depuis l’Europe : autorisation de travail, code CNP, CV et LinkedIn canadiens, entrevue.",
    jobPrice='29 $ CAD jusqu’au 31 décembre 2026, puis 39 $ CAD', jobCta='Découvrir le guide',
    servicesGuides='Retrouvez l’ebook Alberta et tous nos guides PDF sur une page dédiée.', servicesGuidesCta='Voir les guides PDF',
    resToGuides='Vous cherchez un guide plus complet ?', resToGuidesCta='Découvrir nos guides PDF',
    servicesTitle='Nos services en immigration canadienne', resourcesTitle='Ressources pour les nouveaux arrivants au Canada', contactTitle='Contacter votre avocate en immigration',
    jump='Aller à', mandateMore='Sur devis, selon votre dossier.',
    menu='Menu', close='Fermer', mobileBook='Consultation', mobileAudit='Questionnaire',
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
    resourcesLead='Des ressources pour préparer votre projet en toute confiance.',
    per='', priceFrom='',
)
T['en'].update(
    heroTitle='People at the heart<br><em>of your immigration project.</em>',
    heroPrimary='Book a consultation', heroSecondary='Take the Express Audit · $49', pillConsult='Consultation', pillAudit='Audit · $49', pillTool='Free test',
    trust=['Member of the Barreau du Québec · no.&nbsp;381467&#8209;0', 'Remote support, wherever you are in the world'],
    chooseEyebrow='Services', chooseTitle='Where to start?',
    chooseLead='Pick the support that fits your situation.',
    needs={'audit': "Does your profile fit Canada?", 'flash': 'Got a specific question?',
           'consult': 'What strategy for your project?', 'mandate': 'Support from start to finish, or just part of it?'},
    seeAll='See all services in detail',
    aboutEyebrow='Your lawyer', aboutCta='About the firm',
    ebookEyebrow='Ebook', ebookMore='Discover the ebook',
    resEyebrow='Resources', resTitle='Prepare your project',
    resLead='Documents and tools to get started.',
    finalTitle='Your project deserves a solid strategy.',
    finalLead='Book an appointment with Vanessa Poughon or write to us: we reply quickly.',
    servicesLead='From a first check to full support: choose the level of help you need.',
    guidesPdfTitle='PDF guides to prepare your project', guidesPdfLead='Practical guides written by an immigration lawyer. Secure payment, PDF download right after your purchase.',
    guidesPdfFree='Looking for something free? Find the CV template, the “Which program?” tool and the practical guides in the',
    guidesPdfFreeLink='free resources', guidesPdfFreeEnd='.',
    servicesGuides='Find the Alberta ebook and all our PDF guides on a dedicated page.', servicesGuidesCta='See the PDF guides',
    resToGuides='Looking for a more complete guide?', resToGuidesCta='Discover our PDF guides',
    servicesTitle='Our Canadian immigration services', resourcesTitle='Resources for newcomers to Canada', contactTitle='Contact your immigration lawyer',
    jump='Jump to', mandateMore='On quote, depending on your file.',
    menu='Menu', close='Close', mobileBook='Consultation', mobileAudit='Free quiz',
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
    resourcesLead='Resources to prepare your project with confidence.',
    per='', priceFrom='',
)

# Free resources: visitors continue on her systeme.io pages.
T['fr'].update(
    resNote='Indiquez votre courriel sur la page suivante pour recevoir le document.',
    resPrivacy='Politique de confidentialité',
)
T['en'].update(
    resNote='Enter your email on the next page to receive the document.',
    resPrivacy='Privacy policy',
)

# Intake form page (/formulaire/mobilite-francophone/, French only for now): the questions are in assets/formulaire/form-def.js.
T['fr'].update(
    formEyebrow='Questionnaire client', formTitle="Votre questionnaire",
    formLead="Répondez à votre rythme : vos réponses s'enregistrent sur votre appareil et ne sont envoyées nulle part. À la fin, vous créez un PDF et vous le déposez sur votre portail sécurisé.",
    formNoscript="Ce questionnaire a besoin de JavaScript. Activez-le dans votre navigateur, ou écrivez-nous à",
)
T['fr']['titles']['form'] = 'Questionnaire client'
T['fr']['descs']['form'] = "Questionnaire client d'Ottavi Law Firm : vos réponses restent sur votre appareil."
T['en'].update(
    formEyebrow='Client questionnaire', formTitle='Your questionnaire',
    formLead='Answer at your own pace: your answers are saved on your device and sent nowhere. At the end, you create a PDF and upload it to your secure portal.',
    formNoscript='This questionnaire needs JavaScript. Turn it on in your browser, or write to us at',
)
# Permanent residence questionnaire (/formulaire/immigration-permanente/): same page, questions in assets/formulaire/form-def-rp.js.
T['fr']['titles']['formRP'] = T['fr']['titles']['form']
T['fr']['descs']['formRP'] = T['fr']['descs']['form']
T['en']['titles']['form'] = 'Client questionnaire'
T['en']['descs']['form'] = 'Ottavi Law Firm client questionnaire: your answers stay on your device.'
T['en']['titles']['formRP'] = T['en']['titles']['form']
T['en']['descs']['formRP'] = T['en']['descs']['form']
# Travel and address history questionnaire (/formulaire/historique-voyages/): same page, questions in assets/formulaire/form-def-hv.js.
T['fr']['titles']['formHV'] = T['fr']['titles']['form']
T['fr']['descs']['formHV'] = T['fr']['descs']['form']
T['en']['titles']['formHV'] = T['en']['titles']['form']
T['en']['descs']['formHV'] = T['en']['descs']['form']
# Working Holiday / Young Professionals questionnaire (/formulaire/pvt-jeunes-professionnels/): same page, questions in assets/formulaire/form-def-iec.js.
T['fr']['titles']['formIEC'] = T['fr']['titles']['form']
T['fr']['descs']['formIEC'] = T['fr']['descs']['form']
T['en']['titles']['formIEC'] = T['en']['titles']['form']
T['en']['descs']['formIEC'] = T['en']['descs']['form']

# Private tool page (/outil/mobilite-francophone/), French only: Me Poughon turns a client's questionnaire PDF into the filled IMM 5710 (in Canada) or IMM 1295 (outside Canada).
T['fr']['titles']['outil'] = 'Mobilité francophone : IMM 5710 ou IMM 1295'
T['fr']['descs']['outil'] = 'Outil interne : remplir le formulaire IMM 5710 ou IMM 1295 à partir du questionnaire d’un client.'
T['fr'].update(
    outilEyebrow='Outil interne', outilTitle='Mobilité francophone : IMM 5710 ou IMM 1295',
    outilLead="Déposez le PDF du questionnaire envoyé par le client : le formulaire d’IRCC est rempli dans votre navigateur : IMM 5710 si le client est au Canada, IMM 1295 s’il est à l’extérieur. Rien n'est envoyé sur Internet.",
)

# Under the audit buttons, FAQ and short bio on the services page (owner's list, 2026-11-26).
T['fr'].update(
    auditAfter=["<strong>Délai :</strong> votre bilan sous 24 à 48 h après réception du questionnaire complété (un peu plus en cas d'affluence, mais c'est rare).",
                "<strong>Remboursement :</strong> aucun, sauf si votre bilan ne vous est jamais envoyé.",
                "<strong>Ensuite :</strong> après le paiement, vous recevez un questionnaire à remplir, puis votre bilan par courriel."],
    shortBioTitle='Réalisé par',
    shortBio="Me Poughon, avocate en immigration.",
    shortBioCta='Découvrir le cabinet',
    faqEyebrow='FAQ', faqTitle="Questions fréquentes sur l'Audit Éclair",
    faq=[
        ("Qu'est-ce que l'Audit Éclair ?", "<p>C'est une analyse rapide de votre situation, faite par Me Poughon, avocate en immigration canadienne : vous recevez un bilan écrit qui fait le point sur les options possibles pour votre projet.</p>"),
        ("Quel est le délai pour recevoir mon bilan ?", "<p>24 à 48 h après réception du questionnaire complété. En cas d'affluence, le délai peut être un peu plus long, mais c'est rare.</p>"),
        ("Puis-je être remboursé(e) ?", "<p>Pas de remboursement, sauf si l'audit n'est jamais envoyé.</p>"),
        ("Est-ce un avis juridique ?", "<p>Le bilan est une première analyse personnalisée, préparée par Me Poughon à partir de vos seules déclarations, sans examen de vos documents. Pour un avis juridique complet sur votre dossier, il faut un mandat.</p>"),
        ("Je vis en France / hors du Canada : puis-je faire l'audit ?", "<p>Oui, l'audit se fait entièrement en ligne, quel que soit votre pays de résidence.</p>"),
        ("Mes documents et informations sont-ils confidentiels ?", "<p>Oui, les informations que vous transmettez sont traitées de façon confidentielle et ne servent qu'à préparer votre bilan.</p>"),
        ("Puis-je choisir la consultation directement, sans audit ?", f'<p>Oui, vous pouvez <a href="{CALENDLY}" rel="noopener">réserver une consultation de 60 minutes</a>.</p>'),
        ("La consultation suffit-elle pour faire mon dossier seul(e) ?", "<p>Elle vous donne le diagnostic, la stratégie et les points de vigilance. La préparation du dossier, la vérification de vos documents et le suivi font partie du mandat. Le montant de la consultation est crédité sur nos honoraires si vous nous confiez votre dossier.</p>"),
        ("Garantissez-vous un résultat ?", "<p>Non. Personne ne peut garantir l'issue d'une demande d'immigration : la décision revient toujours à IRCC. Mon rôle est de vous aider à choisir la bonne voie et à présenter un dossier solide.</p>"),
    ],
)
T['en'].update(
    auditAfter=["<strong>Timeframe:</strong> your report within 24 to 48 hours of receiving your completed questionnaire (slightly longer when it is busy, but that is rare).",
                "<strong>Refunds:</strong> none, unless your report is never sent to you.",
                "<strong>Next:</strong> after payment, you receive a questionnaire to fill in, then your report by email."],
    shortBioTitle='Prepared by',
    shortBio="Vanessa Poughon, immigration lawyer.",
    shortBioCta='About the firm',
    faqEyebrow='FAQ', faqTitle='Express Audit: frequently asked questions',
    faq=[
        ("What is the Express Audit?", "<p>A quick review of your situation by Me Poughon, a Canadian immigration lawyer: you receive a written report that sets out the possible options for your project.</p>"),
        ("How long until I get my report?", "<p>24 to 48 hours after we receive your completed questionnaire. When it is busy, it can take slightly longer, but that is rare.</p>"),
        ("Can I get a refund?", "<p>No refund, unless the audit is never sent.</p>"),
        ("Is this legal advice?", "<p>The report is a first personalized analysis, prepared by Me Poughon from your own statements only, without reviewing your documents. For full legal advice on your file, you need a mandate.</p>"),
        ("I live in France / outside Canada: can I take the audit?", "<p>Yes, the audit is done entirely online, whatever your country of residence.</p>"),
        ("Are my documents and information confidential?", "<p>Yes, the information you send is treated confidentially and is used only to prepare your report.</p>"),
        ("Can I book a consultation directly, without the audit?", f'<p>Yes, you can <a href="{CALENDLY}" rel="noopener">book a 60-minute consultation</a>.</p>'),
        ("Is the consultation enough to prepare my application myself?", "<p>It gives you the diagnosis, the strategy and the points to watch. Preparing the application, checking your documents and follow-up are part of the mandate. The consultation fee is credited toward our fees if you entrust us with your file.</p>"),
        ("Do you guarantee a result?", "<p>No. No one can guarantee the outcome of an immigration application: the decision always rests with IRCC. My role is to help you choose the right path and present a strong application.</p>"),
    ],
)

# Dedicated worker audit page (/audit-eclair-travailleur/, owner 2026-11-30): built from the audit texts above; the texts
# below are new (to be reread by Me Poughon, see FOLLOW-UP.md). Not in the main nav (DECISIONS.md).
OFFER_PAGES = ['auditWorker']
URL['fr']['auditWorker'] = '/audit-eclair-travailleur/'
URL['en']['auditWorker'] = '/en/express-audit-worker/'
T['fr']['titles']['auditWorker'] = "Audit Éclair immigration : bilan de profil"
T['fr']['descs']['auditWorker'] = ("Audit Éclair, 49 $ CAD : une avocate du Barreau du Québec analyse votre profil et envoie "
                                   "un bilan écrit sous 24/48 h, avec les programmes à cibler.")
T['en']['titles']['auditWorker'] = 'Express Audit: immigration profile review'
T['en']['descs']['auditWorker'] = ('Express Audit, CAD $49: a member of the Barreau du Québec reviews your profile and sends '
                                   'a written report in 24-48 hours, with the programs to target.')
T['fr'].update(
    awMore="Tout savoir sur l'Audit Éclair",
    awForEyebrow='Pour qui', awForTitle="À qui s'adresse cet audit ?",
    awFor=[('globe', "Par où commencer&nbsp;?", ''),
           ('pin', "Et l'immigration dans la province qui vous intéresse&nbsp;?", ''),
           ('search', "Votre profil a-t-il une chance&nbsp;?", ''),
           ],
    awForLead="Cet audit répond à vos premières questions.",
    awGetEyebrow='Votre bilan', awGetTitle='Ce que contient votre bilan',
    awGetLead="Un bilan écrit, rédigé personnellement par Me Poughon à partir de vos réponses au questionnaire, et envoyé par courriel.",
    awGet=[('Vos points forts', "les éléments de votre profil qui jouent en votre faveur."),
           ('Vos points faibles', "les éléments qui peuvent freiner votre projet."),
           ('Les programmes à cibler', "les voies d'immigration qui semblent correspondre à votre situation, et celles qui ne lui correspondent pas.")],
    awHowEyebrow='En 4 étapes', awWhyEyebrow='Pourquoi',
    awAfterTitle='Et après votre audit ?',
    awAfter="Votre bilan en main, vous décidez de la suite&nbsp;: réserver une consultation stratégique pour choisir la voie à suivre, ou nous confier directement votre dossier.",
    awFinalTitle="Faites le point sur votre profil avant d'investir.",
    awFinalLead="49 $ CAD + taxes applicables, crédités sur votre consultation stratégique si vous poursuivez avec nous.",
)
T['en'].update(
    awMore='Everything about the Express Audit',
    awForEyebrow="Who it's for", awForTitle='Who is this audit for?',
    awFor=[('globe', 'Where do I start?', ''),
           ('pin', 'What about immigration in the province you have in mind?', ''),
           ('search', 'Does your profile have a chance?', ''),
           ],
    awForLead="This audit answers your first questions.",
    awGetEyebrow='Your report', awGetTitle='What your report covers',
    awGetLead='A written report, personally prepared by Vanessa Poughon from your answers to the questionnaire, and sent by email.',
    awGet=[('Your strengths', 'the parts of your profile that work in your favour.'),
           ('Your weaknesses', 'the parts that may hold your project back.'),
           ('The programs to target', 'the immigration pathways that seem to fit your situation, and those that do not.')],
    awHowEyebrow='In 4 steps', awWhyEyebrow='Why',
    awAfterTitle='What happens after your audit?',
    awAfter='With your report in hand, you decide what comes next: book a strategy consultation to choose the route to follow, or entrust us directly with your application.',
    awFinalTitle='Take stock of your profile before you invest.',
    awFinalLead='CAD $49 + applicable taxes, credited toward your strategy consultation if you continue with us.',
)

# Ethics review (2026-12-03): fees note (Code de déontologie des avocats, art. 146-150) and a site-wide disclaimer.
T['fr'].update(
    feesShort='Honoraires en dollars canadiens (CAD), taxes en sus.', bookShort='Réserver', startBadge='Idéal pour débuter', feesLink='Détails dans nos conditions générales de vente.',
    feesTitle='À savoir sur nos honoraires',
    feesNote=["Les prix affichés sont nos honoraires, en dollars canadiens, taxes applicables en sus.",
              "Ils ne comprennent pas les frais gouvernementaux exigés par IRCC (frais de traitement, données biométriques, droit de résidence permanente…) ni les autres débours (traductions, tests de langue, évaluation des diplômes…), que vous payez directement.",
              "Selon votre situation, d'autres services, comme une consultation stratégique ou un mandat complet, peuvent être nécessaires. Ils ne sont pas compris dans le prix d'un audit ou d'une consultation et sont facturés séparément."],
    disclaimer="Le contenu de ce site est de l'information générale et ne constitue pas un avis juridique. Un avis juridique suppose l'analyse de votre situation dans le cadre d'une consultation ou d'un mandat.",
)
T['en'].update(
    feesShort='Fees in Canadian dollars (CAD), plus taxes.', bookShort='Book', startBadge='Ideal to start', feesLink='Details in our terms of sale.',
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
T['fr']['descs']['quiz'] = ("Outil gratuit : quelques questions pour voir quels programmes d'immigration explorer "
                            "(Entrée express, Mobilité francophone, PVT…). Vos réponses restent dans votre navigateur.")
T['en']['titles']['quiz'] = 'Which immigration program could fit you?'
T['en']['descs']['quiz'] = ('Free tool: a few questions to see which Canadian immigration programs to explore '
                            '(Express Entry, Francophone Mobility, working holiday…). Answers stay in your browser.')
T['fr'].update(
    quizEyebrow='Outil gratuit', quizCrumb='Quel programme ?',
    quizTitle="Quel programme d'immigration pour vous&nbsp;?",
    quizLead="Répondez à quelques questions courtes : vous obtenez tout de suite une liste de programmes canadiens à explorer, selon votre situation.",
    quizNoscript="Cet outil a besoin de JavaScript. Activez-le dans votre navigateur, ou réservez une consultation.",
    quizCard="Quel programme d'immigration pour vous&nbsp;?", quizThumb='Quel programme ?', quizThumbSub='Outil gratuit',
    quizPoints=["Quelques questions courtes, environ 3 minutes", "Des pistes à explorer, affichées tout de suite", "Vos réponses restent dans votre navigateur : rien n'est envoyé automatiquement"],
    quizCta="Commencer l'outil",
    toolKind='Outil interactif', toolCtaSub='Gratuit · environ 3 minutes', toolMockBar='Quel programme ?', toolMockQ='Quel est votre projet ?', toolMockO1='Travailler au Canada', toolMockO2='Étudier au Canada', toolMockO3="S'installer en famille", toolMockRes='3 pistes à explorer',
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
    toolKind='Interactive tool', toolCtaSub='Free · about 3 minutes', toolMockBar='Which program?', toolMockQ='What is your project?', toolMockO1='Work in Canada', toolMockO2='Study in Canada', toolMockO3='Settle with family', toolMockRes='3 pathways to explore',
    freeBadge='100% free',
)

# Discreet teaser for the tool, bottom of the screen, once per visitor (owner, 2026-12-08), and a link in the home hero.
T['fr'].update(
    appTeaserLabel='Appli gratuite', appTeaserBadge='Appli gratuite', appTeaserTitle="CanImmiKit : l'appli de votre projet d'immigration",
    appTeaserText="Tirages Entrée express, délais d'IRCC, TCF et TEF, examen de citoyenneté.", appTeaserCta="Découvrir l'appli",
    teaserLabel='Outil gratuit', teaserTitle="Quel programme d'immigration pour vous&nbsp;?",
    teaserText='Quelques questions, des pistes à explorer tout de suite.', teaserCta='Faire le test', teaserClose='Fermer',
    heroQuiz='Quel programme pour vous ? Faites le test gratuit',
)
T['en'].update(
    appTeaserLabel='Free app', appTeaserBadge='Free app', appTeaserTitle='CanImmiKit: the app for your immigration project',
    appTeaserText='Express Entry draws, IRCC processing times, TCF and TEF practice, citizenship test.', appTeaserCta='Discover the app',
    teaserLabel='Free tool', teaserTitle='Which immigration program could fit you?',
    teaserText='A few questions, pathways to explore right away.', teaserCta='Take the test', teaserClose='Close',
    heroQuiz='Which program could fit you? Take the free test',
)


# Ebook sales page (/guide-emploi-canada/, owner 2026-12-10), French only. EBOOK_EMPLOI is the systeme.io order link (the Stripe link buy.stripe.com/14A00kciedSDeWzfxZ2ZO0g is no longer used by the site):
# empty until it exists (the buttons then lead to the contact page). Price: 19 $ CAD until 2026-12-31, 27 $ CAD from 2027-01-01.
EBOOK_EMPLOI = 'https://a5c6-contact.systeme.io/commande-22ec70a7-9816d2e8'
OFFER_PAGES.append('ebookEmploi')
URL['fr']['ebookEmploi'] = '/guide-emploi-canada/'
URL['en']['ebookEmploi'] = '/en/'
T['fr']['titles']['ebookEmploi'] = "Décrocher un emploi au Canada depuis l'Europe"
T['fr']['descs']['ebookEmploi'] = ("Guide PDF pour les francophones : préparer sa recherche d'emploi au Canada depuis l'Europe. "
                                   "29 $ CAD jusqu'au 31 décembre 2026.")
T['en']['titles']['ebookEmploi'] = T['fr']['titles']['ebookEmploi']
T['en']['descs']['ebookEmploi'] = T['fr']['descs']['ebookEmploi']

CANIMMIKIT_ANDROID = 'https://play.google.com/store/apps/details?id=ca.kallistesoft.canimmikit'
CANIMMIKIT_IOS = 'https://apps.apple.com/app/id6837818169'
# Dedicated CanImmiKit page (/canimmikit/, owner 2026-12-20), French only. One link to share for both stores; texts from the Google Play listing.
OFFER_PAGES.append('canimmikit')
FR_ONLY.append('canimmikit')
URL['fr']['canimmikit'] = '/canimmikit/'
URL['en']['canimmikit'] = '/en/'
T['fr']['titles']['canimmikit'] = "CanImmiKit : l'appli gratuite pour votre projet d'immigration au Canada"
T['fr']['descs']['canimmikit'] = ("TCF et TEF Canada, examen de citoyenneté, tirages Entrée express, délais d'IRCC, budget par province et code CNP : "
                                  "tout dans une appli gratuite, en français et en anglais. Sur iPhone et Android.")
T['en']['titles']['canimmikit'] = T['fr']['titles']['canimmikit']
T['en']['descs']['canimmikit'] = T['fr']['descs']['canimmikit']

# Dedicated page for the Entrée express file review (/relecture-dossier-entree-express/, owner 2026-12-21), French only. Prices from the owner's quote (family of 4).
OFFER_PAGES.append('relecture')
FR_ONLY.append('relecture')
URL['fr']['relecture'] = '/relecture-dossier-entree-express/'
URL['en']['relecture'] = '/en/'
T['fr']['titles']['relecture'] = "Relecture de votre dossier Entrée express avant soumission"
T['fr']['descs']['relecture'] = ("Faites relire votre profil Entrée express avant de cliquer sur « soumettre » : tests de langue, diplômes, expérience, points. "
                                 "Tarifs pour une famille de 4, en deux étapes.")
T['en']['titles']['relecture'] = T['fr']['titles']['relecture']
T['en']['descs']['relecture'] = T['fr']['descs']['relecture']

# Masterclass page (/masterclass-argent-au-canada/, owner 2026-12-28), French only. The buttons lead to her systeme.io order page (50 $ until 15 January 2027, then 70 $).
OFFER_PAGES.append('masterclass')
FR_ONLY.append('masterclass')
URL['fr']['masterclass'] = '/masterclass-argent-au-canada/'
URL['en']['masterclass'] = '/en/'
MASTERCLASS_ORDER = 'https://a5c6-contact.systeme.io/commande-22ec70a7-9816d2e8-4c2465f6'
T['fr']['titles']['masterclass'] = "Masterclass : comprendre le système financier canadien"
T['fr']['descs']['masterclass'] = ("Masterclass en ligne du 23 janvier 2027 pour les Canadiens et les nouveaux arrivants : compte bancaire, cote de crédit, épargne, retraite et achat d'une maison au Canada. "
                                   "Séance éducative.")
T['en']['titles']['masterclass'] = T['fr']['titles']['masterclass']
T['en']['descs']['masterclass'] = T['fr']['descs']['masterclass']

# Actualités (French only), one page per article in tools/actus/.
from actus import ARTICLES

T['fr']['nav']['actualites'] = 'Actualités'
for _key, _title, _desc, _path in [('actualites', "Actualités de l'immigration canadienne",
        "Les nouvelles d'IRCC expliquées simplement : Entrée express, Mobilité francophone, permis et frais, avec les sources officielles.", '/actualites/')] + [
        ('actu:' + a['slug'], a.get('seoTitle', a['title']), a['description'], f"/actualites/{a['slug']}/") for a in ARTICLES]:
    OFFER_PAGES.append(_key)
    FR_ONLY.append(_key)
    URL['fr'][_key] = _path
    URL['en'][_key] = '/en/'
    T['fr']['titles'][_key] = T['en']['titles'][_key] = _title
    T['fr']['descs'][_key] = T['en']['descs'][_key] = _desc

# Coaching « S'installer au Canada » (/coaching-installation-canada/, owner 2026-12-28), French only. No immigration advice.
OFFER_PAGES.append('coaching')
FR_ONLY.append('coaching')
URL['fr']['coaching'] = '/coaching-installation-canada/'
URL['en']['coaching'] = '/en/'
COACHING_BOOKING = 'https://calendly.com/vanessa-poughon-avocat/coaching-s-installer-au-canada-1-h-150-taxes'
T['fr']['titles']['coaching'] = "Coaching pour s'installer au Canada (1 h, 150 $)"
T['fr']['descs']['coaching'] = ("Coaching d'une heure sur Teams pour préparer votre installation au Canada : choix de la province, démarches, logement, emploi, école et budget. 150 $ CAD + taxes.")
T['en']['titles']['coaching'] = T['fr']['titles']['coaching']
T['en']['descs']['coaching'] = T['fr']['descs']['coaching']

# Fiche de Jean-François (/jean-francois-poughon/, owner 2026-12-30), French only. No immigration advice.
OFFER_PAGES.append('jeanfrancois')
FR_ONLY.append('jeanfrancois')
URL['fr']['jeanfrancois'] = '/jean-francois-poughon/'
URL['en']['jeanfrancois'] = '/en/'
T['fr']['titles']['jeanfrancois'] = "Jean-François Poughon, coach carrière et installation"
T['fr']['descs']['jeanfrancois'] = ("Coach carrière et installation au Canada : tech lead bilingue, préparation aux entrevues, mentorat pour la recherche d’emploi et réseau professionnel.")
T['en']['titles']['jeanfrancois'] = T['fr']['titles']['jeanfrancois']
T['en']['descs']['jeanfrancois'] = T['fr']['descs']['jeanfrancois']

# Formules d'accompagnement Solo et Tribu (/accompagnement-emploi/, owner 2026-12-30), French only.
OFFER_PAGES.append('accompagnement')
FR_ONLY.append('accompagnement')
URL['fr']['accompagnement'] = '/accompagnement-emploi/'
URL['en']['accompagnement'] = '/en/'
T['fr']['titles']['accompagnement'] = "Immigrer et travailler au Canada : accompagnement"
T['fr']['descs']['accompagnement'] = ("Formules Solo (une personne) et Tribu (couple et famille) : stratégie d'immigration avec Me Poughon, coaching emploi et suivi chaque semaine.")
T['en']['titles']['accompagnement'] = T['fr']['titles']['accompagnement']
T['en']['descs']['accompagnement'] = T['fr']['descs']['accompagnement']
