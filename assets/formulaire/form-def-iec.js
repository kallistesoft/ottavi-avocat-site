// Questionnaire for the International Experience Canada work permits: Working Holiday (open permit, no job offer)
// and Young Professionals (employer-specific permit, job offer required). Same engine and field types as form-def.js
// (see the comment at its top). No IRCC tool reads these answers (the profile and the application are filled online
// in the client's own IRCC account), so the ids are free.
// Built from the permanent residence questionnaire's blocks (identity, contact, passport, family, activities, background,
// same IRCC wording) plus the questions specific to this program, checked on canada.ca (2026-12-24).
// Owner rule: the client never sees IRCC form names or numbers. Never ask for an IRCC account password.
(function () {
  const t = (fr, en) => ({ fr, en });
  const YN = [{ value: 'Y', label: t('Oui', 'Yes') }, { value: 'N', label: t('Non', 'No') }];
  const yes = (field) => ({ field, in: ['Y'] });
  const opts = (rows) => rows.map(([value, fr, en]) => ({ value, label: t(fr, en || fr) }));
  const NAME = { pattern: "^[A-Za-zéàèùâêîôûëïöüæçœÉÀÈÙÂÊÎÔÛËÏÖÜÆÇŒ][A-Za-zéàèùâêîôûëïöüæçœÉÀÈÙÂÊÎÔÛËÏÖÜÆÇŒ' -]*$",
    patternMsg: t('Lettres, espaces, traits d’union et apostrophes seulement, comme sur le passeport.', 'Letters, spaces, hyphens and apostrophes only, as in the passport.') };
  const yn = (id, fr, en, more) => ({ id, type: 'radio', required: true, options: YN, label: t(fr, en), ...more });
  const txt = (id, fr, en, more) => ({ id, type: 'text', required: true, label: t(fr, en), ...more });
  const area = (id, fr, en, more) => ({ id, type: 'textarea', required: true, label: t(fr, en), ...more });
  const date = (id, fr, en, more) => ({ id, type: 'date', required: true, label: t(fr, en), ...more });
  const country = (id, fr, en, more) => ({ id, type: 'select', list: 'Country', required: true, label: t(fr || 'Pays', en || 'Country'), ...more });
  const from = (more) => ({ id: 'from', type: 'month', required: true, label: t('Du (année et mois)', 'From (year and month)'), ...more });
  const to = (more) => ({ id: 'to', type: 'month', required: true, notBefore: 'from', label: t('Au (année et mois)', 'To (year and month)'), ...more });

  // IRCC province codes, shown by name.
  const PROVINCES = opts([['09', 'Alberta'], ['11', 'Colombie-Britannique', 'British Columbia'], ['02', 'Île-du-Prince-Édouard', 'Prince Edward Island'], ['07', 'Manitoba'],
    ['04', 'Nouveau-Brunswick', 'New Brunswick'], ['03', 'Nouvelle-Écosse', 'Nova Scotia'], ['64', 'Nunavut'], ['06', 'Ontario'], ['05', 'Québec', 'Quebec'], ['08', 'Saskatchewan'],
    ['01', 'Terre-Neuve-et-Labrador', 'Newfoundland and Labrador'], ['10', 'Territoires du Nord-Ouest', 'Northwest Territories'], ['12', 'Yukon']]);

  // Spouse or common-law partner: married or common-law.
  const SPOUSE = { field: 'marital', in: ['01', '03'] };
  const WITH_SPOUSE = { field: 'spouseComes', in: ['Y'] };


  const jobs = (id, who, showIf) => ({
    id, type: 'repeat', min: who ? 0 : 1, max: 20, showIf,
    label: t(`Activité${who}`, `Activity${who ? ' (spouse)' : ''}`), add: t('Ajouter une activité', 'Add an activity'),
    fields: [
      { id: 'kind', type: 'select', required: true, label: t('Type d’activité', 'Type of activity'),
        options: opts([['job', 'Emploi ou stage rémunéré', 'Job or paid internship'], ['self', 'Travail autonome', 'Self-employed'], ['study', 'Études', 'Studies'], ['search', 'Recherche d’emploi', 'Job search'], ['inactive', 'Inactivité (maladie, maternité, voyage, détention, etc.)', 'Inactivity (illness, maternity, travel, detention, etc.)']]) },
      txt('title', 'Intitulé exact du poste ou de l’activité', 'Exact job or activity title', { hint: t('« Recherche d’emploi », « Études » ou « Inactivité » pour une période sans emploi.', '“Job search”, “Studies” or “Inactivity” for a period without work.') }),
      txt('employer', 'Employeur ou établissement', 'Employer or institution', { hint: t('Intérim : le nom de l’agence. Aucun : « s.o. ».', 'Temp work: the agency’s name. None: “n/a”.') }),
      txt('city', 'Ville', 'City'),
      country('country'),
      { id: 'inactiveWhy', type: 'text', required: true, showIf: { field: 'kind', in: ['inactive'] }, label: t('Raison de l’inactivité', 'Reason for inactivity') },
      { id: 'hours', type: 'text', required: true, showIf: { field: 'kind', in: ['job', 'self'] }, label: t('Heures par semaine', 'Hours per week'), hint: t('Si c’est un forfait, précisez.', 'If it is a flat rate, say so.') },
      { id: 'current', type: 'checkbox', label: t('C’est mon activité actuelle', 'This is my current activity') },
      date('from', 'Du', 'From', { notFuture: true }),
      date('to', 'Au', 'To', { notFuture: true, notBefore: 'from', showIf: { field: 'current', notIn: ['Y'] } }),
      { id: 'salary', type: 'text', required: true, showIf: { field: 'kind', in: ['job', 'self'] }, label: t('Salaire annuel (avec la devise)', 'Annual salary (with the currency)') },
      { id: 'noc', type: 'text', showIf: { field: 'kind', in: ['job', 'self'] }, label: t('Code CNP (si vous le connaissez)', 'NOC code (if you know it)') },
      { id: 'duties', type: 'textarea', required: true, showIf: { field: 'kind', in: ['job', 'self'] }, label: t('Fonctions principales', 'Main duties') },
      { id: 'qualified', type: 'date', notFuture: true, showIf: { field: 'kind', in: ['job', 'self'] }, label: t('Date de qualification', 'Date qualified'),
        hint: t('La date où vous êtes devenu(e) qualifié(e) pour cet emploi : en pratique, celle du diplôme, de la réussite d’un concours, etc.', 'The date you became qualified for this job: in practice, that of the diploma, of passing an exam, etc.') }
    ]
  });

  // A relative: name, relationship, birth or death, occupation, birth country, citizenship, address.
  const person = (extra) => [
    txt('name', 'Prénom et nom', 'Given name and family name'),
    ...(extra || []),
    date('dob', 'Date de naissance', 'Date of birth', { notFuture: true }),
    { id: 'deceased', type: 'checkbox', label: t('Décédé(e)', 'Deceased') },
    date('dod', 'Date du décès', 'Date of death', { notFuture: true, showIf: { field: 'deceased', in: ['Y'] } }),
    txt('job', 'Profession', 'Occupation', { showIf: { field: 'deceased', notIn: ['Y'] } }),
    { id: 'birthCountry', type: 'select', list: 'CountryOfBirth', required: true, label: t('Pays de naissance', 'Country of birth') },
    { id: 'citizen', type: 'select', list: 'CountryOfCitizenship', required: true, label: t('Citoyenneté', 'Citizenship') },
    txt('address', 'Adresse actuelle', 'Current address', { showIf: { field: 'deceased', notIn: ['Y'] }, hint: t('La ville et le pays au minimum.', 'At least the city and country.') })
  ];

  const address = (p, label, showIf) => ({
    id: p, type: 'group', label, showIf,
    fields: [
      txt(p + 'Street', 'Numéro, rue, appartement', 'Number, street, apartment'),
      txt(p + 'City', 'Ville', 'City'),
      country(p + 'Country'),
      { id: p + 'Prov', type: 'select', options: PROVINCES, required: true, showIf: { field: p + 'Country', in: ['511'] }, label: t('Province', 'Province') },
      { id: p + 'Region', type: 'text', showIf: { field: p + 'Country', notIn: ['511'] }, label: t('Province, État ou région', 'Province, state or region') },
      { id: p + 'Postal', type: 'text', label: t('Code postal', 'Postal code') }
    ]
  });

  const CAT = { field: 'category', in: ['jp'] };
  const lived = (id) => ({
    id, type: 'repeat', min: 1, max: 12,
    label: t('Pays de résidence', 'Country of residence'), add: t('Ajouter un pays', 'Add a country'),
    fields: [country('country', 'Pays', 'Country'), from(), to({ required: false, hint: t('Laissez vide si vous y vivez encore.', 'Leave blank if you still live there.') }),
      { id: 'current', type: 'checkbox', label: t('J’y vis encore', 'I still live there') }]
  });

  window.OTTAVI_FORM = {
    id: 'ottavi-iec',
    version: 1,
    title: t('Permis vacances-travail et jeunes professionnels – Questionnaire', 'Working Holiday and Young Professionals – Questionnaire'),
    sections: [
      {
        id: 'projet',
        title: t('Votre projet au Canada', 'Your project in Canada'),
        lead: t('Répondez avec attention : toutes les informations doivent être strictement conformes à vos documents officiels. Ne nous donnez jamais le mot de passe de votre compte.', 'Answer carefully: every answer must match your official documents exactly. Never give us your account password.'),
        fields: [
          { id: 'category', type: 'radio', required: true, label: t('Quelle catégorie vous intéresse?', 'Which category interests you?'),
            options: opts([['pvt', 'Vacances-travail : permis ouvert, sans offre d’emploi', 'Working Holiday: open permit, no job offer'],
              ['jp', 'Jeunes professionnels : offre d’emploi au Canada liée à votre perfectionnement professionnel', 'Young Professionals: a job offer in Canada tied to your professional development'],
              ['unsure', 'Je ne sais pas encore', 'I do not know yet']]) },
          yn('hasOffer', 'Avez-vous une offre d’emploi au Canada?', 'Do you have a job offer in Canada?', { showIf: { field: 'category', in: ['pvt', 'unsure'] }, hint: t('Elle n’est pas obligatoire pour le permis Vacances-travail, mais indiquez-la si vous en avez une.', 'It is not required for the Working Holiday permit, but tell us if you have one.') }),
          { id: 'statusNote', type: 'note', text: t('Les conditions (âge, pays, nombre de places) dépendent de votre pays de citoyenneté. Me Poughon vérifie votre admissibilité avec vous.', 'The conditions (age, country, number of places) depend on your country of citizenship. Ms. Poughon will check your eligibility with you.') },
          { id: 'stage', type: 'radio', required: true, label: t('Où en êtes-vous?', 'Where are you in the process?'),
            options: opts([['none', 'Je n’ai pas encore créé de profil', 'I have not created a profile yet'],
              ['pool', 'Mon profil est dans le bassin, j’attends une invitation', 'My profile is in the pool, I am waiting for an invitation'],
              ['invited', 'J’ai reçu une invitation à présenter une demande', 'I have received an invitation to apply']]) },
          date('inviteDate', 'Date à laquelle vous avez accepté l’invitation', 'Date you accepted the invitation', { notFuture: true, showIf: { field: 'stage', in: ['invited'] },
            hint: t('Vous avez 20 jours à partir de cette date pour soumettre la demande : indiquez-la précisément.', 'You have 20 days from this date to submit the application: give it exactly.') }),
          txt('pools', 'Bassin(s) choisi(s) dans votre profil (pays et catégorie)', 'Pool(s) chosen in your profile (country and category)', { required: false, showIf: { field: 'stage', in: ['pool', 'invited'] } }),
          yn('iecBefore', 'Avez-vous déjà participé à Expérience internationale Canada (dans n’importe quelle catégorie)?', 'Have you already taken part in International Experience Canada (in any category)?'),
          txt('iecDetails', 'Année et catégorie', 'Year and category', { showIf: yes('iecBefore') }),
          yn('appliedBefore', 'Avez-vous déjà fait une autre demande auprès d’Immigration Canada (visa, permis d’études ou de travail, etc.)?', 'Have you ever made another application to Immigration Canada (visa, study or work permit, etc.)?'),
          txt('uci', 'Votre IUC (identificateur unique de client), s’il y a lieu', 'Your UCI (unique client identifier), if any', { required: false, showIf: yes('appliedBefore'), hint: t('Le numéro à 8 ou 10 chiffres sur vos documents d’immigration.', 'The 8- or 10-digit number on your immigration documents.') }),
          date('arrival', 'Date d’arrivée prévue au Canada', 'Planned date of arrival in Canada', { future: true }),
          { id: 'liveAt', type: 'text', label: t('Où comptez-vous vivre au Canada? (ville ou province, facultatif)', 'Where do you plan to live in Canada? (city or province, optional)') }
        ]
      },
      {
        id: 'identite',
        title: t('Identité', 'Identity'),
        fields: [
          { id: 'namesNote', type: 'note', text: t('Écrivez vos noms en LETTRES CAPITALES, exactement comme sur votre passeport.', 'Write your names in CAPITAL LETTERS, exactly as in your passport.') },
          txt('familyName', 'Nom de famille', 'Family name', { autocomplete: 'family-name', ...NAME }),
          txt('givenNames', 'Prénom(s)', 'Given name(s)', { required: false, autocomplete: 'given-name', ...NAME }),
          { id: 'otherNames', type: 'text', label: t('Autres noms utilisés (nom de jeune fille, alias, etc.)', 'Other names used (maiden name, alias, etc.)') },
          { id: 'sex', type: 'select', list: 'GenderMel', required: true, label: t('Sexe', 'Sex') },
          date('dob', 'Date de naissance', 'Date of birth', { notFuture: true }),
          txt('birthCity', 'Ville ou village de naissance', 'City or town of birth'),
          { id: 'birthCountry', type: 'select', list: 'CountryOfBirth', required: true, label: t('Pays de naissance', 'Country of birth') },
          { id: 'citizenship', type: 'select', list: 'CountryOfCitizenship', required: true, label: t('Citoyenneté', 'Citizenship'),
            hint: t('Le pays du passeport avec lequel vous présentez la demande.', 'The country of the passport you apply with.') },
          { id: 'citizenship2', type: 'select', list: 'CountryOfCitizenship', label: t('Autre citoyenneté (s’il y a lieu)', 'Other citizenship (if any)') },
          country('residence', 'Pays de résidence actuel', 'Current country of residence'),
          txt('motherTongue', 'Langue maternelle', 'Native language'),
          { id: 'otherLangs', type: 'text', label: t('Autres langues parlées', 'Other languages spoken') },
          { id: 'height', type: 'number', required: true, min: 50, max: 250, label: t('Taille (en cm)', 'Height (in cm)') },
          txt('eyes', 'Couleur des yeux', 'Eye colour')
        ]
      },
      {
        id: 'coordonnees',
        title: t('Coordonnées', 'Contact details'),
        fields: [
          address('mail', t('Adresse postale actuelle', 'Current mailing address')),
          yn('sameAddress', 'Votre adresse résidentielle est-elle la même que votre adresse postale?', 'Is your residential address the same as your mailing address?'),
          address('home', t('Adresse résidentielle actuelle', 'Current residential address'), { field: 'sameAddress', in: ['N'] }),
          { id: 'phone', type: 'tel', required: true, autocomplete: 'tel', label: t('Téléphone cellulaire (avec l’indicatif du pays)', 'Mobile phone (with the country code)') },
          { id: 'email', type: 'email', required: true, autocomplete: 'email', label: t('Adresse courriel', 'Email address') }
        ]
      },
      {
        id: 'adresses',
        title: t('Adresses des dix dernières années', 'Addresses of the past ten years'),
        fields: [
          { id: 'addrNote', type: 'note',
            text: t('Toutes les adresses où vous avez habité au cours des dix dernières années, ou depuis votre dix-huitième anniversaire, selon l’éventualité la plus récente. Ne laissez aucun espace vide : la plus récente en premier, sans période manquante.',
              'Every address where you have lived in the past ten years, or since your 18th birthday, whichever is more recent. Leave no gap: most recent first, with no missing period.') },
          {
            id: 'addresses', type: 'repeat', min: 1, max: 30,
            label: t('Adresse', 'Address'), add: t('Ajouter une adresse', 'Add an address'),
            fields: [
              date('since', 'Depuis quand (année, mois, jour)', 'Since when (year, month, day)', { notFuture: true }),
              { id: 'address', type: 'textarea', required: true, label: t('Adresse complète', 'Full address'),
                hint: t('Numéro, rue, appartement, ville, province, état ou région, code postal et pays.', 'Number, street, apartment, city, province, state or region, postal code and country.') }
            ]
          }
        ]
      },
      {
        id: 'documents',
        title: t('Passeport', 'Passport'),
        fields: [
          { id: 'passNote', type: 'note', text: t('Le passeport doit être valide à la date de la demande et à votre arrivée au Canada. Si votre document n’est ni en français ni en anglais, une traduction sera nécessaire.', 'The passport must be valid on the application date and when you arrive in Canada. If a document is neither in French nor in English, a translation will be needed.') },
          txt('passNo', 'Numéro de passeport', 'Passport number'),
          { id: 'passCountry', type: 'select', list: 'CountryTravelDocument', required: true, label: t('Pays de délivrance', 'Country of issue') },
          txt('passPlace', 'Lieu de délivrance', 'Place of issue'),
          date('passIssue', 'Date de délivrance', 'Issue date', { notFuture: true }),
          date('passExpiry', 'Date d’expiration', 'Expiry date', { after: 'passIssue' })
        ]
      },
      {
        id: 'famille',
        title: t('Famille', 'Family'),
        lead: t('Indiquez toute votre famille, même les personnes qui ne viennent pas au Canada avec vous.', 'List all your family, even those not coming to Canada with you.'),
        fields: [
          { id: 'marital', type: 'select', list: 'MaritalStatus', required: true, label: t('État civil', 'Marital status') },
          {
            id: 'spouse', type: 'group', label: t('Votre époux(se) ou conjoint(e) de fait', 'Your spouse or common-law partner'), showIf: SPOUSE,
            fields: [
              txt('spFamily', 'Nom de famille', 'Family name', NAME),
              txt('spGiven', 'Prénom(s)', 'Given name(s)', { required: false, ...NAME }),
              date('spDob', 'Date de naissance', 'Date of birth', { notFuture: true }),
              txt('spJob', 'Profession', 'Occupation'),
              { id: 'spBirthCountry', type: 'select', list: 'CountryOfBirth', required: true, label: t('Pays de naissance', 'Country of birth') },
              { id: 'spCitizen', type: 'select', list: 'CountryOfCitizenship', required: true, label: t('Citoyenneté', 'Citizenship') },
              txt('spAddress', 'Adresse actuelle', 'Current address'),
              yn('spouseComes', 'Vous accompagne-t-il ou elle au Canada?', 'Is your spouse or partner coming to Canada with you?')
            ]
          },
          {
            id: 'parents', type: 'repeat', min: 2, max: 2,
            label: t('Parent', 'Parent'), add: t('Ajouter un parent', 'Add a parent'),
            fields: person([{ id: 'rel', type: 'radio', required: true, label: t('Lien', 'Relationship'), options: opts([['mother', 'Mère', 'Mother'], ['father', 'Père', 'Father']]) }])
          },
          yn('childrenYN', 'Avez-vous des enfants?', 'Do you have children?'),
          {
            id: 'children', type: 'repeat', min: 1, max: 12, showIf: yes('childrenYN'),
            label: t('Enfant', 'Child'), add: t('Ajouter un enfant', 'Add a child'),
            fields: person([
              { id: 'rel', type: 'select', required: true, label: t('Lien', 'Relationship'), options: opts([['son', 'Fils', 'Son'], ['daughter', 'Fille', 'Daughter'], ['adopted', 'Enfant adopté', 'Adopted child'], ['step', 'Bel-enfant', 'Step-child']]) }
            ])
          },
          yn('siblingsYN', 'Avez-vous des frères ou sœurs (y compris demi-frères et demi-sœurs)?', 'Do you have brothers or sisters (including half-brothers and half-sisters)?'),
          {
            id: 'siblings', type: 'repeat', min: 1, max: 15, showIf: yes('siblingsYN'),
            label: t('Frère ou sœur', 'Brother or sister'), add: t('Ajouter un frère ou une sœur', 'Add a brother or sister'),
            fields: person([
              { id: 'rel', type: 'select', required: true, label: t('Lien', 'Relationship'), options: opts([['brother', 'Frère', 'Brother'], ['sister', 'Sœur', 'Sister'], ['half-brother', 'Demi-frère', 'Half-brother'], ['half-sister', 'Demi-sœur', 'Half-sister']]) }
            ])
          }
        ]
      },
      {
        id: 'parcours',
        title: t('Études et activités', 'Studies and activities'),
        lead: t('Toutes vos activités depuis 10 ans (ou depuis vos 18 ans), la plus récente en premier : emplois rémunérés ou non, stages, études, recherche d’emploi, inactivité. Aucune période ne doit manquer.', 'All your activities over the past 10 years (or since you turned 18), most recent first: paid or unpaid jobs, internships, studies, job search, inactivity. No period may be missing.'),
        fields: [
          { id: 'eduLevel', type: 'select', required: true, label: t('Plus haut niveau d’études atteint', 'Highest level of education'),
            options: opts([['secondary', 'Études secondaires', 'Secondary school'], ['trade', 'Formation professionnelle ou technique', 'Vocational or technical training'], ['bachelor', 'Licence ou baccalauréat', 'Bachelor’s degree'],
              ['master', 'Master ou maîtrise', 'Master’s degree'], ['doctorate', 'Doctorat', 'Doctorate'], ['other', 'Autre', 'Other']]) },
          txt('eduField', 'Domaine d’études et intitulé du diplôme', 'Field of study and name of the diploma'),
          { id: 'eduYear', type: 'number', required: true, min: 1980, max: 2040, label: t('Année d’obtention (ou prévue)', 'Year obtained (or expected)') },
          jobs('jobs', '')
        ]
      },
      {
        id: 'offre',
        title: t('Offre d’emploi au Canada', 'Job offer in Canada'),
        fields: [
          { id: 'offerNone', type: 'note', showIf: { field: 'hasOffer', in: ['N'] }, text: t('Vous n’avez pas d’offre d’emploi : cette section ne vous concerne pas, passez à la suivante.', 'You have no job offer: this section does not apply to you, go to the next one.') },
          { id: 'offerBox', type: 'group', label: t('Votre offre d’emploi', 'Your job offer'), showIf: [CAT, { field: 'hasOffer', in: ['Y'] }],
            fields: [
              { id: 'offerNote', type: 'note', text: t('Pour la catégorie Jeunes professionnels, l’offre est obligatoire et l’emploi doit être rémunéré, contribuer à votre perfectionnement professionnel et respecter les normes d’emploi de la province.', 'For the Young Professionals category, the offer is required and the job must be paid, contribute to your professional development and meet the province’s employment standards.') },
            txt('employer', 'Nom de l’employeur', 'Employer’s name'),
            txt('employerContact', 'Personne-ressource (nom et poste)', 'Contact person (name and position)'),
            { id: 'employerEmail', type: 'email', required: true, label: t('Courriel de l’employeur', 'Employer’s email') },
            { id: 'employerPhone', type: 'tel', label: t('Téléphone de l’employeur', 'Employer’s phone') },
            txt('workplace', 'Adresse du lieu de travail (ville et province au minimum)', 'Workplace address (at least the city and province)'),
            txt('jobTitle', 'Intitulé exact du poste', 'Exact job title'),
            date('jobStart', 'Date de début prévue', 'Planned start date', { future: true }),
            date('jobEnd', 'Date de fin prévue', 'Planned end date', { required: false, after: 'jobStart' }),
            { id: 'wage', type: 'text', required: true, label: t('Salaire (montant, devise et période : par heure, par mois, par an)', 'Pay (amount, currency and period: per hour, month or year)') },
            { id: 'jobHours', type: 'number', required: true, min: 1, max: 80, label: t('Heures par semaine', 'Hours per week') },
            area('jobDuties', 'Principales fonctions', 'Main duties'),
            area('jobGrowth', 'En quoi cet emploi contribue-t-il à votre perfectionnement professionnel?', 'How does this job contribute to your professional development?'),
            yn('jobPaid', 'Serez-vous salarié(e) de cet employeur, et non travailleur autonome?', 'Will you be an employee of this employer, not self-employed?'),
            yn('offerFiled', 'Votre employeur a-t-il déjà déposé l’offre d’emploi et payé les frais de conformité de l’employeur?', 'Has your employer already filed the job offer and paid the employer compliance fee?'),
            txt('offerNo', 'Numéro d’offre d’emploi', 'Job offer number', { showIf: yes('offerFiled'), pattern: '^[Aa][0-9]{7}$',
              patternMsg: t('La lettre A suivie de 7 chiffres, par exemple A1234567.', 'The letter A followed by 7 digits, for example A1234567.'),
              hint: t('Votre employeur vous le remet une fois l’offre déposée.', 'Your employer gives it to you once the offer is filed.') })
            ]
          }
        ]
      },
      {
        id: 'voyages',
        title: t('Voyages des dix dernières années', 'Travel in the past ten years'),
        fields: [
          yn('travelYN',
            'Vous et, s’il y a lieu, les membres de votre famille avez-vous voyagé hors de votre pays d’origine ou de résidence au cours des dix dernières années (ou depuis votre 18e anniversaire, s’il a eu lieu il y a moins de dix ans)?',
            'Have you and, if applicable, your family members travelled outside your country of origin or residence in the past ten years (or since your 18th birthday, if it was less than ten years ago)?'),
          { id: 'travelNote', type: 'note', showIf: { field: 'travelYN', in: ['Y'] },
            text: t('Incluez tous les voyages : tourisme, affaires, formation, etc. Un voyage par ligne.', 'Include every trip: tourism, business, training, etc. One trip per entry.') },
          {
            id: 'trips', type: 'repeat', min: 1, max: 80, showIf: { field: 'travelYN', in: ['Y'] },
            label: t('Voyage', 'Trip'), add: t('Ajouter un voyage', 'Add a trip'),
            fields: [
              txt('who', 'Qui a voyagé?', 'Who travelled?', { hint: t('« Moi », ou le prénom et le nom du membre de la famille.', '“Me”, or the family member’s first and last name.') }),
              date('from', 'De (année, mois, jour)', 'From (year, month, day)', { notFuture: true }),
              date('to', 'À (année, mois, jour)', 'To (year, month, day)', { notFuture: true, notBefore: 'from' }),
              { id: 'country', type: 'select', list: 'Country', required: true, label: t('Pays de la visite', 'Country visited') },
              txt('city', 'Ville ou région de la visite', 'City or region visited'),
              txt('purpose', 'Objet du voyage', 'Purpose of the trip', { hint: t('Par exemple : tourisme, affaires, formation, visite à la famille.', 'For example: tourism, business, training, visiting family.') })
            ]
          }
        ]
      },
      {
        id: 'prealables',
        title: t('Avant votre arrivée au Canada', 'Before you arrive in Canada'),
        fields: [
          { id: 'fundsNote', type: 'note', text: t('Il faut avoir au moins 2 500 $ CA à votre arrivée, prouvés par un relevé bancaire récent (daté d’au plus une semaine avant le départ), et une assurance maladie couvrant tout le séjour, rapatriement compris.', 'You need at least CAD 2,500 on arrival, shown by a recent bank statement (dated no more than one week before departure), and health insurance covering the whole stay, including repatriation.') },
          yn('funds', 'Disposez-vous, ou disposerez-vous avant votre départ, d’au moins 2 500 $ CA?', 'Do you have, or will you have before you leave, at least CAD 2,500?'),
          { id: 'insurance', type: 'radio', required: true, label: t('Assurance maladie pour toute la durée du séjour, rapatriement compris', 'Health insurance for the whole stay, including repatriation'),
            options: opts([['Y', 'Oui, je l’ai déjà', 'Yes, I already have it'], ['soon', 'Pas encore, je vais la souscrire', 'Not yet, I will take it out'], ['N', 'Non', 'No']]) },
          { id: 'livedNote', type: 'note', text: t('Un certificat de police est généralement demandé pour chaque pays où vous avez vécu au moins six mois de suite depuis vos 18 ans. Me Poughon vous dira lesquels demander.', 'A police certificate is usually required for each country where you lived for at least six months in a row since you turned 18. Ms. Poughon will tell you which ones to request.') },
          lived('livedCountries'),
          { id: 'policeDone', type: 'radio', required: true, label: t('Avez-vous déjà obtenu des certificats de police?', 'Have you already obtained police certificates?'),
            options: opts([['Y', 'Oui', 'Yes'], ['N', 'Non', 'No'], ['partial', 'Seulement certains', 'Only some']]) },
          yn('medJob', 'Prévoyez-vous de travailler dans la santé, l’enseignement, la garde d’enfants ou les soins aux aînés?', 'Do you plan to work in health care, teaching, child care or senior care?'),
          yn('medStay', 'Avez-vous séjourné six mois ou plus dans un autre pays que le vôtre au cours des douze derniers mois?', 'Have you stayed six months or more in a country other than your own in the past twelve months?',
            { hint: t('Me Poughon vérifiera si un examen médical est nécessaire.', 'Ms. Poughon will check whether a medical exam is needed.') }),
          yn('medDone', 'Avez-vous déjà passé un examen médical d’immigration pour le Canada?', 'Have you already had an immigration medical exam for Canada?'),
          date('medDate', 'Date de l’examen médical', 'Date of the medical exam', { notFuture: true, showIf: yes('medDone') }),
          yn('bioBefore', 'Avez-vous déjà donné vos empreintes digitales et votre photo à Immigration Canada (demande de visa, de permis ou d’études)?', 'Have you already given your fingerprints and photo to Immigration Canada (visa, permit or study application)?'),
          txt('bioYear', 'En quelle année?', 'In what year?', { showIf: yes('bioBefore') })
        ]
      },
      {
        id: 'antecedents',
        title: t('Antécédents', 'Background'),
        lead: t('Répondez à chaque question. Me Poughon est tenue au secret professionnel.', 'Answer every question. Ms. Poughon is bound by professional secrecy.'),
        fields: [
          { id: 'bgWho', type: 'note', text: t('Les questions de santé concernent vous et les membres de votre famille.', 'The health questions cover you and your family members.') },
          yn('tb', 'Au cours des 2 dernières années, vous ou un membre de votre famille avez-vous eu la tuberculose pulmonaire ou été en contact étroit avec une personne qui l’a?', 'In the past 2 years, have you or a family member had tuberculosis of the lungs or been in close contact with someone who has it?'),
          yn('illness', 'Vous ou un membre de votre famille avez-vous une maladie grave, ou un trouble physique ou mental qui nécessiterait des services sociaux ou de santé autres que des médicaments?', 'Do you or a family member have a serious illness, or a physical or mental disorder that would require social or health services other than medication?'),
          yn('crimeCanada', 'Avez-vous déjà été reconnu(e) coupable d’un crime ou d’une infraction au Canada pour lequel vous n’avez pas obtenu de pardon?', 'Have you ever been convicted of a crime or offence in Canada for which you were not pardoned?'),
          yn('crimeAbroad', 'Avez-vous déjà été reconnu(e) coupable, ou êtes-vous accusé(e), poursuivi(e) ou visé(e) par une procédure judiciaire, pour un crime ou une infraction dans un autre pays?', 'Have you ever been convicted of, or are you charged with, on trial for or party to proceedings for, a crime or offence in another country?'),
          yn('asylum', 'Avez-vous déjà demandé l’asile au Canada, dans un bureau des visas canadien, dans un autre pays ou auprès du HCR?', 'Have you ever made a refugee claim in Canada, at a Canadian visa office, in another country or with the UNHCR?'),
          yn('refusedVisa', 'Vous a-t-on déjà refusé le statut de réfugié, un visa d’immigrant ou de résident permanent (y compris un CSQ ou une désignation provinciale), un visa de visiteur ou de résident temporaire, pour le Canada ou un autre pays?', 'Have you ever been refused refugee status, an immigrant or permanent resident visa (including a CSQ or a provincial nomination), or a visitor or temporary resident visa, for Canada or any other country?'),
          yn('refusedEntry', 'Vous a-t-on déjà refusé l’entrée au Canada ou dans un autre pays, ou ordonné de quitter le Canada ou un autre pays?', 'Have you ever been refused entry to, or ordered to leave, Canada or any other country?'),
          yn('genocide', 'Avez-vous participé à un acte de génocide, à un crime de guerre ou à un crime contre l’humanité?', 'Have you taken part in an act of genocide, a war crime or a crime against humanity?'),
          yn('violence', 'Avez-vous déjà utilisé, planifié ou prôné la lutte armée ou la violence pour atteindre des objectifs politiques, religieux ou sociaux?', 'Have you ever used, planned or advocated armed struggle or violence to reach political, religious or social objectives?'),
          yn('violentGroup', 'Avez-vous déjà été associé(e) à un groupe qui utilise ou prône, ou a utilisé ou prôné, la lutte armée ou la violence pour atteindre de tels objectifs?', 'Have you ever been associated with a group that uses or advocates, or used or advocated, armed struggle or violence to reach such objectives?'),
          yn('crimeOrg', 'Avez-vous déjà été membre d’une organisation qui se livre ou s’est livrée à des activités criminelles?', 'Have you ever been a member of an organization that is or was engaged in criminal activity?'),
          yn('detained', 'Avez-vous déjà été détenu(e), incarcéré(e) ou emprisonné(e)?', 'Have you ever been detained, incarcerated or put in jail?'),
          area('bgDetails', 'Précisions sur chaque réponse « Oui » (dates, lieux, personne concernée)', 'Details of each “Yes” answer (dates, places, person concerned)',
            { showIf: ['tb', 'illness', 'crimeCanada', 'crimeAbroad', 'asylum', 'refusedVisa', 'refusedEntry', 'genocide', 'violence', 'violentGroup', 'crimeOrg', 'detained'].map(yes) }),
          { id: 'notes', type: 'textarea', label: t('Autre chose à signaler à Me Poughon? (facultatif)', 'Anything else Ms. Poughon should know? (optional)') }
        ]
      }
    ]
  };
})();
