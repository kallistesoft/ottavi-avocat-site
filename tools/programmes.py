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
    ('Boussole', '530 $', '349 €', "La stratégie seule : vous ne savez pas par où commencer. 3 rencontres sur 3 mois, une par mois.",
     [DIAG, "1 h sur votre emploi : quel poste viser, dans quelle ville, avec quoi commencer", "1 h de point d'étape : où vous en êtes et quoi faire ensuite",
      "Un document écrit : vos étapes, dans l'ordre", "Paiement en une seule fois"]),
    ('Tremplin', '1 510 $', '990 €', "Tout le parcours : vous êtes prêt à chercher un emploi. 6 rencontres sur 6 mois, une par mois.",
     [DIAG, "1 h : votre CV et votre lettre de motivation, refaits à la façon canadienne", "1 h : où trouver les offres et comment postuler",
      "1 h : votre profil LinkedIn, pour qu'un employeur vous repère", "1 h : entraînement aux questions d'un employeur canadien",
      "1 h pour préparer votre arrivée : ville, logement, premières démarches", "Un document écrit : vos étapes, dans l'ordre", "Paiement en 2 versements de 755 $"]),
    ('Tribu', '5 660 $', '3 700 €', "Couple ou famille : vous partez à plusieurs. Sur 9 mois.",
     ["12 rencontres de 1 h pour l'emploi : CV, recherche, LinkedIn, entrevues", "2 h d'entrevues d'entraînement : nous jouons l'employeur, puis vous disons quoi améliorer",
      f"2 h de consultation {LAWYER}", "Les enfants : comment les inscrire à l'école et trouver une garde",
      "Le logement et le budget : combien prévoir, où chercher", "Paiement en 2 versements de 2 830 $"]),
]

STAY = [
    ('Rester au Canada', '690 $', '450 €', "Vous voulez rester au Canada sans manquer une date. 3 rencontres sur 3 mois, une par mois.",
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
    ("Puis-je payer en plusieurs fois ?", "Oui pour Tremplin et Tribu, en deux versements. Boussole se paie en une seule fois."),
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
    book = CALENDLY if name == 'Consultation seule' else DETAIL_PAGES[name][1]
    label = 'Réserver sur Calendly' if name == 'Consultation seule' else f'Découvrir {name}'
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
                [f'<a href="{DETAIL_PAGES[n][1]}">{n}</a> : {cad} ({eur})' for n, cad, eur, _, _ in WORK], '/travailler-au-canada/')
    stay = door("Je suis déjà au Canada", "Prolonger votre permis ou obtenir la résidence permanente, avant l'expiration.",
                '<span class="price-amount">690 $</span><span class="price-unit">(450 €)</span>',
                [(f'<a href="{DETAIL_PAGES[n][1]}">{n}</a>' if n in DETAIL_PAGES else n) + f" : {cad} ({eur})" for n, cad, eur, _, _ in STAY], '/deja-au-canada/')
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


# One detailed page per programme (owner, 2026-12-30).
DETAIL_PAGES = {
    'Boussole': ('progBoussole', '/boussole/'),
    'Tremplin': ('progTremplin', '/tremplin/'),
    'Tribu': ('progTribu', '/tribu/'),
    'Rester au Canada': ('progRester', '/rester-au-canada/'),
}

REPORT = ('Comment les rencontres se déroulent-elles ?', 'Elles sont prévues sur la durée du programme. Une rencontre peut être reportée en prévenant au moins 24 heures à l\'avance.')
STOP = ('Puis-je arrêter en cours de route ?', 'Oui, à tout moment, par courriel. Vous ne payez que les frais réellement engagés et la valeur des services rendus ; le détail est dans les <a href="/cgv/">conditions générales</a>.')
JOB = ('Et si je trouve un emploi avant la fin ?', 'Le prix du programme reste dû. Les heures non utilisées restent à votre disposition jusqu\'à la fin, par exemple pour la période d\'essai et l\'intégration au travail.')

DETAILS = {
    'Boussole': dict(
        seo=('Boussole : stratégie pour travailler au Canada', 'Programme de 3 mois pour les francophones : 1 h de consultation avec Me Poughon, coaching emploi et un plan écrit. 530 $ CAD.'),
        h1='Boussole : savoir par où commencer', lead='3 mois pour passer de « un jour, peut-être » à des étapes claires.',
        story=('Vous en parlez depuis des mois, parfois des années.', 'Vous avez lu des dizaines de pages, regardé des vidéos, demandé autour de vous. Chacun a son avis et vous ne savez toujours pas si votre métier, votre âge ou votre niveau de langue vous ouvrent une porte. Boussole répond d\'abord à cette question, puis vous dit dans quel ordre avancer.'),
        steps=[('Rencontre 1 : votre stratégie migratoire', f'1 h de consultation {LAWYER}. Nous regardons votre métier, votre expérience et vos langues. Vous recevez un compte rendu écrit des programmes possibles.'),
               ('Rencontre 2 : votre emploi', '1 h sur le poste à viser, la ville et les premiers pas, avec votre coach.'),
               ('Rencontre 3 : le point d\'étape', '1 h pour voir où vous en êtes et ce qu\'il faut faire ensuite.')],
        gets=['Un compte rendu écrit de votre stratégie migratoire', 'Vos étapes, dans l\'ordre', 'Une idée claire du poste et de la ville à viser'],
        pay='Paiement en une seule fois, à la signature.', faq=[REPORT, STOP, JOB]),
    'Tremplin': dict(
        seo=('Tremplin : trouver un emploi au Canada depuis l\'étranger', 'Programme de 6 mois : 1 h de consultation avec Me Poughon et 5 h de coaching : CV canadien, offres, LinkedIn, entrevues, arrivée. 1 510 $ CAD.'),
        h1='Tremplin : préparer votre emploi et votre arrivée', lead='6 mois, une rencontre par mois, pour vous présenter aux employeurs canadiens.',
        story=('Votre décision est prise.', 'Vous avez de l\'expérience et vous savez faire votre métier. Mais votre CV reste sans réponse, et vous vous demandez comment un employeur canadien lit un parcours construit ailleurs. Tremplin refait vos outils avec vous et vous entraîne à en parler.'),
        steps=[('Mois 1 : votre stratégie migratoire', f'1 h de consultation {LAWYER}, puis un compte rendu écrit.'),
               ('Mois 2 : CV et lettre', '1 h pour les refaire à la façon canadienne.'),
               ('Mois 3 : les offres', '1 h sur les endroits où chercher et la façon de postuler.'),
               ('Mois 4 : LinkedIn', '1 h pour qu\'un employeur vous repère.'),
               ('Mois 5 : les entrevues', '1 h d\'entraînement aux questions d\'un employeur canadien.'),
               ('Mois 6 : votre arrivée', '1 h sur la ville, le logement et les premières démarches.')],
        gets=['Un CV et une lettre de motivation refaits', 'Un profil LinkedIn retravaillé', 'Un compte rendu écrit de votre stratégie et vos étapes dans l\'ordre'],
        pay='En deux versements : 755 $ à la signature et 755 $ au début du 4e mois.', faq=[REPORT, STOP, JOB]),
    'Tribu': dict(
        seo=('Tribu : immigrer au Canada en couple ou en famille', 'Programme de 9 mois : 2 h de consultation avec Me Poughon, 14 h de coaching emploi et la vie pratique : école, garde, logement, budget. 5 660 $ CAD.'),
        h1='Tribu : partir à deux ou en famille', lead='9 mois pour préparer le travail de chacun et la vie de tout le monde.',
        story=('Partir seul, c\'est un projet. Partir à plusieurs, c\'est toute une maison qui déménage.', 'Vous pensez au travail de votre conjoint, à l\'école des enfants, à la garde, au loyer, au budget des premiers mois. Le soir, les questions s\'additionnent. Tribu les prend une par une, avec vous.'),
        steps=[('La stratégie migratoire', f'2 h de consultation {LAWYER}, avec un compte rendu écrit.'),
               ('L\'emploi', '12 rencontres de 1 h : CV, recherche, LinkedIn et entrevues.'),
               ('Les entrevues d\'entraînement', '2 h : nous jouons l\'employeur, puis vous disons quoi améliorer.'),
               ('La vie pratique', '2 h : inscrire les enfants à l\'école, trouver une garde, chercher un logement et prévoir le budget.')],
        gets=['Un compte rendu écrit de votre stratégie migratoire', 'Des outils de recherche d\'emploi prêts à envoyer', 'Des repères concrets pour l\'école, la garde, le logement et le budget'],
        pay='En deux versements : 2 830 $ à la signature et 2 830 $ au début du 5e mois.', faq=[REPORT, STOP, JOB]),
    'Rester au Canada': dict(
        seo=('Rester au Canada : accompagnement avant la fin du permis', '3 mois avant que votre permis expire : 1 h de consultation avec Me Poughon, un plan écrit et 2 suivis de 1 h. 690 $ CAD.'),
        h1='Rester au Canada : ne pas manquer votre date', lead='3 mois pour savoir comment rester et quand déposer.',
        story=('Vous avez construit quelque chose ici.', 'Un travail, un logement, des habitudes, parfois des enfants à l\'école. Et une date sur votre permis à laquelle vous pensez de plus en plus. Cet accompagnement met vos options et vos échéances à plat, pendant qu\'il reste du temps pour agir.'),
        steps=[('Mois 1 : votre situation', f'1 h de consultation {LAWYER} : votre permis, vos options, et un plan écrit dans l\'ordre.'),
               ('Mois 2 : premier suivi', '1 h de suivi avec Me Poughon.'),
               ('Mois 3 : second suivi', '1 h de suivi avec Me Poughon.')],
        gets=['La voie conseillée : nouveau permis ou résidence permanente', 'Un document écrit : ce que vous devez faire, dans l\'ordre', 'Les dates à ne pas manquer'],
        pay='La préparation et le dépôt de la demande sont facturés à part.', faq=[REPORT, STOP, ('Mon permis expire bientôt, que faire ?', 'Contactez-nous sans attendre : les options ne sont pas les mêmes avant et après la date d\'expiration.')]),
}


def _detail(name):
    d = DETAILS[name]
    stay = name == 'Rester au Canada'
    cad, eur = next((c, e) for n, c, e, _, _ in WORK + STAY if n == name)
    steps = ''.join(f'<li><span class="n">{i}</span><span><strong>{h}</strong><br>{p}</span></li>' for i, (h, p) in enumerate(d['steps'], 1))
    gets = ''.join(f'<li><span>{i}</span></li>' for i in d['gets'])
    who = '' if stay else ' ' + TEAM
    notice = FEES if stay else f'{FEES} {COACH_NOTICE}'
    back = ('/deja-au-canada/', 'Voir les autres options') if stay else ('/travailler-au-canada/', 'Comparer les programmes')
    body = f'''<section class="page-head">
  <div class="wrap">
    <h1>{d['h1']}</h1>
    <p class="lead">{d['lead']}</p>
    <p class="lead"><strong>{cad}</strong> ({eur}), taxes en sus.</p>
    <div class="btn-row"><a class="btn btn-primary btn-lg" href="/contact/">Nous contacter pour {name}</a></div>
  </div>
</section>
<section class="section tint">
  <div class="wrap prog-text">
    {_head(d['story'][0])}
    <p class="lead">{d['story'][1]}</p>
  </div>
</section>
<section class="section">
  <div class="wrap prog-text">
    {_head("Le programme, pas à pas", who.strip())}
    <ol class="steps prog-steps">{steps}</ol>
  </div>
</section>
<section class="section tint">
  <div class="wrap prog-text">
    {_head("Ce que vous avez en main à la fin")}
    <ul class="checks prog-list">{gets}</ul>
    <p>{d['pay']} {"" if stay else "Le dossier d'immigration fait l'objet d'un mandat distinct."}</p>
    <p class="choose-note">{notice}</p>
    <div class="btn-row prog-cta"><a class="btn btn-primary" href="/contact/">Nous contacter</a> <a class="btn btn-outline" href="{back[0]}">{back[1]}</a></div>
  </div>
</section>
{kit()}
{faq(d['faq'])}'''
    return body


def detail_page(name):
    return lambda lang: _detail(name)


for _name, (_key, _url) in DETAIL_PAGES.items():
    PAGES[_key] = (_url, *DETAILS[_name]['seo'])
