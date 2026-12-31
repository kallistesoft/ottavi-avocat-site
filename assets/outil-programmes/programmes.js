/* Outil « Quel programme d'immigration pour vous ? » (/quel-programme/, /en/which-program/).
 *
 * CE FICHIER CONTIENT TOUT LE CONTENU DE L'OUTIL, en français (fr) et en anglais (en) :
 *   1. LIENS     les pages officielles (Canada.ca, Québec.ca) ;
 *   2. ui        les textes de l'interface (boutons, avertissements, prochaines étapes) ;
 *   3. steps     les étapes et les questions ;
 *   4. programs  les programmes : nom, résumé (affiché), pourquoi et conditions (non affichés, gardés pour référence), lien, et la règle `match` ;
 *   5. tips      les « points à renforcer ».
 * Le moteur (outil.js) ne contient aucun texte. Pour modifier un texte, changez-le ici, puis lancez
 * `python3 tools/build.py` (le numéro de version des liens change) et publiez.
 *
 * Règles : générales et prudentes, sans seuil de points ni chiffre qui change souvent. Chaque règle `match(p)` renvoie
 * `null` (programme non affiché) ou { score, why: [...], notes: [...] } ; les pistes sont triées par score décroissant.
 * `why` et `notes` sont des clés de `texts` du même programme. Les réponses (p) sont décrites au-dessus de `steps`.
 *
 * À faire valider par Me Poughon avant diffusion (FOLLOW-UP.md).
 */
(function () {
  'use strict';

  // 1. Pages officielles. GENERAL sert quand l'adresse exacte d'une page n'est pas certaine.
  var GENERAL = { fr: 'https://www.canada.ca/fr/services/immigration-citoyennete.html', en: 'https://www.canada.ca/en/services/immigration-citizenship.html' };
  var IRCC_FR = 'https://www.canada.ca/fr/immigration-refugies-citoyennete/services/';
  var IRCC_EN = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/';
  var LINKS = {
    expressEntry: { fr: IRCC_FR + 'immigrer-canada/entree-express.html', en: IRCC_EN + 'immigrate-canada/express-entry.html' },
    pnp: { fr: IRCC_FR + 'immigrer-canada/candidats-provinces.html', en: IRCC_EN + 'immigrate-canada/provincial-nominees.html' },
    quebec: { fr: 'https://www.quebec.ca/immigration', en: 'https://www.quebec.ca/en/immigration' },
    iec: { fr: IRCC_FR + 'travailler-canada/eic.html', en: IRCC_EN + 'work-canada/iec.html' },
    study: { fr: IRCC_FR + 'etudier-canada/permis-etudes.html', en: IRCC_EN + 'study-canada/study-permit.html' },
    family: { fr: IRCC_FR + 'immigrer-canada/parrainer-membre-famille.html', en: IRCC_EN + 'immigrate-canada/family-sponsorship.html' },
    startup: { fr: IRCC_FR + 'immigrer-canada/visa-demarrage.html', en: IRCC_EN + 'immigrate-canada/start-visa.html' },
    general: GENERAL
  };

  // 2. Textes de l'interface.
  var ui = {
    fr: {
      startTitle: 'Avant de commencer',
      startPoints: ['9 étapes courtes, environ 4 minutes.', 'Vous pouvez revenir en arrière à tout moment.',
        "À la fin, votre prénom et votre courriel : vos pistes s'affichent et arrivent aussi par courriel."],
      privacy: "Vos réponses restent dans votre navigateur jusqu'à la dernière étape. Votre prénom, votre courriel, vos réponses et vos pistes servent uniquement à vous envoyer ce courriel, avec une copie à Me Poughon ; ils ne sont pas conservés sur notre site.",
      mailTitle: 'Garder ou partager vos résultats',
      mailToLawyer: 'Envoyer mes résultats à Me Poughon', mailToSelf: "M'envoyer le résumé",
      mailHelp: "Ces boutons ouvrent votre propre messagerie avec un résumé déjà rédigé : vous le relisez et l'envoyez vous-même.",
      mailNote: "Le courriel n'est pas un canal chiffré : n'y joignez pas de documents personnels.",
      mailSubject: "Résultats – Quel programme d'immigration",
      mailHello: 'Bonjour Me Poughon,', mailIntro: "Voici mes résultats de l'outil « Quel programme d'immigration pour vous ? ».",
      mailAnswers: 'Mes réponses :', mailPistes: 'Pistes à explorer :', mailEnd: 'Résultat indicatif, pas un avis juridique.',
      startNote: "Cet outil donne des pistes générales. Ce n'est pas un avis juridique.",
      start: 'Commencer',
      stepOf: 'Étape {i} sur {n}',
      back: 'Retour', next: 'Continuer', finish: 'Voir mes pistes',
      required: 'Merci de répondre à cette question.',
      errorSummary: 'Il manque une réponse : vérifiez les questions signalées.',
      choose: 'Choisissez…',
      resultsTitle: 'Vos pistes à explorer',
      resultsLead: "D'après vos réponses, voici les programmes à explorer en priorité.",
      gapNote: "Cette liste est un premier repérage, sans analyse de votre dossier : elle ne dit pas si vous êtes admissible, quelles sont vos chances ni par où commencer. C'est le rôle d'une consultation.",
      why: 'Pourquoi cette piste',
      conditions: 'Conditions générales',
      official: 'Voir la page officielle',
      generalLink: 'Voir les informations officielles sur Canada.ca',
      fallback: "Aucune de ces pistes ne correspond à votre situation ? D'autres voies existent (autres programmes, cas particuliers, motifs humanitaires) : une consultation permet de les examiner.",
      tipsTitle: 'Points à renforcer',
      summaryTitle: 'Résumé de vos réponses',
      disclaimer: "Résultat indicatif fondé uniquement sur vos réponses. Ce n'est pas un avis juridique ni une évaluation de votre admissibilité. Les programmes et leurs conditions changent souvent : vérifiez toujours sur Canada.ca.",
      lawyer: "Me Vanessa Poughon, avocate, membre du Barreau du Québec (n° 381467-0). Non membre du Barreau de l'Alberta.",
      nextTitle: 'Pour aller plus loin',
      nextLead: 'Pour savoir quelle piste est réaliste pour vous, ce qui vous manque et par où commencer :',
      consultTitle: 'Rencontre gratuite de 15 minutes',
      consultText: 'Un premier point sur votre situation, pour vous orienter vers la formule ou le service qui vous convient. Sans conseil juridique.',
      consultCta: 'Réserver mes 15 minutes',
      restart: 'Recommencer', edit: 'Modifier mes réponses', print: 'Imprimer / enregistrer en PDF',
      announceResults: 'Vos pistes à explorer sont affichées.',
      // Résultats par courriel (formulaire sous les résultats, et courriel envoyé par api/resultats.php).
      sendTitle: 'Dernière étape : vos résultats',
      sendLead: 'Indiquez votre prénom et votre courriel : vos pistes s\'affichent et vous les recevez aussi par courriel, avec le lien pour réserver votre rencontre gratuite de 15 minutes.',
      sendName: 'Prénom', sendEmail: 'Courriel',
      sendConsentResults: 'Je souhaite recevoir mes résultats et le lien de rendez-vous par courriel.',
      sendConsentMarketing: "J'accepte aussi de recevoir des courriels d'information d'Ottavi Law Firm sur l'immigration au Canada. Je peux me désabonner à tout moment.",
      sendConsentMarketingNote: "Si vous cochez cette case, votre prénom et votre courriel sont ajoutés à la liste d'envoi d'Ottavi Law Firm (systeme.io, France).",
      sendOptional: '(facultatif)',
      sendButton: 'Voir mes résultats', sending: 'Envoi en cours…',
      sendOk: "C'est envoyé : vérifiez votre boîte de réception (et les indésirables).",
      sendErrName: 'Indiquez votre prénom (lettres, espaces, tiret ou apostrophe, 60 caractères au plus).',
      sendErrEmail: 'Indiquez une adresse courriel valide.',
      sendErrConsent: 'Cochez cette case pour recevoir vos résultats.',
      sendErrRate: "Trop d'envois depuis votre connexion : réessayez dans une heure, ou utilisez les boutons ci-dessous pour envoyer le résumé depuis votre messagerie.",
      sendErrFast: 'Patientez quelques secondes, puis réessayez.',
      sendErr: "L'envoi n'a pas fonctionné. Vous pouvez réessayer plus tard, ou utiliser les boutons ci-dessous pour envoyer le résumé depuis votre propre messagerie.",
      mailOr: 'Ou depuis votre propre messagerie',
      emailSubject: "Vos résultats – Quel programme d'immigration pour vous ?",
      emailHello: 'Bonjour {name},',
      emailIntro: "Voici les résultats que vous avez demandés sur l'outil « Quel programme d'immigration pour vous ? » d'Ottavi Law Firm.",
      callReminder: 'Pensez à réserver votre rencontre gratuite de 15 minutes, du lundi au jeudi :',
      emailAnswers: 'Vos réponses',
      emailFooter: "Vous recevez ce courriel parce que vous l'avez demandé sur ottavilawfirm.com. Vos réponses ne sont pas conservées sur notre site.",
      emailSignature: 'Ottavi Law Firm'
    },
    en: {
      startTitle: 'Before you start',
      startPoints: ['9 short steps, about 4 minutes.', 'You can go back at any time.',
        'At the end, your first name and email: your pathways are shown and also emailed to you.'],
      privacy: 'Your answers stay in your browser until the last step. Your first name, your email address, your answers and your pathways are used only to send you that email, with a copy to Vanessa Poughon; they are not kept on our website.',
      mailTitle: 'Keep or share your results',
      mailToLawyer: 'Send my results to Vanessa Poughon', mailToSelf: 'Email me the summary',
      mailHelp: 'These buttons open your own email app with a ready-made summary: you review it and send it yourself.',
      mailNote: 'Email is not an encrypted channel: do not attach personal documents.',
      mailSubject: 'Results – Which immigration program',
      mailHello: 'Hello Ms. Poughon,', mailIntro: 'Here are my results from the “Which immigration program could fit you?” tool.',
      mailAnswers: 'My answers:', mailPistes: 'Pathways to explore:', mailEnd: 'Indicative result, not legal advice.',
      startNote: 'This tool gives general pointers. It is not legal advice.',
      start: 'Start',
      stepOf: 'Step {i} of {n}',
      back: 'Back', next: 'Continue', finish: 'See my pathways',
      required: 'Please answer this question.',
      errorSummary: 'An answer is missing: check the questions marked.',
      choose: 'Choose…',
      resultsTitle: 'Your pathways to explore',
      resultsLead: 'Based on your answers, here are the programs to explore first.',
      gapNote: 'This list is a first screening, without any review of your file: it does not tell you whether you are eligible, what your chances are or where to start. That is what a consultation is for.',
      why: 'Why this pathway',
      conditions: 'General requirements',
      official: 'See the official page',
      generalLink: 'See the official information on Canada.ca',
      fallback: 'None of these pathways fits your situation? Other options exist (other programs, special cases, humanitarian grounds): a consultation is the place to review them.',
      tipsTitle: 'Points to strengthen',
      summaryTitle: 'Summary of your answers',
      disclaimer: 'Indicative result based only on your answers. It is not legal advice or an assessment of your eligibility. Programs and their requirements change often: always check on Canada.ca.',
      lawyer: 'Vanessa Poughon, lawyer, member of the Barreau du Québec (no. 381467-0). Not a member of the Law Society of Alberta.',
      nextTitle: 'Going further',
      nextLead: 'To find out which pathway is realistic for you, what you are missing and where to start:',
      consultTitle: 'Free 15-minute call',
      consultText: 'A first look at your situation, to point you to what suits you. No legal advice.',
      consultCta: 'Book my 15 minutes',
      restart: 'Start over', edit: 'Edit my answers', print: 'Print / save as PDF',
      announceResults: 'Your pathways to explore are shown.',
      sendTitle: 'Last step: your results',
      sendLead: 'Enter your first name and email: your pathways are shown and also emailed to you, with the link to book your free 15-minute call.',
      sendName: 'First name', sendEmail: 'Email',
      sendConsentResults: 'I want to receive my results and the booking link by email.',
      sendConsentMarketing: 'I also agree to receive information emails from Ottavi Law Firm about immigration to Canada. I can unsubscribe at any time.',
      sendConsentMarketingNote: "If you check this box, your first name and email address are added to Ottavi Law Firm's mailing list (systeme.io, France).",
      sendOptional: '(optional)',
      sendButton: 'See my results',
      sendOk: 'Sent: check your inbox (and your spam folder).',
      sendErrName: 'Enter your first name (letters, spaces, hyphen or apostrophe, 60 characters at most).',
      sendErrEmail: 'Enter a valid email address.',
      sendErrConsent: 'Check this box to receive your results.',
      sendErrRate: 'Too many emails from your connection: try again in an hour, or use the buttons below to send the summary from your own email.',
      sendErrFast: 'Wait a few seconds, then try again.',
      sendErr: 'The email could not be sent. You can try again later, or use the buttons below to send the summary from your own email.',
      mailOr: 'Or from your own email',
      emailSubject: 'Your results – Which immigration program could fit you?',
      emailHello: 'Hello {name},',
      emailIntro: 'Here are the results you asked for on the Ottavi Law Firm tool « Which immigration program could fit you? ».',
      callReminder: 'Remember to book your free 15-minute call, Monday to Thursday:',
      emailAnswers: 'Your answers',
      emailFooter: 'You are receiving this email because you asked for it on ottavilawfirm.com. Your answers are not kept on our website.',
      emailSignature: 'Ottavi Law Firm'
    }
  };

  /* 3. Étapes et questions.
   * Réponses (p) utilisées par les règles :
   *   where 'in' | 'out' · status 'worker' | 'student' | 'visitor' | 'pr' | 'other' (si au Canada)
   *   citizenship 'fr' | 'be' | 'ch' | 'eu' | 'ma' | 'tn' | 'dz' | 'wa' | 'ht' | 'other'
   *   goal 'work' | 'study' | 'pr' | 'family' | 'business' (question absente pour un résident permanent, qui passe à « sponsor »)
   *   province 'any' | 'qc' | 'out' · provinceName 'ab' | 'bc' | 'mb' | 'nb' | 'nl' | 'ns' | 'on' | 'pe' | 'sk' | 'terr' | 'undecided'
   *   age 'u18' | '18-29' | '30-35' | '36-44' | '45+'
   *   edu 'secondary' | 'trade' | 'college' | 'bachelor' | 'master' | 'phd'
   *   exp 'none' | 'lt1' | '1-2' | '3+' · expWhere 'canada' | 'abroad' | 'both' · expType 'skilled' | 'trade' | 'other' | 'unsure'
   *   fr, en 0 (aucun) | 1 (notions) | 2 (intermédiaire) | 3 (avancé) · tests 'yes' | 'no'
   *   offer 'yes' | 'no' · ties [ 'spouse' | 'parent' | 'child' | 'sibling' | 'none' ]
   *   sponsor [ 'spouse' | 'child' | 'parents' | 'none' ] (résident permanent) · funds 'lt10' | '10-30' | '30-100' | '100+'
   */
  function isPR(p) { return p.where === 'in' && p.status === 'pr'; }
  function notPR(p) { return !isPR(p); }

  var LEVELS = [
    { v: 0, fr: 'Aucun', en: 'None' },
    { v: 1, fr: 'Notions', en: 'Basic' },
    { v: 2, fr: 'Intermédiaire', en: 'Intermediate' },
    { v: 3, fr: 'Avancé', en: 'Advanced' }
  ];

  var steps = [
    {
      id: 'situation', title: { fr: 'Votre situation actuelle', en: 'Your current situation' },
      questions: [
        { id: 'where', type: 'radio', short: { fr: 'Lieu actuel', en: 'Current location' }, label: { fr: 'Où vous trouvez-vous actuellement ?', en: 'Where are you now?' },
          options: [{ v: 'in', fr: 'Au Canada', en: 'In Canada' }, { v: 'out', fr: "À l'extérieur du Canada", en: 'Outside Canada' }] },
        { id: 'status', type: 'radio', show: function (p) { return p.where === 'in'; },
          short: { fr: 'Statut au Canada', en: 'Status in Canada' }, label: { fr: 'Quel est votre statut au Canada ?', en: 'What is your status in Canada?' },
          options: [
            { v: 'worker', fr: 'Travailleur temporaire (permis de travail)', en: 'Temporary worker (work permit)' },
            { v: 'student', fr: "Étudiant (permis d'études)", en: 'Student (study permit)' },
            { v: 'visitor', fr: 'Visiteur', en: 'Visitor' },
            { v: 'pr', fr: 'Résident permanent', en: 'Permanent resident' },
            { v: 'other', fr: 'Autre situation', en: 'Other situation' }] },
        { id: 'citizenship', type: 'select', show: notPR,
          short: { fr: 'Citoyenneté', en: 'Citizenship' }, label: { fr: 'Quelle est votre citoyenneté ?', en: 'What is your citizenship?' },
          hint: { fr: 'Si vous en avez plusieurs, choisissez celle qui vous semble la plus utile ici.', en: 'If you have more than one, choose the one that seems most useful here.' },
          options: [
            { v: 'fr', fr: 'France', en: 'France' }, { v: 'be', fr: 'Belgique', en: 'Belgium' }, { v: 'ch', fr: 'Suisse', en: 'Switzerland' },
            { v: 'eu', fr: "Autre pays de l'Union européenne", en: 'Another European Union country' },
            { v: 'ma', fr: 'Maroc', en: 'Morocco' }, { v: 'tn', fr: 'Tunisie', en: 'Tunisia' }, { v: 'dz', fr: 'Algérie', en: 'Algeria' },
            { v: 'wa', fr: "Pays d'Afrique de l'Ouest", en: 'A West African country' }, { v: 'ht', fr: 'Haïti', en: 'Haiti' },
            { v: 'other', fr: 'Autre pays', en: 'Another country' }] }
      ]
    },
    {
      id: 'goal', title: { fr: 'Votre projet', en: 'Your plan' }, show: notPR,
      questions: [
        { id: 'goal', type: 'radio', show: notPR, short: { fr: 'Objectif', en: 'Goal' }, label: { fr: 'Quel est votre objectif principal ?', en: 'What is your main goal?' },
          options: [
            { v: 'work', fr: 'Travailler au Canada', en: 'Work in Canada' },
            { v: 'study', fr: 'Étudier au Canada', en: 'Study in Canada' },
            { v: 'pr', fr: 'Obtenir la résidence permanente', en: 'Get permanent residence' },
            { v: 'family', fr: 'Rejoindre un membre de ma famille', en: 'Join a family member' },
            { v: 'business', fr: 'Créer ou reprendre une entreprise', en: 'Start or buy a business' }] },
        { id: 'province', type: 'radio', show: notPR,
          short: { fr: 'Province souhaitée', en: 'Preferred province' }, label: { fr: 'Où aimeriez-vous vivre au Canada ?', en: 'Where would you like to live in Canada?' },
          options: [
            { v: 'any', fr: 'Pas de préférence', en: 'No preference' },
            { v: 'qc', fr: 'Au Québec', en: 'In Québec' },
            { v: 'out', fr: 'Hors du Québec', en: 'Outside Québec' }] },
        { id: 'provinceName', type: 'select', show: function (p) { return notPR(p) && p.province === 'out'; },
          short: { fr: 'Province', en: 'Province' }, label: { fr: 'Quelle province ou quel territoire ?', en: 'Which province or territory?' },
          options: [
            { v: 'undecided', fr: 'Pas encore décidé', en: 'Not decided yet' },
            { v: 'ab', fr: 'Alberta', en: 'Alberta' }, { v: 'bc', fr: 'Colombie-Britannique', en: 'British Columbia' },
            { v: 'pe', fr: 'Île-du-Prince-Édouard', en: 'Prince Edward Island' }, { v: 'mb', fr: 'Manitoba', en: 'Manitoba' },
            { v: 'nb', fr: 'Nouveau-Brunswick', en: 'New Brunswick' }, { v: 'ns', fr: 'Nouvelle-Écosse', en: 'Nova Scotia' },
            { v: 'on', fr: 'Ontario', en: 'Ontario' }, { v: 'sk', fr: 'Saskatchewan', en: 'Saskatchewan' },
            { v: 'nl', fr: 'Terre-Neuve-et-Labrador', en: 'Newfoundland and Labrador' },
            { v: 'terr', fr: 'Un des territoires', en: 'One of the territories' }] }
      ]
    },
    {
      id: 'age', title: { fr: 'Votre âge', en: 'Your age' }, show: notPR,
      questions: [
        { id: 'age', type: 'radio', short: { fr: 'Âge', en: 'Age' }, label: { fr: 'Quelle est votre tranche d’âge ?', en: 'What is your age range?' },
          options: [
            { v: 'u18', fr: 'Moins de 18 ans', en: 'Under 18' }, { v: '18-29', fr: '18 à 29 ans', en: '18 to 29' },
            { v: '30-35', fr: '30 à 35 ans', en: '30 to 35' }, { v: '36-44', fr: '36 à 44 ans', en: '36 to 44' },
            { v: '45+', fr: '45 ans et plus', en: '45 or older' }] }
      ]
    },
    {
      id: 'education', title: { fr: 'Vos études', en: 'Your education' }, show: notPR,
      questions: [
        { id: 'edu', type: 'radio', short: { fr: 'Diplôme', en: 'Diploma' }, label: { fr: 'Quel est votre diplôme le plus élevé ?', en: 'What is your highest diploma?' },
          options: [
            { v: 'secondary', fr: 'Secondaire (lycée) ou moins', en: 'High school or less' },
            { v: 'trade', fr: 'Formation professionnelle ou de métier (CAP, BEP, DEP…)', en: 'Vocational or trade training' },
            { v: 'college', fr: "Diplôme d'études supérieures de 1 à 2 ans (BTS, DUT, DEC…)", en: 'Post-secondary diploma of 1 to 2 years (college)' },
            { v: 'bachelor', fr: 'Licence ou baccalauréat (3 ans et plus)', en: "Bachelor's degree (3 years or more)" },
            { v: 'master', fr: 'Master ou maîtrise', en: "Master's degree" },
            { v: 'phd', fr: 'Doctorat', en: 'Doctorate (PhD)' }] }
      ]
    },
    {
      id: 'experience', title: { fr: 'Votre expérience de travail', en: 'Your work experience' }, show: notPR,
      questions: [
        { id: 'exp', type: 'radio', short: { fr: 'Expérience', en: 'Experience' }, label: { fr: "Combien d'années d'expérience de travail rémunéré à temps plein avez-vous (au cours des 10 dernières années) ?", en: 'How many years of full-time paid work experience do you have (in the last 10 years)?' },
          options: [
            { v: 'none', fr: 'Aucune', en: 'None' }, { v: 'lt1', fr: "Moins d'un an", en: 'Less than 1 year' },
            { v: '1-2', fr: '1 à 2 ans', en: '1 to 2 years' }, { v: '3+', fr: '3 ans et plus', en: '3 years or more' }] },
        { id: 'expWhere', type: 'radio', show: function (p) { return p.exp && p.exp !== 'none'; },
          short: { fr: "Lieu de l'expérience", en: 'Where' }, label: { fr: 'Où avez-vous acquis cette expérience ?', en: 'Where did you gain this experience?' },
          options: [
            { v: 'canada', fr: 'Au Canada', en: 'In Canada' }, { v: 'abroad', fr: "À l'extérieur du Canada", en: 'Outside Canada' },
            { v: 'both', fr: 'Les deux', en: 'Both' }] },
        { id: 'expType', type: 'radio', show: function (p) { return p.exp && p.exp !== 'none'; },
          short: { fr: "Type d'emploi", en: 'Job type' }, label: { fr: 'Quel type d’emploi ?', en: 'What type of job?' },
          hint: { fr: "Au Canada, les emplois sont classés par catégorie TEER (Classification nationale des professions). TEER 0 à 3 : gestion, professions qui demandent un diplôme universitaire ou collégial, ou une formation d'apprenti.", en: 'In Canada, jobs are grouped by TEER category (National Occupational Classification). TEER 0 to 3: management, jobs that usually need a university or college degree, or apprenticeship training.' },
          options: [
            { v: 'skilled', fr: 'Emploi qualifié (TEER 0 à 3) : cadre, professionnel, technicien…', en: 'Skilled job (TEER 0 to 3): manager, professional, technician…' },
            { v: 'trade', fr: 'Métier spécialisé : électricien, soudeur, mécanicien, cuisinier…', en: 'Skilled trade: electrician, welder, mechanic, cook…' },
            { v: 'other', fr: 'Emploi peu spécialisé (TEER 4 ou 5)', en: 'Lower-skilled job (TEER 4 or 5)' },
            { v: 'unsure', fr: 'Je ne sais pas', en: "I don't know" }] }
      ]
    },
    {
      id: 'languages', title: { fr: 'Vos langues', en: 'Your languages' }, show: notPR,
      intro: { fr: "Repères : notions ≈ NCLC/CLB 1 à 4 · intermédiaire ≈ NCLC/CLB 5 et 6 · avancé ≈ NCLC/CLB 7 et plus. Seuls les tests reconnus donnent un niveau officiel : TEF Canada ou TCF Canada pour le français ; IELTS General Training, CELPIP ou PTE Core pour l'anglais.",
               en: 'As a guide: basic ≈ CLB/NCLC 1 to 4 · intermediate ≈ CLB/NCLC 5 and 6 · advanced ≈ CLB/NCLC 7 and up. Only approved tests give an official level: TEF Canada or TCF Canada for French; IELTS General Training, CELPIP or PTE Core for English.' },
      questions: [
        { id: 'fr', type: 'levels', short: { fr: 'Français', en: 'French' }, label: { fr: 'Votre niveau de français', en: 'Your level of French' }, options: LEVELS },
        { id: 'en', type: 'levels', short: { fr: 'Anglais', en: 'English' }, label: { fr: "Votre niveau d'anglais", en: 'Your level of English' }, options: LEVELS },
        { id: 'tests', type: 'radio', short: { fr: 'Test de langue', en: 'Language test' }, label: { fr: 'Avez-vous déjà des résultats de test de langue reconnu (de moins de 2 ans) ?', en: 'Do you already have approved language test results (less than 2 years old)?' },
          options: [{ v: 'yes', fr: 'Oui', en: 'Yes' }, { v: 'no', fr: 'Non, pas encore', en: 'No, not yet' }] }
      ]
    },
    {
      id: 'ties', title: { fr: "Offre d'emploi et famille", en: 'Job offer and family' }, show: notPR,
      questions: [
        { id: 'offer', type: 'radio', short: { fr: "Offre d'emploi", en: 'Job offer' }, label: { fr: "Avez-vous une offre d'emploi d'un employeur au Canada ?", en: 'Do you have a job offer from an employer in Canada?' },
          options: [{ v: 'yes', fr: 'Oui', en: 'Yes' }, { v: 'no', fr: 'Non', en: 'No' }] },
        { id: 'ties', type: 'checkbox', short: { fr: 'Famille au Canada', en: 'Family in Canada' }, label: { fr: 'Avez-vous de la famille au Canada qui est citoyenne ou résidente permanente ?', en: 'Do you have family in Canada who are citizens or permanent residents?' },
          hint: { fr: 'Cochez tout ce qui s’applique.', en: 'Check all that apply.' },
          options: [
            { v: 'spouse', fr: 'Mon époux, épouse ou conjoint(e)', en: 'My spouse or partner' },
            { v: 'parent', fr: 'Mon père ou ma mère', en: 'My father or mother' },
            { v: 'child', fr: 'Mon enfant (18 ans ou plus)', en: 'My child (18 or older)' },
            { v: 'sibling', fr: 'Mon frère ou ma sœur', en: 'My brother or sister' },
            { v: 'none', fr: 'Aucun de ces liens', en: 'None of these', exclusive: true }] }
      ]
    },
    {
      id: 'points', title: { fr: 'Quelques précisions', en: 'A few more details' },
      show: function (p) { return notPR(p) && p.age !== 'u18'; },
      questions: [
        { id: 'ageExact', type: 'select', short: { fr: "Âge exact", en: "Exact age" }, label: { fr: "Quel est votre âge exact ?", en: "What is your exact age?" },
          options: [{ v: "17", fr: "17 ans ou moins", en: "17 or younger" }, { v: "18", fr: "18 ans", en: "18" }, { v: "19", fr: "19 ans", en: "19" }, { v: "20", fr: "20 ans", en: "20" }, { v: "21", fr: "21 ans", en: "21" }, { v: "22", fr: "22 ans", en: "22" }, { v: "23", fr: "23 ans", en: "23" }, { v: "24", fr: "24 ans", en: "24" }, { v: "25", fr: "25 ans", en: "25" }, { v: "26", fr: "26 ans", en: "26" }, { v: "27", fr: "27 ans", en: "27" }, { v: "28", fr: "28 ans", en: "28" }, { v: "29", fr: "29 ans", en: "29" }, { v: "30", fr: "30 ans", en: "30" }, { v: "31", fr: "31 ans", en: "31" }, { v: "32", fr: "32 ans", en: "32" }, { v: "33", fr: "33 ans", en: "33" }, { v: "34", fr: "34 ans", en: "34" }, { v: "35", fr: "35 ans", en: "35" }, { v: "36", fr: "36 ans", en: "36" }, { v: "37", fr: "37 ans", en: "37" }, { v: "38", fr: "38 ans", en: "38" }, { v: "39", fr: "39 ans", en: "39" }, { v: "40", fr: "40 ans", en: "40" }, { v: "41", fr: "41 ans", en: "41" }, { v: "42", fr: "42 ans", en: "42" }, { v: "43", fr: "43 ans", en: "43" }, { v: "44", fr: "44 ans", en: "44" }, { v: "45", fr: "45 ans", en: "45" }, { v: "46", fr: "46 ans", en: "46" }, { v: "47", fr: "47 ans ou plus", en: "47 or older" }] },
        { id: 'frNclc', type: 'select', show: function (p) { return (p.fr || 0) >= 1; }, short: { fr: "NCLC français", en: "French NCLC" }, label: { fr: "Votre niveau NCLC en français", en: "Your French NCLC level" },
          hint: { fr: "La plus basse de vos quatre notes (écouter, parler, lire, écrire). Une estimation suffit.", en: "Your lowest of the four scores (listening, speaking, reading, writing). An estimate is fine." },
          options: [{ v: "0", fr: "Moins de 4", en: "Below 4" }, { v: "4", fr: "4", en: "4" }, { v: "5", fr: "5", en: "5" }, { v: "6", fr: "6", en: "6" }, { v: "7", fr: "7", en: "7" }, { v: "8", fr: "8", en: "8" }, { v: "9", fr: "9", en: "9" }, { v: "10", fr: "10 ou plus", en: "10 or higher" }] },
        { id: 'enClb', type: 'select', show: function (p) { return (p.en || 0) >= 1; }, short: { fr: "CLB anglais", en: "English CLB" }, label: { fr: "Votre niveau CLB en anglais", en: "Your English CLB level" },
          hint: { fr: "La plus basse de vos quatre notes (écouter, parler, lire, écrire). Une estimation suffit.", en: "Your lowest of the four scores (listening, speaking, reading, writing). An estimate is fine." },
          options: [{ v: "0", fr: "Moins de 4", en: "Below 4" }, { v: "4", fr: "4", en: "4" }, { v: "5", fr: "5", en: "5" }, { v: "6", fr: "6", en: "6" }, { v: "7", fr: "7", en: "7" }, { v: "8", fr: "8", en: "8" }, { v: "9", fr: "9", en: "9" }, { v: "10", fr: "10 ou plus", en: "10 or higher" }] },
        { id: 'expCan', type: 'select', show: function (p) { return p.exp && p.exp !== 'none' && p.expWhere !== 'abroad'; }, short: { fr: "Travail au Canada", en: "Work in Canada" }, label: { fr: "Combien d'années de travail à temps plein au Canada ?", en: "How many years of full-time work in Canada?" },
          options: [{ v: "0", fr: "Moins d'un an", en: "Less than 1 year" }, { v: "1", fr: "1 an", en: "1 year" }, { v: "2", fr: "2 ans", en: "2 years" }, { v: "3", fr: "3 ans", en: "3 years" }, { v: "4", fr: "4 ans", en: "4 years" }, { v: "5", fr: "5 ans ou plus", en: "5 years or more" }] },
        { id: 'expFor', type: 'select', show: function (p) { return p.exp && p.exp !== 'none' && p.expWhere !== 'canada'; }, short: { fr: "Travail hors Canada", en: "Work abroad" }, label: { fr: "Combien d'années de travail à temps plein hors du Canada ?", en: "How many years of full-time work outside Canada?" },
          options: [{ v: "0", fr: "Moins d'un an", en: "Less than 1 year" }, { v: "1", fr: "1 an", en: "1 year" }, { v: "2", fr: "2 ans", en: "2 years" }, { v: "3", fr: "3 ans", en: "3 years" }, { v: "4", fr: "4 ans", en: "4 years" }, { v: "5", fr: "5 ans", en: "5 years" }, { v: "6", fr: "6 ans ou plus", en: "6 years or more" }] },
        { id: 'twoDegrees', type: 'radio', show: function (p) { return p.edu === 'bachelor'; }, short: { fr: "Deux diplômes", en: "Two credentials" }, label: { fr: "Avez-vous au moins deux diplômes après le secondaire, dont un de 3 ans ou plus ?", en: "Do you have two or more post-secondary credentials, one of them 3 years or more?" },
          options: [{ v: "yes", fr: "Oui", en: "Yes" }, { v: "no", fr: "Non", en: "No" }] },
        { id: 'studyCan', type: 'radio', short: { fr: "Diplôme canadien", en: "Canadian credential" }, label: { fr: "Avez-vous un diplôme obtenu au Canada après le secondaire ?", en: "Do you have a Canadian post-secondary credential?" },
          options: [{ v: "no", fr: "Non", en: "No" }, { v: "1", fr: "Oui, programme d’un an", en: "Yes, 1 year" }, { v: "2", fr: "Oui, programme de 2 ans", en: "Yes, 2 years" }, { v: "3+", fr: "Oui, programme de 3 ans ou plus", en: "Yes, 3 years or more" }] },
        { id: 'tradeCert', type: 'radio', show: function (p) { return p.expType === 'trade'; }, short: { fr: "Certificat de compétence", en: "Trade certificate" }, label: { fr: "Avez-vous un certificat de compétence canadien pour votre métier ?", en: "Do you hold a Canadian certificate of qualification for your trade?" },
          options: [{ v: "yes", fr: "Oui", en: "Yes" }, { v: "no", fr: "Non", en: "No" }] },
        { id: 'pnp', type: 'radio', short: { fr: "Désignation provinciale", en: "Provincial nomination" }, label: { fr: "Avez-vous une désignation d’une province ou d’un territoire ?", en: "Do you have a provincial or territorial nomination?" },
          options: [{ v: "yes", fr: "Oui", en: "Yes" }, { v: "no", fr: "Non", en: "No" }] },
        { id: 'spouseComing', type: 'radio', short: { fr: "Conjoint accompagnant", en: "Accompanying spouse" }, label: { fr: "Un(e) conjoint(e) immigre-t-il (elle) avec vous ?", en: "Is a spouse or partner immigrating with you?" },
          options: [{ v: "yes", fr: "Oui", en: "Yes" }, { v: "no", fr: "Non", en: "No" }] },
        { id: 'spouseEdu', type: 'select', show: function (p) { return p.spouseComing === 'yes'; }, short: { fr: "Diplôme du conjoint", en: "Spouse's credential" }, label: { fr: "Diplôme le plus élevé de votre conjoint(e)", en: "Your spouse's highest credential" },
          options: [{ v: "secondary", fr: "Secondaire ou moins", en: "High school or less" }, { v: "trade", fr: "Formation professionnelle", en: "Vocational training" }, { v: "college", fr: "1 à 2 ans après le secondaire", en: "1 to 2 years post-secondary" }, { v: "bachelor", fr: "3 ans et plus", en: "3 years or more" }, { v: "master", fr: "Master ou maîtrise", en: "Master's" }, { v: "phd", fr: "Doctorat", en: "PhD" }] },
        { id: 'spouseLang', type: 'select', show: function (p) { return p.spouseComing === 'yes'; }, short: { fr: "Langue du conjoint", en: "Spouse's language" }, label: { fr: "Meilleur niveau de langue de votre conjoint(e) (français ou anglais)", en: "Your spouse's best language level (French or English)" },
          options: [{ v: "0", fr: "Moins de 4 ou aucun", en: "Below 4 or none" }, { v: "4", fr: "4", en: "4" }, { v: "5", fr: "5 ou 6", en: "5 or 6" }, { v: "7", fr: "7 ou 8", en: "7 or 8" }, { v: "9", fr: "9 ou plus", en: "9 or higher" }] },
        { id: 'spouseExp', type: 'select', show: function (p) { return p.spouseComing === 'yes'; }, short: { fr: "Travail du conjoint au Canada", en: "Spouse's Canadian work" }, label: { fr: "Années de travail au Canada de votre conjoint(e)", en: "Your spouse's years of work in Canada" },
          options: [{ v: "0", fr: "Moins d'un an", en: "Less than 1 year" }, { v: "1", fr: "1 an", en: "1 year" }, { v: "2", fr: "2 ans", en: "2 years" }, { v: "3", fr: "3 ans", en: "3 years" }, { v: "4", fr: "4 ans", en: "4 years" }, { v: "5", fr: "5 ans ou plus", en: "5 years or more" }] },
        { id: 'spouseStudy', type: 'radio', show: function (p) { return p.spouseComing === 'yes'; }, short: { fr: "Études du conjoint au Canada", en: "Spouse's Canadian study" }, label: { fr: "Votre conjoint(e) a-t-il (elle) étudié au moins 2 ans au Canada ?", en: "Has your spouse studied at least 2 years in Canada?" },
          options: [{ v: "yes", fr: "Oui", en: "Yes" }, { v: "no", fr: "Non", en: "No" }] }
      ]
    },
    {
      id: 'sponsor', title: { fr: 'Votre famille', en: 'Your family' }, show: isPR,
      questions: [
        { id: 'sponsor', type: 'checkbox', short: { fr: 'Proches à faire venir', en: 'Relatives to sponsor' }, label: { fr: 'Aimeriez-vous faire venir un de ces proches au Canada ?', en: 'Would you like to bring one of these family members to Canada?' },
          hint: { fr: 'Cochez tout ce qui s’applique.', en: 'Check all that apply.' },
          options: [
            { v: 'spouse', fr: 'Mon époux, épouse ou conjoint(e)', en: 'My spouse or partner' },
            { v: 'child', fr: 'Mon enfant à charge', en: 'My dependent child' },
            { v: 'parents', fr: 'Mes parents ou grands-parents', en: 'My parents or grandparents' },
            { v: 'none', fr: 'Non', en: 'No', exclusive: true }] }
      ]
    },
    {
      id: 'funds', title: { fr: 'Vos moyens financiers', en: 'Your funds' }, show: notPR,
      questions: [
        { id: 'funds', type: 'radio', short: { fr: 'Fonds', en: 'Funds' }, label: { fr: 'De combien disposez-vous, environ, pour votre projet (épargne disponible) ?', en: 'Roughly how much do you have for your project (available savings)?' },
          hint: { fr: 'Une estimation suffit, en dollars canadiens.', en: 'An estimate is enough, in Canadian dollars.' },
          options: [
            { v: 'lt10', fr: 'Moins de 10 000 $', en: 'Less than $10,000' }, { v: '10-30', fr: '10 000 à 30 000 $', en: '$10,000 to $30,000' },
            { v: '30-100', fr: '30 000 à 100 000 $', en: '$30,000 to $100,000' }, { v: '100+', fr: 'Plus de 100 000 $', en: 'More than $100,000' }] }
      ]
    }
  ];

  // Petites aides pour les règles.
  var IEC_COUNTRIES = ['fr', 'be', 'ch', 'eu'];
  var ATLANTIC = ['nb', 'ns', 'pe', 'nl'];
  function lang(p) { return Math.max(p.fr || 0, p.en || 0); }
  function expAtLeast1(p) { return p.exp === '1-2' || p.exp === '3+'; }
  function expInCanada(p) { return p.exp && p.exp !== 'none' && (p.expWhere === 'canada' || p.expWhere === 'both'); }
  function has(list, v) { return (list || []).indexOf(v) !== -1; }
  function ageScore(p, a, b, c, d) { return { '18-29': a, '30-35': b, '36-44': c, '45+': d }[p.age] || 0; }
  function goalScore(p, map) { return map[p.goal] || 0; }
  function outsideQC(p) { return p.province !== 'qc'; }
  function adult(p) { return p.age !== 'u18'; }

  /* 4. Programmes. Les textes `why` (pourquoi cette piste) et `notes` (à noter) sont dans `texts`. */
  var FR_BONUS = {
    fr: "Votre français avancé est un atout : un test TEF Canada ou TCF Canada à NCLC 7 ou plus peut donner des points supplémentaires et l'accès aux invitations ciblées sur la connaissance du français.",
    en: 'Your advanced French is an asset: a TEF Canada or TCF Canada result at NCLC 7 or higher can add points and give access to invitation rounds for French-language proficiency.'
  };
  var STEPPING = {
    fr: "C'est un permis temporaire, mais l'expérience de travail acquise au Canada peut ensuite compter pour la résidence permanente.",
    en: 'This is a temporary permit, but work experience gained in Canada can later count toward permanent residence.'
  };

  var programs = [
    {
      id: 'ee-fsw', link: LINKS.expressEntry,
      name: { fr: 'Entrée express : Travailleurs qualifiés (fédéral)', en: 'Express Entry: Federal Skilled Worker Program' },
      summary: { fr: "Résidence permanente pour les travailleurs qualifiés, par le système Entrée express.", en: "Permanent residence for skilled workers, through the Express Entry system." },
      conditions: {
        fr: ["Au moins 1 an d'expérience continue à temps plein (ou l'équivalent à temps partiel) dans un emploi qualifié (TEER 0 à 3), au cours des 10 dernières années.",
             'Un niveau NCLC/CLB 7 ou plus dans les quatre compétences, en français ou en anglais, attesté par un test reconnu.',
             "Un diplôme (évaluation des diplômes étrangers) et des fonds suffisants, sauf exceptions ; les profils sont classés et les invitations se font par rondes."],
        en: ['At least 1 year of continuous full-time (or equivalent part-time) work in a skilled job (TEER 0 to 3) in the last 10 years.',
             'CLB/NCLC 7 or higher in all four abilities, in English or French, shown by an approved test.',
             'A diploma (with a foreign credential assessment) and enough funds, with some exceptions; profiles are ranked and invitations are issued in rounds.']
      },
      texts: {
        skilled: { fr: "Vous indiquez au moins 1 an d'expérience dans un emploi qualifié.", en: 'You report at least 1 year of experience in a skilled job.' },
        langOK: { fr: 'Votre niveau avancé dans une langue officielle correspond au niveau minimal demandé.', en: 'Your advanced level in an official language matches the minimum required.' },
        langUp: { fr: 'Le niveau NCLC/CLB 7 est un minimum : un niveau intermédiaire ne suffit pas encore.', en: 'CLB/NCLC 7 is a minimum: an intermediate level is not enough yet.' },
        frBonus: FR_BONUS,
        age45: { fr: "À partir de 45 ans, l'âge ne donne plus de points dans le classement d'Entrée express : les autres facteurs comptent davantage.", en: 'From age 45, age no longer gives points in the Express Entry ranking: the other factors matter more.' },
        sibling: { fr: 'Un frère ou une sœur citoyen ou résident permanent au Canada peut donner des points supplémentaires.', en: 'A brother or sister who is a Canadian citizen or permanent resident can add points.' },
        funds: { fr: "Sans offre d'emploi valide, une preuve de fonds est demandée : prévoyez cette épargne.", en: 'Without a valid job offer, proof of funds is required: plan for these savings.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc' || !expAtLeast1(p) || p.expType === 'other') return null;
        var r = { score: 35, why: ['skilled'], notes: [] };
        r.score += p.exp === '3+' ? 15 : 10;
        if (lang(p) === 3) { r.score += 15; r.why.push('langOK'); } else if (lang(p) === 2) r.notes.push('langUp'); else { r.score -= 15; r.notes.push('langUp'); }
        r.score += { secondary: -5, bachelor: 5, master: 8, phd: 8 }[p.edu] || 0;
        r.score += ageScore(p, 10, 6, 0, -12);
        if (p.age === '45+') r.notes.push('age45');
        r.score += goalScore(p, { pr: 10, work: 3, study: -5, family: -5, business: -10 });
        if (p.fr === 3) r.notes.push('frBonus');
        if (has(p.ties, 'sibling')) r.notes.push('sibling');
        if (p.funds === 'lt10' && p.offer !== 'yes' && p.where === 'out') r.notes.push('funds');
        return r;
      }
    },
    {
      id: 'ee-cec', link: LINKS.expressEntry,
      name: { fr: 'Entrée express : Expérience canadienne', en: 'Express Entry: Canadian Experience Class' },
      summary: { fr: "Résidence permanente pour les personnes qui ont déjà une expérience de travail qualifié au Canada, par Entrée express.", en: "Permanent residence for people who already have skilled work experience in Canada, through Express Entry." },
      conditions: {
        fr: ["Au moins 1 an d'expérience de travail qualifiée (TEER 0 à 3) au Canada, à temps plein ou l'équivalent, au cours des 3 dernières années, avec une autorisation de travail.",
             'Un niveau de langue minimal selon l’emploi : NCLC/CLB 7 (TEER 0 et 1) ou 5 (TEER 2 et 3), attesté par un test reconnu.',
             "Prévoir de vivre hors du Québec. Le travail fait pendant des études à temps plein ou comme travailleur autonome ne compte pas."],
        en: ['At least 1 year of skilled work experience (TEER 0 to 3) in Canada, full-time or equivalent, in the last 3 years, with work authorization.',
             'A minimum language level depending on the job: CLB/NCLC 7 (TEER 0 and 1) or 5 (TEER 2 and 3), shown by an approved test.',
             'Plan to live outside Québec. Work done while studying full-time or while self-employed does not count.']
      },
      texts: {
        canExp: { fr: "Vous avez déjà au moins 1 an d'expérience de travail au Canada : c'est la base de ce programme.", en: 'You already have at least 1 year of work experience in Canada: that is the basis of this program.' },
        canExpSoon: { fr: "Vous travaillez déjà au Canada : une fois 1 an d'expérience qualifiée atteint, ce programme peut s'ouvrir.", en: 'You already work in Canada: once you reach 1 year of skilled experience, this program may open up.' },
        studentLater: { fr: 'Après vos études, une expérience de travail qualifiée au Canada (par exemple avec un permis postdiplôme) peut mener à ce programme.', en: 'After your studies, skilled work experience in Canada (for example on a post-graduation permit) can lead to this program.' },
        frBonus: FR_BONUS
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc') return null;
        var r = { score: 0, why: [], notes: [] };
        if (expInCanada(p) && expAtLeast1(p) && p.expType !== 'other') {
          r.score = 50 + (lang(p) >= 2 ? 15 : 0) + (lang(p) === 3 ? 10 : 0);
          r.why.push('canExp');
        } else if (expInCanada(p) && p.exp === 'lt1' && p.expType !== 'other') {
          r.score = 22; r.why.push('canExpSoon');
        } else if (p.where === 'in' && p.status === 'student') {
          r.score = 18; r.why.push('studentLater');
        } else return null;
        r.score += goalScore(p, { pr: 15, work: 3 });
        if (p.fr === 3) r.notes.push('frBonus');
        return r;
      }
    },
    {
      id: 'ee-fst', link: LINKS.expressEntry,
      name: { fr: 'Entrée express : Travailleurs de métiers spécialisés', en: 'Express Entry: Federal Skilled Trades Program' },
      summary: { fr: "Résidence permanente pour les gens de métier qualifiés, par Entrée express.", en: "Permanent residence for qualified tradespeople, through Express Entry." },
      conditions: {
        fr: ["Au moins 2 ans d'expérience à temps plein (ou l'équivalent) dans un métier spécialisé admissible, au cours des 5 dernières années.",
             "Une offre d'emploi à temps plein d'au moins 1 an, ou un certificat de qualification délivré par une province ou un territoire.",
             "Un niveau NCLC/CLB 5 à l'oral et 4 à l'écrit, attesté par un test reconnu. Prévoir de vivre hors du Québec."],
        en: ['At least 2 years of full-time (or equivalent) work in an eligible skilled trade in the last 5 years.',
             'A full-time job offer of at least 1 year, or a certificate of qualification from a province or territory.',
             'CLB/NCLC 5 for speaking and listening and 4 for reading and writing, shown by an approved test. Plan to live outside Québec.']
      },
      texts: {
        trade: { fr: 'Vous indiquez une expérience dans un métier spécialisé.', en: 'You report experience in a skilled trade.' },
        offer: { fr: "Votre offre d'emploi peut répondre à l'une des conditions.", en: 'Your job offer may meet one of the requirements.' },
        twoYears: { fr: "Il faut au moins 2 ans d'expérience dans le métier : vérifiez que vous les avez.", en: 'You need at least 2 years of experience in the trade: check that you have them.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc' || p.expType !== 'trade' || !expAtLeast1(p)) return null;
        var r = { score: 40, why: ['trade'], notes: [] };
        if (p.exp === '3+') r.score += 10; else r.notes.push('twoYears');
        if (p.offer === 'yes') { r.score += 10; r.why.push('offer'); }
        if (lang(p) >= 2) r.score += 5;
        r.score += goalScore(p, { pr: 10 });
        return r;
      }
    },
    {
      id: 'pnp', link: LINKS.pnp,
      name: { fr: 'Programmes des candidats des provinces (PCP)', en: 'Provincial Nominee Programs (PNP)' },
      summary: { fr: "Les provinces et territoires (hors Québec) sélectionnent des candidats selon leurs besoins, en vue de la résidence permanente.", en: "Provinces and territories (outside Québec) select candidates based on their needs, toward permanent residence." },
      conditions: {
        fr: ['Chaque province ou territoire participant fixe ses propres volets, critères et périodes d’ouverture.',
             "Beaucoup de volets demandent un lien avec la province (offre d'emploi, travail ou études sur place) ; certains visent des professions en demande ou les francophones.",
             'Une nomination par la province, puis une demande de résidence permanente à IRCC (certains volets passent par Entrée express).'],
        en: ['Each participating province or territory sets its own streams, criteria and intake periods.',
             'Many streams require a connection to the province (job offer, work or studies there); some target in-demand occupations or French speakers.',
             'A nomination by the province, then a permanent residence application to IRCC (some streams go through Express Entry).']
      },
      texts: {
        general: { fr: 'Hors du Québec, chaque province a ses propres voies vers la résidence permanente.', en: 'Outside Québec, each province has its own pathways to permanent residence.' },
        offer: { fr: "Votre offre d'emploi au Canada peut ouvrir l'accès à certains volets provinciaux.", en: 'Your job offer in Canada may open access to some provincial streams.' },
        canExp: { fr: 'Votre expérience de travail au Canada est souvent prise en compte par les provinces.', en: 'Your work experience in Canada is often taken into account by the provinces.' },
        frStreams: { fr: 'Certaines provinces ont des volets ou des invitations pour les candidats francophones.', en: 'Some provinces have streams or invitations for French-speaking candidates.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc') return null;
        var r = { score: 25, why: [], notes: [] };
        if (p.offer === 'yes') { r.score += 15; r.why.push('offer'); }
        if (expInCanada(p)) { r.score += 10; r.why.push('canExp'); }
        if (!r.why.length) r.why.push('general');
        if (p.fr >= 2) { r.score += 5; r.notes.push('frStreams'); }
        if (p.province === 'out' && p.provinceName && p.provinceName !== 'undecided') r.score += 5;
        if (p.exp === 'none') r.score -= 10;
        r.score += goalScore(p, { pr: 10, work: 3 });
        return r;
      }
    },
    {
      id: 'qc-pstq', link: LINKS.quebec,
      name: { fr: 'Québec : Programme de sélection des travailleurs qualifiés (PSTQ)', en: 'Québec: Skilled Worker Selection Program (PSTQ)' },
      summary: { fr: "Le Québec sélectionne lui-même ses travailleurs qualifiés, en vue de la résidence permanente.", en: "Québec selects its own skilled workers, toward permanent residence." },
      conditions: {
        fr: ["Le Québec choisit lui-même ses travailleurs qualifiés : déclaration d'intérêt dans Arrima, puis invitation selon les besoins du Québec.",
             'La connaissance du français est centrale ; le niveau exigé dépend du volet.',
             'Avec le Certificat de sélection du Québec (CSQ), vous présentez ensuite une demande de résidence permanente à IRCC.'],
        en: ['Québec selects its own skilled workers: an expression of interest in Arrima, then an invitation based on Québec’s needs.',
             'Knowledge of French is central; the level required depends on the stream.',
             'With the Québec Selection Certificate (CSQ), you then apply for permanent residence with IRCC.']
      },
      texts: {
        choice: { fr: 'Vous souhaitez vivre au Québec, qui a son propre processus de sélection.', en: 'You would like to live in Québec, which has its own selection process.' },
        open: { fr: "Vous n'avez pas de préférence de province : le Québec a son propre processus de sélection.", en: 'You have no provincial preference: Québec has its own selection process.' },
        stay: { fr: 'Vous êtes déjà au Canada et souhaitez rester au Québec : une expérience ou un diplôme du Québec peut être pris en compte.', en: 'You are already in Canada and want to stay in Québec: Québec experience or a Québec diploma may be taken into account.' },
        frOK: { fr: 'Votre français avancé est un atout important pour le Québec.', en: 'Your advanced French is an important asset for Québec.' },
        frUp: { fr: 'Améliorer votre français, et le faire attester par un test, renforcerait cette piste.', en: 'Improving your French, and having it certified by a test, would strengthen this pathway.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'out') return null;
        var r = { score: p.province === 'qc' ? 40 : 15, why: [], notes: [] };
        if (p.province === 'qc' && p.where === 'in' && (p.status === 'student' || p.status === 'worker')) r.why.push('stay');
        else r.why.push(p.province === 'qc' ? 'choice' : 'open');
        if (p.fr === 3) { r.score += 20; r.why.push('frOK'); } else if (p.fr === 2) { r.score += 8; r.notes.push('frUp'); } else { r.score -= 15; r.notes.push('frUp'); }
        if (expAtLeast1(p)) r.score += 5;
        if (p.edu && p.edu !== 'secondary') r.score += 5;
        r.score += goalScore(p, { pr: 10, work: 3 });
        return r;
      }
    },
    {
      id: 'mob-franco', link: LINKS.general,
      name: { fr: 'Mobilité francophone (permis de travail)', en: 'Francophone Mobility (work permit)' },
      summary: { fr: "Permis de travail pour les francophones qui ont une offre d'emploi hors du Québec.", en: "Work permit for French speakers with a job offer outside Québec." },
      conditions: {
        fr: ["Un permis de travail pour un emploi hors du Québec, sans étude d'impact sur le marché du travail (EIMT).",
             "Une offre d'emploi d'un employeur établi hors du Québec, qui la soumet par le Portail des employeurs d'IRCC.",
             'Un français de niveau NCLC 5 ou plus, attesté par un test reconnu (TEF Canada ou TCF Canada).'],
        en: ['A work permit for a job outside Québec, without a Labour Market Impact Assessment (LMIA).',
             'A job offer from an employer based outside Québec, submitted through IRCC’s Employer Portal.',
             'French at NCLC 5 or higher, shown by an approved test (TEF Canada or TCF Canada).']
      },
      texts: {
        fr: { fr: "Vous parlez français et n'excluez pas de vivre hors du Québec.", en: 'You speak French and do not rule out living outside Québec.' },
        offer: { fr: "Vous avez une offre d'emploi : si l'employeur est hors du Québec, ce permis peut convenir.", en: 'You have a job offer: if the employer is outside Québec, this permit may fit.' },
        needOffer: { fr: "Il vous faudra une offre d'emploi d'un employeur hors du Québec.", en: 'You will need a job offer from an employer outside Québec.' },
        stepping: STEPPING
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc' || (p.fr || 0) < 2) return null;
        var r = { score: 25 + (p.fr === 3 ? 10 : 5), why: ['fr'], notes: [] };
        if (p.offer === 'yes') { r.score += 25; r.why.push('offer'); } else r.notes.push('needOffer');
        r.score += goalScore(p, { work: 10, pr: 5 });
        if (p.goal === 'pr') r.notes.push('stepping');
        return r;
      }
    },
    {
      id: 'iec', link: LINKS.iec,
      name: { fr: 'Expérience internationale Canada (PVT, Jeunes professionnels)', en: 'International Experience Canada (Working Holiday, Young Professionals)' },
      summary: { fr: "Permis de travail temporaire pour les jeunes de certains pays partenaires.", en: "Temporary work permit for young people from certain partner countries." },
      conditions: {
        fr: ["Être citoyen d'un pays qui a un accord avec le Canada (dont la France, la Belgique, la Suisse et plusieurs autres pays européens).",
             "Avoir environ 18 à 30 ou 35 ans selon le pays ; les volets offerts (PVT, Jeunes professionnels, stage) varient aussi selon le pays.",
             'Créer un profil et recevoir une invitation lors des tirages ; le nombre de places est limité chaque année.'],
        en: ['Be a citizen of a country that has an agreement with Canada (including France, Belgium, Switzerland and several other European countries).',
             'Be roughly 18 to 30 or 35 depending on the country; the categories offered (Working Holiday, Young Professionals, internship) also vary by country.',
             'Create a profile and receive an invitation in a draw; places are limited each year.']
      },
      texts: {
        citizen: { fr: 'Votre citoyenneté et votre âge peuvent vous donner accès à ce programme.', en: 'Your citizenship and age may give you access to this program.' },
        eu: { fr: "Tous les pays de l'Union européenne n'ont pas d'accord avec le Canada : vérifiez pour le vôtre.", en: 'Not every European Union country has an agreement with Canada: check yours.' },
        age: { fr: "L'âge maximal est de 30 ans pour certains pays : vérifiez la limite pour le vôtre.", en: 'The age limit is 30 for some countries: check the limit for yours.' },
        stepping: STEPPING
      },
      match: function (p) {
        if (isPR(p) || IEC_COUNTRIES.indexOf(p.citizenship) === -1 || (p.age !== '18-29' && p.age !== '30-35')) return null;
        var r = { score: 40, why: ['citizen'], notes: [] };
        r.score += goalScore(p, { work: 15, pr: 8, study: -5, business: -5 });
        if (p.citizenship === 'eu') { r.score -= 5; r.notes.push('eu'); }
        if (p.age === '30-35') { r.score -= 5; r.notes.push('age'); }
        if (p.where === 'in' && p.status === 'worker') r.score -= 10;
        if (p.goal === 'pr') r.notes.push('stepping');
        return r;
      }
    },
    {
      id: 'study', link: LINKS.study,
      name: { fr: "Permis d'études (puis permis de travail postdiplôme)", en: 'Study permit (then post-graduation work permit)' },
      summary: { fr: "Étudier au Canada, puis, sous conditions, y travailler après le diplôme.", en: "Study in Canada, then, under conditions, work there after graduating." },
      conditions: {
        fr: ["Une lettre d'acceptation d'un établissement d'enseignement désigné (EED).",
             "Une preuve de fonds pour les frais de scolarité et la vie au Canada ; dans la plupart des cas, une lettre d'attestation de la province ; au Québec, un Certificat d'acceptation du Québec (CAQ).",
             'Après les études, un permis de travail postdiplôme est possible sous conditions (programme et établissement admissibles, langue, domaine d’études).'],
        en: ['A letter of acceptance from a designated learning institution (DLI).',
             'Proof of funds for tuition and living costs; in most cases, a provincial attestation letter; in Québec, a Québec Acceptance Certificate (CAQ).',
             'After graduating, a post-graduation work permit is possible under conditions (eligible program and institution, language, field of study).']
      },
      texts: {
        goal: { fr: 'Vous souhaitez étudier au Canada.', en: 'You would like to study in Canada.' },
        student: { fr: "Vous étudiez déjà au Canada : le permis de travail postdiplôme peut, sous conditions, vous permettre d'acquérir une expérience de travail canadienne.", en: 'You already study in Canada: the post-graduation work permit may, under conditions, let you gain Canadian work experience.' },
        young: { fr: 'Des études au Canada peuvent être une première étape, puis mener à une expérience de travail sur place.', en: 'Studying in Canada can be a first step, then lead to work experience there.' },
        general: { fr: "Des études au Canada sont une autre voie d'entrée, à tout âge.", en: 'Studying in Canada is another way in, at any age.' },
        funds: { fr: 'Une preuve de fonds importante est demandée pour un permis d’études : prévoyez ce budget.', en: 'Substantial proof of funds is required for a study permit: plan this budget.' }
      },
      match: function (p) {
        if (isPR(p)) return null;
        var r = { score: 12, why: [], notes: [] };
        if (p.goal === 'study') { r.score = 60; r.why.push('goal'); }
        else if (p.where === 'in' && p.status === 'student') { r.score = 50 + goalScore(p, { pr: 5, work: 5 }); r.why.push('student'); }
        else if (p.age === '18-29' && (p.exp === 'none' || p.exp === 'lt1')) { r.score = 25; r.why.push('young'); }
        else r.why.push('general');
        if (p.funds === 'lt10' && !(p.where === 'in' && p.status === 'student')) r.notes.push('funds');
        return r;
      }
    },
    {
      id: 'work-permit', link: LINKS.general,
      name: { fr: "Permis de travail avec offre d'emploi (EIMT ou dispense)", en: 'Employer-specific work permit (LMIA or exempt)' },
      summary: { fr: "Permis de travail lié à un employeur canadien qui vous offre un emploi.", en: "Work permit tied to a Canadian employer offering you a job." },
      conditions: {
        fr: ["Une offre d'emploi d'un employeur canadien, appuyée par une étude d'impact sur le marché du travail (EIMT) ou dispensée d'EIMT (par exemple au titre d'un accord international ou de la Mobilité francophone).",
             "Répondre aux exigences de l'emploi (diplôme, expérience, langue) ; au Québec, un Certificat d'acceptation du Québec (CAQ) est souvent nécessaire aussi.",
             'Le permis est généralement lié à cet employeur et à cet emploi.'],
        en: ['A job offer from a Canadian employer, supported by a Labour Market Impact Assessment (LMIA) or exempt from it (for example under an international agreement or Francophone Mobility).',
             'Meet the job requirements (diploma, experience, language); in Québec, a Québec Acceptance Certificate (CAQ) is often needed too.',
             'The permit is usually tied to that employer and that job.']
      },
      texts: {
        offer: { fr: "Vous avez une offre d'emploi au Canada.", en: 'You have a job offer in Canada.' },
        goal: { fr: "Vous souhaitez travailler au Canada : la plupart des permis de travail demandent d'abord une offre d'emploi.", en: 'You would like to work in Canada: most work permits first require a job offer.' },
        general: { fr: "Une offre d'emploi d'un employeur canadien est l'une des voies les plus courantes pour venir travailler au Canada.", en: 'A job offer from a Canadian employer is one of the most common ways to come and work in Canada.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p)) return null;
        if (p.offer === 'yes') return { score: 55, why: ['offer'], notes: [] };
        if (p.goal === 'work') return { score: 30, why: ['goal'], notes: [] };
        return { score: 15, why: ['general'], notes: [] };
      }
    },
    {
      id: 'family-spouse', link: LINKS.family,
      name: { fr: 'Parrainage de l’époux ou du conjoint', en: 'Spousal or partner sponsorship' },
      summary: { fr: "Un citoyen ou résident permanent peut parrainer son époux ou conjoint pour la résidence permanente.", en: "A citizen or permanent resident can sponsor their spouse or partner for permanent residence." },
      conditions: {
        fr: ['Le répondant a 18 ans ou plus et est citoyen canadien ou résident permanent (un résident permanent doit vivre au Canada).',
             'Une relation réelle : mariage, union de fait (au moins 12 mois de vie commune) ou partenaire conjugal.',
             "Le répondant s'engage à subvenir aux besoins de la personne parrainée pendant 3 ans ; au Québec, un engagement auprès du Québec s'ajoute."],
        en: ['The sponsor is 18 or older and a Canadian citizen or permanent resident (a permanent resident must live in Canada).',
             'A genuine relationship: marriage, common-law (at least 12 months living together) or conjugal partner.',
             'The sponsor undertakes to support the sponsored person for 3 years; in Québec, an undertaking with Québec is added.']
      },
      texts: {
        tie: { fr: 'Votre époux, épouse ou conjoint(e) est citoyen(ne) canadien(ne) ou résident(e) permanent(e) : il ou elle pourrait vous parrainer.', en: 'Your spouse or partner is a Canadian citizen or permanent resident: they could sponsor you.' },
        sponsor: { fr: 'Comme résident permanent vivant au Canada, vous pourriez parrainer votre époux, épouse ou conjoint(e).', en: 'As a permanent resident living in Canada, you could sponsor your spouse or partner.' }
      },
      match: function (p) {
        if (isPR(p)) return has(p.sponsor, 'spouse') ? { score: 80, why: ['sponsor'], notes: [] } : null;
        return has(p.ties, 'spouse') ? { score: 90, why: ['tie'], notes: [] } : null;
      }
    },
    {
      id: 'family-child', link: LINKS.family,
      name: { fr: "Parrainage d'un enfant à charge", en: 'Dependent child sponsorship' },
      summary: { fr: "Un citoyen ou résident permanent peut parrainer son enfant à charge pour la résidence permanente.", en: "A citizen or permanent resident can sponsor their dependent child for permanent residence." },
      conditions: {
        fr: ["Enfant à charge : en général moins de 22 ans et sans époux ni conjoint de fait (exceptions pour certains enfants plus âgés qui dépendent de leurs parents en raison d'un problème de santé).",
             'Le parent répondant est citoyen canadien ou résident permanent.',
             "Au Québec, un engagement auprès du Québec s'ajoute."],
        en: ['Dependent child: generally under 22 and without a spouse or common-law partner (exceptions for some older children who depend on their parents because of a health condition).',
             'The sponsoring parent is a Canadian citizen or permanent resident.',
             'In Québec, an undertaking with Québec is added.']
      },
      texts: {
        tie: { fr: "Votre père ou votre mère est citoyen(ne) ou résident(e) permanent(e) : si vous êtes un enfant à charge, il ou elle pourrait vous parrainer.", en: 'Your father or mother is a citizen or permanent resident: if you are a dependent child, they could sponsor you.' },
        sponsor: { fr: 'Comme résident permanent, vous pourriez parrainer votre enfant à charge.', en: 'As a permanent resident, you could sponsor your dependent child.' }
      },
      match: function (p) {
        if (isPR(p)) return has(p.sponsor, 'child') ? { score: 75, why: ['sponsor'], notes: [] } : null;
        return has(p.ties, 'parent') && (p.age === 'u18' || p.age === '18-29') ? { score: 60, why: ['tie'], notes: [] } : null;
      }
    },
    {
      id: 'family-parents', link: LINKS.family,
      name: { fr: 'Parrainage des parents et grands-parents', en: 'Parents and grandparents sponsorship' },
      summary: { fr: "Un citoyen ou résident permanent peut parrainer ses parents et grands-parents pour la résidence permanente.", en: "A citizen or permanent resident can sponsor their parents and grandparents for permanent residence." },
      conditions: {
        fr: ['Le Programme des parents et des grands-parents fonctionne par invitations, avec un nombre de places limité ; le répondant doit démontrer un revenu minimum sur plusieurs années.',
             'Au Québec, des règles et un engagement propres au Québec s’appliquent au parrainage.'],
        en: ['The Parents and Grandparents Program works by invitation, with limited places; the sponsor must show a minimum income over several years.',
             'In Québec, Québec’s own rules and undertaking apply to sponsorship.']
      },
      texts: {
        tie: { fr: "Votre enfant est citoyen(ne) ou résident(e) permanent(e) : il ou elle pourrait vous parrainer.", en: 'Your child is a citizen or permanent resident: they could sponsor you.' },
        sponsor: { fr: 'Comme résident permanent, vous pourriez parrainer vos parents ou grands-parents.', en: 'As a permanent resident, you could sponsor your parents or grandparents.' }
      },
      match: function (p) {
        if (isPR(p)) return has(p.sponsor, 'parents') ? { score: 75, why: ['sponsor'], notes: [] } : null;
        return has(p.ties, 'child') ? { score: 50, why: ['tie'], notes: [] } : null;
      }
    },
    {
      id: 'family-general', link: LINKS.family,
      name: { fr: 'Parrainage familial', en: 'Family sponsorship' },
      summary: { fr: "Certains membres de la famille d'un citoyen ou résident permanent peuvent être parrainés.", en: "Some family members of a citizen or permanent resident can be sponsored." },
      conditions: {
        fr: ['Un citoyen canadien ou un résident permanent peut parrainer certains membres de sa famille : époux ou conjoint, enfants à charge, parents et grands-parents (et, plus rarement, d’autres proches).',
             "Le répondant s'engage à subvenir aux besoins de la personne parrainée pendant une durée fixée par la loi.",
             "Au Québec, un engagement auprès du Québec s'ajoute."],
        en: ['A Canadian citizen or permanent resident can sponsor certain family members: spouse or partner, dependent children, parents and grandparents (and, more rarely, other relatives).',
             'The sponsor undertakes to support the sponsored person for a period set by law.',
             'In Québec, an undertaking with Québec is added.']
      },
      texts: {
        pr: { fr: 'Comme résident permanent, vous pourrez parrainer certains proches si votre situation change.', en: 'As a permanent resident, you may sponsor certain relatives if your situation changes.' },
        noTie: { fr: 'Vous souhaitez rejoindre un proche : seuls certains liens familiaux permettent un parrainage.', en: 'You would like to join a relative: only certain family ties allow sponsorship.' }
      },
      match: function (p) {
        if (isPR(p)) return has(p.sponsor, 'none') || !(p.sponsor || []).length ? { score: 20, why: ['pr'], notes: [] } : null;
        var tie = has(p.ties, 'spouse') || has(p.ties, 'child') || has(p.ties, 'parent');
        return p.goal === 'family' && !tie ? { score: 30, why: ['noTie'], notes: [] } : null;
      }
    },
    {
      id: 'pilots', link: LINKS.general,
      name: { fr: "Programmes pilotes d'immigration dans les communautés francophones et rurales", en: 'Francophone and Rural Community Immigration Pilots' },
      summary: { fr: "Programmes pilotes vers la résidence permanente pour des travailleurs qui s'installent dans certaines communautés.", en: "Pilot programs toward permanent residence for workers settling in certain communities." },
      conditions: {
        fr: ["Une offre d'emploi d'un employeur désigné dans une communauté participante, hors du Québec, puis une recommandation de la communauté.",
             'Volet francophone : un français de niveau NCLC 5 ou plus ; volet rural : un niveau de langue selon l’emploi. Des exigences d’expérience, d’études et de fonds s’appliquent.',
             'La liste des communautés et les conditions sont fixées par IRCC et peuvent changer.'],
        en: ['A job offer from a designated employer in a participating community outside Québec, then a recommendation from the community.',
             'Francophone pilot: French at NCLC 5 or higher; rural pilot: a language level depending on the job. Experience, education and funds requirements apply.',
             'The list of communities and the requirements are set by IRCC and may change.']
      },
      texts: {
        fr: { fr: 'Vous parlez français : ces programmes visent des communautés hors du Québec, souvent hors des grandes villes.', en: 'You speak French: these programs target communities outside Québec, often outside large cities.' },
        general: { fr: 'Ces programmes visent à attirer des travailleurs dans des communautés plus petites, hors du Québec.', en: 'These programs aim to attract workers to smaller communities outside Québec.' },
        offer: { fr: "Votre offre d'emploi pourrait compter si l'employeur est désigné dans une communauté participante.", en: 'Your job offer could count if the employer is designated in a participating community.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc' || p.provinceName === 'terr') return null;
        var r = { score: 15, why: [], notes: [] };
        if (p.fr >= 2) { r.score += 10; r.why.push('fr'); } else r.why.push('general');
        if (p.offer === 'yes') { r.score += 10; r.why.push('offer'); }
        if (expAtLeast1(p)) r.score += 5;
        r.score += goalScore(p, { pr: 5 });
        return r;
      }
    },
    {
      id: 'atlantic', link: LINKS.general,
      name: { fr: "Programme d'immigration au Canada atlantique", en: 'Atlantic Immigration Program' },
      summary: { fr: "Résidence permanente pour les travailleurs embauchés par un employeur désigné des provinces de l'Atlantique.", en: "Permanent residence for workers hired by a designated employer in the Atlantic provinces." },
      conditions: {
        fr: ["Une offre d'emploi d'un employeur désigné au Nouveau-Brunswick, en Nouvelle-Écosse, à l'Île-du-Prince-Édouard ou à Terre-Neuve-et-Labrador.",
             "Une recommandation de la province, au moins 1 an d'expérience de travail (sauf certains diplômés de la région) et un niveau de langue minimal selon l'emploi.",
             "Un diplôme au moins équivalent au secondaire canadien et des fonds suffisants, sauf si vous travaillez déjà au Canada."],
        en: ['A job offer from a designated employer in New Brunswick, Nova Scotia, Prince Edward Island or Newfoundland and Labrador.',
             'A provincial endorsement, at least 1 year of work experience (except some graduates of the region) and a minimum language level depending on the job.',
             'At least the equivalent of a Canadian high school diploma and enough funds, unless you already work in Canada.']
      },
      texts: {
        province: { fr: 'Vous envisagez de vivre dans une province de l’Atlantique.', en: 'You are considering living in an Atlantic province.' },
        open: { fr: "Vous êtes ouvert à plusieurs provinces : les provinces de l'Atlantique ont leur propre programme.", en: 'You are open to several provinces: the Atlantic provinces have their own program.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.province === 'qc') return null;
        var r;
        if (ATLANTIC.indexOf(p.provinceName) !== -1) r = { score: 35, why: ['province'], notes: [] };
        else if (p.province === 'any' || p.provinceName === 'undecided') r = { score: 12, why: ['open'], notes: [] };
        else return null;
        if (p.offer === 'yes') r.score += 15;
        if (expAtLeast1(p)) r.score += 5;
        r.score += goalScore(p, { pr: 5 });
        return r;
      }
    },
    {
      id: 'business', link: LINKS.startup,
      name: { fr: "Entrepreneurs : Visa pour démarrage d'entreprise et volets provinciaux", en: 'Entrepreneurs: Start-up Visa and provincial streams' },
      summary: { fr: "Voies d'immigration pour les entrepreneurs qui veulent créer ou reprendre une entreprise.", en: "Immigration pathways for entrepreneurs who want to start or take over a business." },
      conditions: {
        fr: ["Visa pour démarrage d'entreprise : une entreprise innovante soutenue par une organisation désignée, un niveau NCLC/CLB 5 et des fonds suffisants.",
             'Volets « entrepreneurs » des provinces et programmes d’affaires du Québec : avoir net, investissement et expérience de gestion exigés, souvent élevés.',
             'Ces programmes et leurs règles de réception des demandes changent souvent : certains sont suspendus ou plafonnés. Vérifiez leur état avant toute démarche.'],
        en: ['Start-up Visa: an innovative business supported by a designated organization, CLB/NCLC 5 and enough funds.',
             'Provincial entrepreneur streams and Québec business programs: net worth, investment and management experience requirements, often high.',
             'These programs and their intake rules change often: some are paused or capped. Check their status before taking any step.']
      },
      texts: {
        goal: { fr: 'Vous souhaitez créer ou reprendre une entreprise au Canada.', en: 'You would like to start or buy a business in Canada.' },
        funds: { fr: 'Les programmes pour entrepreneurs demandent en général des fonds importants.', en: 'Entrepreneur programs usually require substantial funds.' }
      },
      match: function (p) {
        if (isPR(p) || !adult(p) || p.goal !== 'business') return null;
        var r = { score: 55, why: ['goal'], notes: [] };
        if (p.funds === '100+') r.score += 10; else r.notes.push('funds');
        return r;
      }
    }
  ];

  /* 5. Points à renforcer : au plus 4, dans cet ordre. `id` sert au courriel des résultats (api/resultats.php). */
  var tips = [
    { id: 'test', when: function (p) { return notPR(p) && p.tests === 'no'; },
      fr: "Passer un test de langue reconnu (TEF Canada ou TCF Canada en français ; IELTS General Training, CELPIP ou PTE Core en anglais) : la plupart des programmes demandent des résultats de moins de 2 ans.",
      en: 'Take an approved language test (TEF Canada or TCF Canada for French; IELTS General Training, CELPIP or PTE Core for English): most programs require results less than 2 years old.' },
    { id: 'frAsset', when: function (p) { return notPR(p) && p.fr === 3 && outsideQC(p); },
      fr: "Faire valoir votre français : à NCLC 7 ou plus, il peut donner des points supplémentaires dans Entrée express et l'accès aux invitations ciblées sur la connaissance du français.",
      en: 'Make the most of your French: at NCLC 7 or higher, it can add Express Entry points and give access to invitation rounds for French-language proficiency.' },
    { id: 'fr7', when: function (p) { return notPR(p) && p.fr === 2; },
      fr: 'Viser un français de niveau NCLC 7 : c’est un atout pour Entrée express et pour les programmes francophones, et le Québec y accorde une grande place.',
      en: 'Aim for French at NCLC 7: it is an asset for Express Entry and francophone programs, and Québec gives it a central place.' },
    { id: 'learnFr', when: function (p) { return notPR(p) && p.province === 'qc' && (p.fr || 0) <= 1; },
      fr: 'Apprendre le français : il est au cœur de la sélection des travailleurs par le Québec.',
      en: 'Learn French: it is at the heart of Québec’s selection of workers.' },
    { id: 'clb7', when: function (p) { return notPR(p) && lang(p) <= 2; },
      fr: 'Viser le niveau NCLC/CLB 7 dans au moins une langue officielle : c’est le minimum de plusieurs programmes fédéraux.',
      en: 'Aim for CLB/NCLC 7 in at least one official language: it is the minimum for several federal programs.' },
    { id: 'english', when: function (p) { return notPR(p) && (p.en || 0) <= 1 && p.fr === 3 && outsideQC(p); },
      fr: "Travailler votre anglais : une seconde langue officielle peut ajouter des points dans Entrée express et facilite l'emploi hors du Québec.",
      en: 'Work on your English: a second official language can add Express Entry points and helps with jobs outside Québec.' },
    { id: 'diplomas', when: function (p) { return notPR(p) && p.where === 'out' && ['college', 'bachelor', 'master', 'phd'].indexOf(p.edu) !== -1; },
      fr: 'Faire évaluer vos diplômes étrangers : évaluation des diplômes d’études (EDE) pour Entrée express, ou évaluation comparative pour le Québec.',
      en: 'Have your foreign diplomas assessed: an educational credential assessment (ECA) for Express Entry, or a comparative evaluation for Québec.' },
    { id: 'experience', when: function (p) { return notPR(p) && adult(p) && (p.exp === 'none' || p.exp === 'lt1'); },
      fr: "Acquérir au moins 1 an d'expérience de travail qualifiée à temps plein : c'est une condition de nombreux programmes.",
      en: 'Gain at least 1 year of full-time skilled work experience: many programs require it.' },
    { id: 'teer', when: function (p) { return notPR(p) && p.expType === 'unsure'; },
      fr: 'Vérifier la catégorie TEER de votre emploi dans la Classification nationale des professions (CNP).',
      en: 'Check the TEER category of your job in the National Occupational Classification (NOC).' },
    { id: 'offer', when: function (p) { return notPR(p) && p.offer !== 'yes' && (p.goal === 'work' || p.goal === 'pr'); },
      fr: "Explorer les offres d'emploi au Canada : une offre ouvre l'accès à plusieurs voies (permis de travail, programmes provinciaux et pilotes).",
      en: 'Look into job offers in Canada: an offer opens several pathways (work permits, provincial and pilot programs).' },
    { id: 'savings', when: function (p) { return notPR(p) && p.funds === 'lt10' && p.where === 'out'; },
      fr: "Prévoir une épargne : plusieurs programmes demandent une preuve de fonds (Travailleurs qualifiés sans offre d'emploi, permis d'études).",
      en: 'Build up savings: several programs require proof of funds (Federal Skilled Workers without a job offer, study permits).' }
  ];

  window.QP_DATA = { ui: ui, steps: steps, programs: programs, tips: tips, links: LINKS, maxResults: 5, minResults: 2, maxTips: 4 };
})();
