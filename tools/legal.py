"""Terms of sale and privacy policy. Each page is (title, lead, [(heading, [paragraphs])]).

Items wrapped in todo() are decisions Me Poughon must make. Remove DRAFT_NOTE and every todo() before www switches.
"""


def todo(text):
    return f'<mark class="legal-todo">{text}</mark>'


UPDATED = {'fr': 'Dernière mise à jour : 30 décembre 2026', 'en': 'Last updated: December 28, 2026'}
DRAFT_NOTE = {
    'fr': "<strong>Projet :</strong> ce document doit être validé par Me Poughon. Les passages surlignés sont à confirmer.",
    'en': "<strong>Draft:</strong> this document must be approved by Me Poughon. Highlighted passages need confirmation.",
}

LEGAL = {
    'fr': {
        'cgv': ("Conditions générales de vente", "Ces conditions s'appliquent aux achats effectués en ligne auprès d'Ottavi Law Firm", [
            ("1. Le vendeur", [
                "Ottavi Law Firm, 236 Paint Horse Drive, Cochrane (Alberta) T4C 0X1. Téléphone : +1 579-372-8150. Courriel : contact@vpavocat.com.",
                "Me Vanessa Poughon est avocate au Barreau du Québec (n° de membre 381467&#8209;0). Elle n'est pas membre du Barreau de l'Alberta.",
            ]),
            ("2. Les produits", [
                "<strong>Audit Éclair (49 $ CAD + taxes) :</strong> questionnaire de 3 minutes, analyse personnelle de vos réponses et bilan détaillé : vos points forts, vos points faibles et les programmes ciblés.",
                "<strong>Guide Express : immigrer en Alberta en 2026 (19,99 $ CAD + taxes) :</strong> guide numérique en PDF téléchargeable.",
                "<strong>Masterclass « Comprendre le système financier canadien » (50 $ CAD + taxes jusqu'au 15 janvier 2027 inclus, puis 70 $ CAD + taxes) :</strong> séance en direct sur Teams le 23 janvier 2027 à 12 h (heure de l'Alberta). Information générale seulement. Le lien est envoyé par courriel quelques jours avant la séance.",
                "<strong>Programmes d'accompagnement :</strong> Boussole (3 mois, 530 $ CAD + taxes), Tremplin (6 mois, 1 510 $ CAD + taxes), Tribu (9 mois, couple ou famille, 5 660 $ CAD + taxes) et Rester au Canada (3 mois, 690 $ CAD + taxes). Chaque programme fait l'objet d'un contrat de service signé avant le premier paiement. La préparation et le dépôt d'une demande d'immigration font l'objet d'un mandat distinct.",
                "Les audits constituent une pré-évaluation d'éligibilité indicative sur la base de vos déclarations. Ils ne remplacent pas une consultation stratégique approfondie sur pièces et ne garantissent aucune décision des autorités d'immigration. Le guide est fourni à titre d'information générale et ne constitue pas un avis juridique personnalisé.",
            ]),
            ("3. Prix et paiement", [
                "Les prix sont en dollars canadiens. " + "Les taxes applicables, le cas échéant, sont indiquées au moment du paiement. Les prix sont des honoraires : ils ne comprennent pas les frais gouvernementaux exigés par IRCC ni les autres débours (traductions, tests de langue, évaluation des diplômes…). D'autres services, comme une consultation ou un mandat complet, peuvent être nécessaires selon votre situation ; ils ne sont pas compris et sont facturés séparément.",
                "Le paiement se fait en ligne par carte de crédit ou, lorsqu'il est proposé, par Klarna. Il est traité par un prestataire de paiement sécurisé. Le cabinet ne conserve pas vos données de carte.",
            ]),
            ("4. Livraison", [
                "<strong>Audits :</strong> après le paiement, vous recevez le questionnaire. Votre bilan détaillé vous est transmis par courriel, en principe sous 48 h ouvrables à compter de la réception de votre questionnaire complété.",
                "Ce délai est un objectif et non une garantie : il peut être un peu plus long en période de forte demande. Un tel dépassement ne donne pas droit à un remboursement.",
                "<strong>Guide :</strong> accès au PDF dès la confirmation du paiement.",
            ]),
            ("5. Annulation et remboursement", [
                "<strong>Audits :</strong> un audit n'est pas remboursable une fois le paiement effectué, sauf si votre bilan ne vous est jamais envoyé après réception de votre questionnaire complété. Si le cabinet prouve qu'il vous a adressé votre bilan, aucun remboursement n'est accordé.",
                "<strong>Guide :</strong> le guide n'est pas remboursable une fois le paiement effectué.",
                "<strong>Masterclass :</strong> annulation jusqu'au 16 janvier 2027 inclus : remboursement intégral. Après cette date, vous pouvez toujours résilier avant la fin de la séance (articles 2125 et 2129 du Code civil du Québec) : nous retenons seulement les frais réellement engagés et la valeur des services déjà rendus, et remboursons le reste. Une fois la séance tenue, le prix n'est pas remboursé, même en cas d'absence.",
                "Si le cabinet annule ou reporte la masterclass, vous pouvez obtenir le remboursement intégral. Pour annuler, écrivez à contact@vpavocat.com ; le remboursement est fait dans les 15 jours, par le même moyen de paiement.",
                "<strong>Programmes, sommes versées d'avance :</strong> elles sont déposées dans le compte en fidéicommis du cabinet et en sont retirées à mesure que les services sont rendus et facturés. Boussole se paie en une fois à la signature ; Tremplin en deux versements de 755 $ (à la signature et au début du 4e mois) ; Tribu en deux versements de 2 830 $ (à la signature et au début du 5e mois).",
                '<strong>Programmes, résiliation par le client :</strong> vous pouvez résilier à tout moment, sans motif, par courriel à contact@vpavocat.com (articles 2125 et 2129 du Code civil du Québec). Vous ne payez que les frais réellement engagés et la valeur des services rendus à la réception de votre courriel, sans pénalité. Les versements à venir ne sont dus que dans la mesure des services déjà rendus. Le solde vous est remboursé dans les 15 jours, avec un relevé détaillé.',
                "<strong>Valeur des services (préparation et documents écrits compris) :</strong> Boussole : 1 h de stratégie migratoire avec compte rendu, 260 $ ; 2 h de coaching d'intégration au Canada, 270 $. Tremplin : stratégie, 260 $ ; 5 h de coaching, 1 250 $. Tribu : 2 h de stratégie, 520 $ ; 14 h de coaching, 4 840 $ ; 2 h de vie pratique, 300 $. Rester au Canada : consultation de 1 h et plan écrit, 260 $ ; 2 suivis de 1 h, 430 $. Les taxes sont remboursées dans la même proportion.",
                "<strong>Emploi trouvé avant la fin d'un programme :</strong> le prix couvre le programme et ne dépend pas de la date à laquelle vous trouvez un emploi. Il ne donne droit ni à une réduction ni à un remboursement ; le solde reste dû à la date prévue. Les heures non utilisées restent à votre disposition jusqu'à la fin du programme.",
                "<strong>Report et résiliation par le cabinet :</strong> une rencontre peut être reportée en prévenant au moins 24 heures à l'avance. Le cabinet ne peut résilier que pour un motif sérieux, jamais à un moment inopportun et avec un préavis raisonnable ; il rembourse alors les services non rendus.",
                "<strong>Résultat :</strong> aucun résultat n'est garanti (emploi, permis, résidence permanente). Un refus ou l'absence d'embauche ne donne pas à lui seul droit au remboursement des services rendus.",
                "Vous reconnaissez ces conditions en cochant la case prévue avant le paiement. Si vous n'avez pas reçu votre bilan ou votre guide, écrivez à contact@vpavocat.com : nous vous le transmettons dans les meilleurs délais.",
                "Ces conditions ne limitent pas les droits que la loi vous accorde et auxquels il n'est pas possible de renoncer, notamment en matière de protection du consommateur.",
                "<strong>Clients résidant en France ou dans l'Union européenne :</strong> lorsque le droit de votre pays vous l'accorde, vous disposez d'un droit de rétractation de 14 jours à compter de votre achat, à exercer en écrivant à contact@vpavocat.com. Ce droit prend fin avant ce délai si vous demandez à recevoir le guide ou le bilan immédiatement et y renoncez expressément : pour le guide, dès que vous y avez accès ; pour un audit, dès que le bilan vous a été transmis.",
            ]),
            ("6. Avantages liés aux achats", [
                "<strong>Audit Éclair :</strong> si vous réservez ensuite une consultation complète, vos 49 $ sont crédités à 100&nbsp;% sur votre séance.",
                "<strong>Guide :</strong> vous recevez par courriel un code de réduction de 20 $ CAD sur votre consultation individuelle de stratégie d'immigration.",
                "Ces avantages n'ont pas de date limite.",
            ]),
            ("7. Relation avocat-client", [
                "Le bilan de l'Audit Éclair est une analyse personnalisée de votre situation, préparée par Me Poughon à partir de vos seules déclarations, sans examen de vos documents. Pour cette analyse, une relation avocat-client existe : l'avocate vérifie l'absence de conflit d'intérêts, est tenue au secret professionnel et conserve un dossier.",
                "Cette relation se limite au bilan. L'achat d'un audit ou du guide ne crée pas à lui seul un mandat de représentation : la préparation et le dépôt d'une demande auprès d'IRCC exigent un mandat distinct. Le guide est de l'information générale et ne constitue pas un avis juridique.",
                "Si vous contestez un compte d'honoraires, vous pouvez demander la conciliation, puis l'arbitrage, auprès du Barreau du Québec, selon le Règlement sur la procédure de conciliation et d'arbitrage des comptes des avocats.",
            ]),
            ("8. Propriété intellectuelle", ["Le guide et les bilans sont destinés à votre usage personnel. Ils ne peuvent pas être reproduits ni diffusés sans autorisation."]),
            ("9. Renseignements personnels", ['Leur traitement est décrit dans notre <a href="PRIVACY_URL">politique de confidentialité</a>.']),
            ("10. Droit applicable", [
                "Ces conditions sont régies par les lois du Québec et les lois du Canada qui s'y appliquent, sous réserve des dispositions impératives dont vous bénéficiez selon votre lieu de résidence.",
                "Pour toute question ou réclamation : contact@vpavocat.com.",
            ]),
        ]),
        'privacy': ("Politique de confidentialité", "Comment Ottavi Law Firm recueille, utilise et protège vos renseignements personnels.", [
            ("1. Responsable", [
                "Ottavi Law Firm, 236 Paint Horse Drive, Cochrane (Alberta) T4C 0X1.",
                "Responsable de la protection des renseignements personnels : Me Vanessa Poughon, contact@vpavocat.com.",
            ]),
            ("2. Renseignements recueillis", [
                "Selon votre démarche : nom, prénom, courriel, numéro de téléphone, code postal, pays, informations de facturation, réponses aux questionnaires d'audit et renseignements fournis pour votre projet d'immigration.",
                "Les données de carte sont saisies directement chez le prestataire de paiement. Le cabinet n'y a pas accès.",
                "Les questionnaires que le cabinet vous transmet par lien privé (permis de travail, résidence permanente, historique des voyages et adresses) enregistrent vos réponses uniquement dans votre navigateur, sur votre appareil. Rien n'est envoyé à un serveur : le PDF de vos réponses est créé sur votre appareil, et c'est vous qui le déposez au cabinet, dans l'onglet « Partage de fichiers » de votre portail sécurisé.",
                "L'outil gratuit « Quel programme d'immigration pour vous ? » garde vos réponses dans votre navigateur. Si vous demandez vos résultats par courriel, votre prénom, votre courriel, vos pistes et le résumé de vos réponses servent uniquement à vous envoyer ce courriel, avec une copie à Me Poughon ; ils ne sont pas conservés sur le site, et le courriel est envoyé par l'hébergeur du site (GoDaddy). Si vous cochez aussi la case d'infolettre, votre prénom et votre courriel sont ajoutés à la liste d'envoi d'Ottavi Law Firm (systeme.io, France).",
                "Le formulaire de la page « Relecture de dossier Entrée express » envoie votre prénom, votre courriel, le nombre de personnes, la date de soumission prévue, la réponse sur le travail autonome et votre message facultatif à Me Poughon, uniquement pour vous répondre au sujet de la relecture. Ces renseignements ne sont pas conservés sur le site ; le courriel est envoyé par l'hébergeur du site (GoDaddy) et une confirmation vous est envoyée à la même adresse.",
            ]),
            ("3. Pourquoi nous les utilisons", ["Traiter votre commande, réaliser votre audit, vous envoyer vos documents et les renseignements liés à votre achat, répondre à vos questions, gérer vos rendez-vous, et remplir nos obligations légales et comptables. Vous recevez notre infolettre uniquement si vous y avez consenti, et vous pouvez vous désinscrire à tout moment."]),
            ("4. Fournisseurs de services", [
                "Vos renseignements peuvent être traités par nos principaux fournisseurs : systeme.io (pages de vente, commandes et courriels), Stripe (paiement par carte), Klarna lorsque vous le choisissez, Calendly (prise de rendez-vous) et GoDaddy (hébergement du site).",
                "Ces fournisseurs peuvent traiter des renseignements à l'extérieur du Québec. Ils sont établis en France (systeme.io), en Suède (Klarna) et aux États-Unis (Stripe, Calendly, GoDaddy).",
            ]),
            ("5. Conservation", ["Nous conservons vos renseignements uniquement le temps nécessaire pour traiter vos demandes, sous réserve des durées que la loi nous impose (comptabilité et tenue de dossiers de l'avocate)."]),
            ("6. Vos droits", ["Vos renseignements sont traités conformément à la Loi sur la protection des renseignements personnels dans le secteur privé du Québec. Vous pouvez demander l'accès à vos renseignements, leur rectification, ou retirer votre consentement en écrivant à contact@vpavocat.com. Vous pouvez aussi déposer une plainte auprès de la Commission d'accès à l'information du Québec."]),
            ("7. Sécurité", ["Nous prenons des mesures raisonnables pour protéger vos renseignements. Évitez toutefois d'envoyer des documents sensibles par courriel sans y être invité."]),
            ("8. Mesure d'audience", [
                "Pour savoir quelles pages sont utiles, le site compte les visites sans témoins (cookies) ni identifiant : page consultée, date, site de provenance, fuseau horaire du navigateur et liens sortants cliqués. L'adresse IP n'est pas conservée dans ces statistiques, qui restent chez notre hébergeur. Si votre navigateur demande de ne pas être suivi, rien n'est compté.",
            ]),
            ("9. Modifications", ["Cette politique peut être mise à jour. La date de la dernière mise à jour figure sur cette page."]),
        ]),
    },
    'en': {
        'cgv': ("Terms of sale", "These terms apply to purchases made online from Ottavi Law Firm", [
            ("1. The seller", [
                "Ottavi Law Firm, 236 Paint Horse Drive, Cochrane, AB T4C 0X1. Phone: +1 579-372-8150. Email: contact@vpavocat.com.",
                "Vanessa Poughon is a lawyer and member of the Barreau du Québec (no. 381467&#8209;0). She is not a member of the Law Society of Alberta.",
            ]),
            ("2. The products", [
                "<strong>Express Audit (CAD $49 + tax):</strong> a 3-minute questionnaire, a personal analysis of your answers and a detailed report: your strengths, your weaknesses and the programs to target.",
                "<strong>Express guide: immigrating to Alberta in 2026 (CAD $19.99 + tax):</strong> a downloadable PDF guide, in French.",
                "<strong>Masterclass “Understanding the Canadian financial system” (CAD $50 + tax until January 15, 2027 inclusive, then CAD $70 + tax):</strong> a live session in French on Teams on January 23, 2027 at 12 p.m. (Alberta time). General information only. The link is emailed a few days before the session.",
                "The audits are an indicative pre-assessment of eligibility based on your own statements. They do not replace an in-depth strategy consultation based on documents and do not guarantee any decision by immigration authorities. The guide provides general information and is not personalized legal advice.",
            ]),
            ("3. Price and payment", [
                "Prices are in Canadian dollars. " + "Applicable taxes, if any, are shown at checkout. Prices are professional fees: they do not include government fees charged by IRCC or other disbursements (translations, language tests, credential assessments…). Other services, such as a consultation or full representation, may be needed depending on your situation; they are not included and are billed separately.",
                "Payment is made online by credit card or, where offered, Klarna, through a secure payment provider. The firm does not store your card details.",
            ]),
            ("4. Delivery", [
                "<strong>Audits:</strong> after payment, you receive the questionnaire. Your detailed report is normally sent by email within 48 business hours of receiving your completed questionnaire.",
                "This timeframe is a target, not a guarantee: it may be somewhat longer during periods of high demand. Such a delay does not entitle you to a refund.",
                "<strong>Guide:</strong> access to the PDF as soon as payment is confirmed.",
            ]),
            ("5. Cancellation and refunds", [
                "<strong>Audits:</strong> an audit is non-refundable once paid, unless your report is never sent to you after we receive your completed questionnaire. If the firm can show that your report was sent to you, no refund is given.",
                "<strong>Guide:</strong> the guide is non-refundable once paid.",
                "<strong>Masterclass:</strong> cancel up to January 16, 2027 inclusive for a full refund. After that date you may still cancel before the session ends (articles 2125 and 2129 of the Civil Code of Québec): we keep only the costs actually incurred and the value of services already provided, and refund the rest. Once the session has been held, the price is not refunded, even if you did not attend.",
                "If the firm cancels or postpones the masterclass, you may get a full refund. To cancel, write to contact@vpavocat.com; the refund is made within 15 days to the same means of payment.",
                "You acknowledge these terms by ticking the box before payment. If you have not received your report or your guide, write to contact@vpavocat.com: we will send it as soon as we can.",
                "These terms do not limit any rights the law grants you that cannot be waived, including under consumer protection law.",
                "<strong>Clients living in France or the European Union:</strong> where the law of your country grants it, you have a 14-day right of withdrawal from your purchase, exercised by writing to contact@vpavocat.com. This right ends earlier if you ask to receive the guide or report immediately and expressly waive it: for the guide, once you have access to it; for an audit, once the report has been sent to you.",
            ]),
            ("6. Purchase benefits", [
                "<strong>Express Audit:</strong> if you then book a full consultation, your $49 is fully credited toward your session.",
                "<strong>Guide:</strong> you receive by email a CAD $20 discount code for your individual immigration strategy consultation.",
                "These benefits have no time limit.",
            ]),
            ("7. Lawyer-client relationship", [
                "The Express Audit report is a personalized analysis of your situation, prepared by Me Poughon from your own statements only, without reviewing your documents. For this analysis, a lawyer-client relationship exists: the lawyer checks for conflicts of interest, is bound by professional secrecy and keeps a file.",
                "This relationship is limited to the report. Buying an audit or the guide does not in itself create a mandate of representation: preparing and filing an application with IRCC requires a separate mandate. The guide is general information and is not legal advice.",
                "If you dispute a fee account, you may request conciliation, then arbitration, from the Barreau du Québec, under the Regulation respecting the procedure for the conciliation and arbitration of advocates' accounts.",
            ]),
            ("8. Intellectual property", ["The guide and reports are for your personal use. They may not be copied or shared without permission."]),
            ("9. Personal information", ['How we handle it is described in our <a href="PRIVACY_URL">privacy policy</a>.']),
            ("10. Governing law", [
                "These terms are governed by the laws of Québec and the laws of Canada applicable there, subject to any mandatory provisions that apply where you live.",
                "For any question or complaint: contact@vpavocat.com.",
            ]),
        ]),
        'privacy': ("Privacy policy", "How Ottavi Law Firm collects, uses and protects your personal information.", [
            ("1. Who is responsible", [
                "Ottavi Law Firm, 236 Paint Horse Drive, Cochrane, AB T4C 0X1.",
                "Person in charge of the protection of personal information: Vanessa Poughon, contact@vpavocat.com.",
            ]),
            ("2. Information we collect", [
                "Depending on what you do: first and last name, email, phone number, postal code, country, billing information, audit questionnaire answers and information provided for your immigration project.",
                "Card details are entered directly with the payment provider. The firm has no access to them.",
                "The questionnaires the firm sends you by private link (work permit, permanent residence, travel and address history) save your answers only in your browser, on your device. Nothing is sent to a server: the PDF of your answers is created on your device, and you upload it to the firm yourself, in the “File sharing” tab of your secure portal.",
                "The free tool « Which immigration program could fit you? » keeps your answers in your browser. If you ask for your results by email, your first name, email address, pathways and answer summary are used only to send you that email, with a copy to Vanessa Poughon; they are not kept on the website, and the email is sent through the website host (GoDaddy). If you also check the newsletter box, your first name and email address are added to Ottavi Law Firm's mailing list (systeme.io, France).",
            ]),
            ("3. Why we use it", ["To process your order, carry out your audit, send your documents and purchase-related information, answer your questions, manage appointments, and meet our legal and accounting obligations. You receive our newsletter only if you consented, and you can unsubscribe at any time."]),
            ("4. Service providers", [
                "Your information may be processed by our main providers: systeme.io (sales pages, orders and emails), Stripe (card payments), Klarna when you choose it, Calendly (appointments) and GoDaddy (website hosting).",
                "These providers may process information outside Québec. They are based in France (systeme.io), Sweden (Klarna) and the United States (Stripe, Calendly, GoDaddy).",
            ]),
            ("5. Retention", ["We keep your information only as long as needed to process your requests, subject to periods required by law (accounting and the lawyer's record-keeping)."]),
            ("6. Your rights", ["Your information is handled in accordance with Québec's Act respecting the protection of personal information in the private sector. You may request access to your information, have it corrected, or withdraw your consent by writing to contact@vpavocat.com. You may also file a complaint with the Commission d'accès à l'information du Québec."]),
            ("7. Security", ["We take reasonable measures to protect your information. Please avoid emailing sensitive documents unless invited to."]),
            ("8. Audience measurement", [
                "To learn which pages are useful, the site counts visits without cookies or identifiers: page viewed, date, referring site, browser time zone and outgoing links clicked. Your IP address is not kept in these statistics, which stay with our hosting provider. If your browser asks not to be tracked, nothing is counted.",
            ]),
            ("9. Changes", ["This policy may be updated. The date of the last update appears on this page."]),
        ]),
    },
}
