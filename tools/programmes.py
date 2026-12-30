"""Programmes by project (owner's mockup, 2026-12-30): French home sections, /travailler-au-canada/ and /deja-au-canada/.

Prices are in Canadian dollars with an indicative euro amount. Programmes are booked through the contact page
(no order page yet); the single consultation uses her Calendly link.
"""

from content import AUDIT, CALENDLY

PAGES = {
    'travailler': ('/travailler-au-canada/', "Travailler au Canada quand on est francophone",
                   "Accompagnement francophone pour travailler au Canada : immigration avec Me Poughon, emploi et installation avec un coach. Programmes à partir de 530 $ CAD."),
    'dejaAuCanada': ('/deja-au-canada/', "Prolonger son permis ou obtenir la résidence permanente",
                     "Déjà au Canada ? Faites le point sur votre permis et la résidence permanente avant l'expiration : accompagnement de 3 mois ou consultation avec Me Poughon."),
}

LAWYER = "avec Me Poughon, avocate en immigration"
DIAG = f"1 h de consultation {LAWYER} : nous regardons votre métier, votre expérience et vos langues, et vous disons quels programmes sont possibles"
TEAM = "L'immigration avec Me Poughon ; l'emploi et l'installation avec Jean-François Poughon, coach carrière et installation."
COACH_NOTICE = "Jean-François Poughon n'est ni avocat ni consultant réglementé en immigration."
FEES = ("Honoraires en dollars canadiens, taxes applicables en sus ; les montants en euros sont indicatifs. Frais gouvernementaux et débours non compris. "
        "Aucun résultat n'est garanti. Le coaching n'est pas un service juridique ; il ne comprend ni placement ni démarche auprès des employeurs.")

WORK = [
    ('La stratégie seule', '530 $', '349 €', "Vous ne savez pas par où commencer. 3 rencontres sur 3 mois, une par mois.",
     [DIAG, "1 h sur votre emploi : quel poste viser, dans quelle ville, avec quoi commencer", "1 h de point d'étape : où vous en êtes et quoi faire ensuite",
      "Un document écrit : vos étapes, dans l'ordre", "Paiement en une seule fois"]),
    ('Tout le parcours', '2 130 $', '1 390 €', "Vous êtes prêt à chercher un emploi. 6 rencontres sur 6 mois, une par mois.",
     [DIAG, "1 h : votre CV et votre lettre de motivation, refaits à la façon canadienne", "1 h : où trouver les offres et comment postuler",
      "1 h : votre profil LinkedIn, pour qu'un employeur vous repère", "1 h : entraînement aux questions d'un employeur canadien",
      "1 h pour préparer votre arrivée : ville, logement, premières démarches", "Un document écrit : vos étapes, dans l'ordre"]),
    ('En couple ou en famille', '5 660 $', '3 700 €', "Vous partez à plusieurs. Sur 9 mois.",
     ["12 rencontres de 1 h pour l'emploi : CV, recherche, LinkedIn, entrevues", "2 h d'entrevues d'entraînement : nous jouons l'employeur, puis vous disons quoi améliorer",
      f"2 h de consultation {LAWYER}, puis 3 rencontres de suivi avec elle", "Les enfants : comment les inscrire à l'école et trouver une garde",
      "Le logement et le budget : combien prévoir, où chercher", "Paiement en 3 versements : 1 900 $, 1 880 $ et 1 880 $"]),
]

STAY = [
    ('Accompagnement de 3 mois', '690 $', '450 €', "Vous voulez rester au Canada sans manquer une date. 3 rencontres sur 3 mois, une par mois.",
     [f"1 h de consultation {LAWYER} : nous examinons votre permis et votre situation", "Nous vous disons comment rester : nouveau permis ou résidence permanente",
      "Un document écrit : ce que vous devez faire, dans l'ordre", "Les dates à ne pas manquer : fin du permis, moment de déposer la demande",
      "2 rencontres de suivi de 1 h avec Me Poughon", "La préparation et le dépôt de la demande sont facturés à part"]),
    ('Consultation seule', '260 $', '170 €', "Vous avez une question précise.",
     [f"1 h de consultation {LAWYER}", "Vous posez vos questions", "Nous vous disons vos options"]),
]

FAQ_WORK = [
    ("Trouvez-vous un emploi à ma place ?", "Non. Nous préparons vos outils et votre méthode ; les candidatures restent les vôtres et l'embauche appartient à l'employeur."),
    ("Mon dossier d'immigration est-il compris ?", "Non, il fait l'objet d'un mandat distinct. Pour une personne seule : Entrée express 3 500 $ (2 300 €), Mobilité francophone avec offre d'emploi 1 500 $ (990 €)."),
]
FAQ_HOME = FAQ_WORK + [
    ("Puis-je payer en plusieurs fois ?", "Oui pour la formule couple ou famille, en trois versements. La stratégie seule se paie en une seule fois."),
    ("Le résultat est-il garanti ?", "Non. La décision d'immigration appartient à IRCC."),
]
FAQ_STAY = [
    ("Mon dossier est-il compris ?", "Non. La demande de permis ou de résidence permanente fait l'objet d'un mandat distinct."),
    ("Mon permis expire bientôt, que faire ?", "Contactez-nous sans attendre : les options ne sont pas les mêmes avant et après la date d'expiration."),
]

AUDIT_BTN = f'<a class="btn btn-primary btn-lg" href="{AUDIT}" rel="noopener">Faire le point avec l\'Audit Éclair, 49 $ (32 €)</a>'


def _head(title, lead=''):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<div class="section-head"><h2>{title}</h2>{lead_html}</div>'


def _card(name, cad, eur, intro, items):
    book = CALENDLY if name == 'Consultation seule' else '/contact/'
    label = 'Réserver sur Calendly' if name == 'Consultation seule' else 'Nous contacter'
    rel = ' rel="noopener"' if book == CALENDLY else ''
    lis = ''.join(f'<li><span>{i}</span></li>' for i in items)
    return (f'<article class="prog-card"><h3>{name}</h3><div class="price"><span class="price-amount">{cad}</span>'
            f'<span class="price-unit">({eur})</span></div><p>{intro}</p><ul class="checks prog-list">{lis}</ul>'
            f'<a class="btn btn-primary" href="{book}"{rel}>{label}</a></article>')


def _offers(cards):
    return f'''<section class="section" id="programmes">
  <div class="wrap">
    {_head("Choisissez l'aide qui correspond à votre étape")}
    <div class="prog-grid">{"".join(_card(*c) for c in cards)}</div>
    <p class="choose-note">{FEES} {COACH_NOTICE}</p>
  </div>
</section>'''


def faq(items):
    rows = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in items)
    return f'''<section class="section tint">
  <div class="wrap faq-wrap">
    {_head("Vos questions")}
    <div class="faq">{rows}</div>
    <div class="btn-row prog-cta">{AUDIT_BTN}</div>
  </div>
</section>'''


def kit():
    items = ["Entraînement TCF et TEF Canada, avec NCLC estimé", "Examen de citoyenneté et test des valeurs québécoises", "Tirages Entrée express et alertes",
             "Délais de traitement d'IRCC", "Suivi de votre dossier", "Budget par province, salaire nécessaire et preuve de fonds", "Recherche de code CNP", "Guides et nouvelles d'IRCC"]
    lis = ''.join(f'<li><span>{i}</span></li>' for i in items)
    return f'''<section class="section" id="gratuit">
  <div class="wrap">
    {_head("Ressource gratuite : CanImmiKit", "Notre application sur iPhone et Android, en français et en anglais. Elle contient des publicités, qu'un achat unique retire.")}
    <ul class="checks prog-list prog-kit">{lis}</ul>
    <div class="btn-row prog-cta"><a class="btn btn-outline" href="/canimmikit/">Découvrir CanImmiKit</a></div>
  </div>
</section>'''


def _page(title, lead, intro_title, intro, cards, questions):
    return f'''<section class="page-head">
  <div class="wrap">
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    <div class="btn-row">{AUDIT_BTN}</div>
  </div>
</section>
<section class="section tint">
  <div class="wrap">
    {_head(intro_title, intro[0])}
    <p class="lead">{intro[1]}</p>
  </div>
</section>
{_offers(cards)}
{kit()}
{faq(questions)}'''


def travailler(lang):
    return _page("Travailler au Canada quand on est francophone",
                 f"Vous avez un métier, de l'expérience et l'envie d'autre chose. Nous préparons avec vous l'immigration, l'emploi et l'installation. {TEAM}",
                 "Vous vous reconnaissez peut-être",
                 ("Le soir, vous regardez des offres d'emploi à Calgary, à Moncton ou à Montréal. Vous imaginez la rentrée des enfants. Puis viennent les questions : quel permis, quel programme, quel CV, avec quel budget ?",
                  "Nous partons de votre situation réelle. Nous vous disons ce qui est possible, ce qui prendra du temps et ce que vous pouvez préparer dès maintenant."),
                 WORK, FAQ_WORK)


def deja_au_canada(lang):
    return _page("Déjà au Canada : permis et résidence permanente",
                 "Vous vivez ici et la date d'expiration approche. Nous faisons le point sur vos options et votre calendrier.",
                 "Vous avez construit quelque chose ici",
                 ("Un travail, un logement, des habitudes, parfois des enfants à l'école. Et une date, sur votre permis, à laquelle vous pensez de plus en plus.",
                  "Plus tôt nous regardons votre situation, plus vous avez de temps pour préparer la suite. N'attendez pas les dernières semaines."),
                 STAY, FAQ_STAY)


def home_projects():
    def door(title, lead, price, items, href):
        lis = ''.join(f'<li><span>{i}</span></li>' for i in items)
        return (f'<article class="prog-card"><h3>{title}</h3><p>{lead}</p><div class="price">{price}</div>'
                f'<ul class="checks prog-list">{lis}</ul><a class="btn btn-primary" href="{href}">Voir la page</a></article>')
    work = door("Je veux venir travailler au Canada", "Vous avez un métier et vous vous voyez déjà là-bas.",
                '<span class="price-unit">à partir de</span><span class="price-amount">530 $</span><span class="price-unit">(349 €)</span>',
                [f"{n} : {cad} ({eur})" for n, cad, eur, _, _ in WORK], '/travailler-au-canada/')
    stay = door("Je suis déjà au Canada", "Prolonger votre permis ou obtenir la résidence permanente, avant l'expiration.",
                '<span class="price-amount">690 $</span><span class="price-unit">(450 €)</span>',
                [f"{n} : {cad} ({eur})" for n, cad, eur, _, _ in STAY], '/deja-au-canada/')
    steps = [("Nous faisons le point", "Vous nous racontez votre parcours et votre projet. Nous vous disons ce qui est réaliste."),
             ("Nous traçons la route", "Programme, calendrier, budget : vous recevez une stratégie écrite, adaptée à votre situation."),
             ("Nous avançons ensemble", "Rencontre après rencontre, vous préparez votre dossier de candidature et votre arrivée.")]
    lis = ''.join(f'<li><span class="n">{i}</span><span><strong>{h}</strong><br>{p}</span></li>' for i, (h, p) in enumerate(steps, 1))
    return f'''<section class="section" id="immigrer">
  <div class="wrap">
    {_head("Quel est votre projet ?", "Tout le parcours, ou seulement l'étape qui vous bloque. " + TEAM)}
    <div class="prog-grid prog-two">{work}{stay}</div>
    <p class="choose-note">{FEES} {COACH_NOTICE}</p>
    <ol class="steps prog-steps">{lis}</ol>
  </div>
</section>'''
