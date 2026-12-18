// Questionnaire « Historique des voyages et adresses »: the travel history and the address history over the
// last 10 years, for the client and, where relevant, the family members.
// Same engine and field types as form-def.js (see the comment at its top). No IRCC tool reads these answers,
// so the ids are free. Owner rule: the client never sees IRCC form names or numbers.
(function () {
  const t = (fr, en) => ({ fr, en });
  const NAME = { pattern: "^[A-Za-zéàèùâêîôûëïöüæçœÉÀÈÙÂÊÎÔÛËÏÖÜÆÇŒ][A-Za-zéàèùâêîôûëïöüæçœÉÀÈÙÂÊÎÔÛËÏÖÜÆÇŒ' -]*$",
    patternMsg: t('Lettres, espaces, traits d’union et apostrophes seulement, comme sur le passeport.', 'Letters, spaces, hyphens and apostrophes only, as in the passport.') };
  const YN = [{ value: 'Y', label: t('Oui', 'Yes') }, { value: 'N', label: t('Non', 'No') }];
  const yn = (id, fr, en, more) => ({ id, type: 'radio', required: true, options: YN, label: t(fr, en), ...more });
  const txt = (id, fr, en, more) => ({ id, type: 'text', required: true, label: t(fr, en), ...more });
  const date = (id, fr, en, more) => ({ id, type: 'date', required: true, label: t(fr, en), ...more });

  window.OTTAVI_FORM = {
    id: 'ottavi-voyages-adresses',
    version: 1,
    title: t('Historique des voyages et adresses', 'Travel and address history'),
    sections: [
      {
        id: 'identite',
        title: t('Vous', 'About you'),
        lead: t('Répondez à toutes les questions. Me Poughon est tenue au secret professionnel.', 'Answer every question. Ms. Poughon is bound by professional secrecy.'),
        fields: [
          { id: 'familyName', type: 'text', required: true, autocomplete: 'family-name', label: t('Nom de famille', 'Family name'), ...NAME },
          { id: 'givenNames', type: 'text', required: true, autocomplete: 'given-name', label: t('Prénom(s)', 'Given name(s)'), ...NAME },
          { id: 'email', type: 'email', required: true, autocomplete: 'email', label: t('Adresse courriel', 'Email address') }
        ]
      },
      {
        id: 'voyages',
        title: t('Voyages', 'Travel'),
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
        id: 'adresses',
        title: t('Adresses', 'Addresses'),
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
          },
          { id: 'notes', type: 'textarea', label: t('Autre chose à signaler à Me Poughon? (facultatif)', 'Anything else Ms. Poughon should know? (optional)') }
        ]
      }
    ]
  };
})();
