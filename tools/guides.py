"""Six practical guides (FR + EN), written from IRCC's public pages. General information only, no legal advice.

Each guide: slugs, SEO title and description, H1, lead, body (HTML) and IRCC sources, per language.
build.py registers them as pages « guide1 » … « guide6 » (see register()).
"""

I = 'https://www.canada.ca'

GUIDES = [
    dict(
        key='guide1', slug={'fr': 'mobilite-francophone', 'en': 'francophone-mobility'},
        fr=dict(
            title='Mobilité francophone : conditions et démarches',
            desc="Mobilité francophone : comment fonctionne ce permis de travail, ce que fait l'employeur, ce que vous faites, et les points à vérifier avant de déposer.",
            lead="Un permis de travail pour les francophones qui ont un emploi hors Québec, sans étude d'impact sur le marché du travail (EIMT).",
            body="""<p>La Mobilité francophone permet à un employeur canadien d'embaucher un travailleur francophone sans passer par une <strong class=hl>étude d'impact sur le marché du travail</strong> (EIMT), si certaines conditions sont remplies. Elle concerne les emplois situés <strong class=hl>partout au Canada, sauf au Québec</strong>.</p>
<h2>Comment ça se passe</h2>
<ol>
<li>L'employeur dépose l'offre d'emploi dans le Portail des employeurs d'IRCC, avec le code de dispense <strong class=hl>C16</strong>, et règle les frais de conformité qui lui incombent.</li>
<li>Il vous transmet le numéro d'offre d'emploi à 7 chiffres.</li>
<li>Vous créez votre compte IRCC et déposez votre demande de permis de travail en ligne.</li>
<li>IRCC examine votre demande. Le permis est lié à l'employeur qui a fait l'offre.</li>
</ol>
<h2>À vérifier avant de commencer</h2>
<ul>
<li>Le lieu de travail est bien situé hors Québec.</li>
<li>L'employeur sait qu'il doit déposer l'offre lui-même, avant votre demande.</li>
<li>Vous répondez aux exigences d'IRCC (niveau de français, type d'emploi, etc.). Elles ont changé plusieurs fois : consultez toujours la page officielle avant de déposer.</li>
</ul>""",
            sources=[("IRCC : Mobilité francophone, admissibilité", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/instructions-speciales/mobilite-francophone/admissibilite.html"),
                     ("IRCC : comment présenter une demande", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/instructions-speciales/mobilite-francophone/presenter-demande.html")]),
        en=dict(
            title='Francophone Mobility: conditions and steps',
            desc='Francophone Mobility: how this work permit works, what the employer does, what you do, and what to check before applying.',
            lead='A work permit for French speakers with a job outside Quebec, without a labour market impact assessment (LMIA).',
            body="""<p>Francophone Mobility lets a Canadian employer hire a French-speaking worker without a <strong class=hl>labour market impact assessment</strong> (LMIA), if certain conditions are met. It applies to jobs located <strong class=hl>anywhere in Canada except Quebec</strong>.</p>
<h2>How it works</h2>
<ol>
<li>The employer submits the job offer through IRCC's Employer Portal, with exemption code <strong class=hl>C16</strong>, and pays the compliance fee that applies to them.</li>
<li>They give you the 7-digit job offer number.</li>
<li>You create your IRCC account and submit your work permit application online.</li>
<li>IRCC reviews your application. The permit is tied to the employer who made the offer.</li>
</ol>
<h2>What to check before you start</h2>
<ul>
<li>The workplace is outside Quebec.</li>
<li>The employer knows they must submit the offer themselves, before your application.</li>
<li>You meet IRCC's requirements (French level, type of job, etc.). They have changed several times: always check the official page before applying.</li>
</ul>""",
            sources=[("IRCC: Francophone Mobility, eligibility", I + "/en/immigration-refugees-citizenship/services/work-canada/special-instructions/francophone-mobility/eligibility.html"),
                     ("IRCC: Francophone Mobility work permit", I + "/en/immigration-refugees-citizenship/services/work-canada/permit/francophone-mobility.html")]),
    ),
    dict(
        key='guide2', slug={'fr': 'entree-express', 'en': 'express-entry'},
        fr=dict(
            title='Entrée express : comment ça marche',
            desc="Entrée express : profil, bassin de candidats, score SCG, invitation à présenter une demande. Le fonctionnement du système, étape par étape.",
            lead="Le système en ligne d'IRCC pour gérer les demandes de résidence permanente des travailleurs qualifiés.",
            body="""<p>Entrée express n'est pas un programme en soi : c'est le <strong class=hl>système en ligne</strong> qu'IRCC utilise pour gérer les demandes de résidence permanente de travailleurs qualifiés, dans le cadre de programmes fédéraux d'immigration économique. Les programmes économiques du Québec n'y passent pas.</p>
<h2>Les étapes</h2>
<ol>
<li><strong class=hl>Vérifiez votre admissibilité</strong> à l'un des programmes gérés par Entrée express.</li>
<li><strong class=hl>Créez un profil</strong> dans votre compte sécurisé IRCC et entrez dans le bassin de candidats.</li>
<li><strong class=hl>IRCC vous attribue une note</strong> avec le Système de classement global (SCG), un système de points fondé sur votre profil, vos compétences et votre expérience.</li>
<li><strong class=hl>IRCC procède à des sélections</strong> : seuls les candidats les mieux classés reçoivent une invitation à présenter une demande (IPD). Les rondes peuvent être générales, propres à un programme ou ciblées sur une catégorie.</li>
<li>Vous avez <strong class=hl>60 jours</strong> pour déposer votre demande complète après l'invitation.</li>
<li>IRCC rend sa décision. Son objectif est de traiter 80 % des demandes en six mois ou moins.</li>
</ol>
<h2>À savoir</h2>
<ul>
<li>Une invitation n'est jamais garantie : tout dépend de votre classement lors des rondes.</li>
<li>Les règles et les critères du SCG évoluent. Vérifiez la page officielle d'IRCC avant d'agir.</li>
<li>Un profil mal rempli ou des informations inexactes peuvent mener à un refus.</li>
</ul>""",
            sources=[("IRCC : créer un profil et entrer dans le bassin", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/soumettre-profil.html"),
                     ("IRCC : aperçu d'Entrée express", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/resdience-permanente/entree-express.html"),
                     ("IRCC : note sur Entrée express", "https://rechercher.ouvert.canada.ca/notespq/record/cic%2CIRCC-2025-QP-00004")]),
        en=dict(
            title='Express Entry: how it works',
            desc='Express Entry: profile, candidate pool, CRS score, invitation to apply. How the system works, step by step.',
            lead="IRCC's online system for managing permanent residence applications from skilled workers.",
            body="""<p>Express Entry is not a program in itself: it is the <strong class=hl>online system</strong> IRCC uses to manage permanent residence applications from skilled workers, under federal economic immigration programs. Quebec's economic programs do not go through it.</p>
<h2>The steps</h2>
<ol>
<li><strong class=hl>Check your eligibility</strong> for one of the programs managed through Express Entry.</li>
<li><strong class=hl>Create a profile</strong> in your secure IRCC account and enter the candidate pool.</li>
<li><strong class=hl>IRCC gives you a score</strong> using the Comprehensive Ranking System (CRS), a points system based on your profile, skills and experience.</li>
<li><strong class=hl>IRCC holds draws</strong>: only the top-ranked candidates receive an invitation to apply (ITA). Draws can be general, program-specific or category-based.</li>
<li>You have <strong class=hl>60 days</strong> to submit your complete application after the invitation.</li>
<li>IRCC makes its decision. Its goal is to process 80% of applications in six months or less.</li>
</ol>
<h2>Good to know</h2>
<ul>
<li>An invitation is never guaranteed: everything depends on your ranking in the draws.</li>
<li>The rules and CRS criteria change. Check IRCC's official page before acting.</li>
<li>An incomplete profile or inaccurate information can lead to a refusal.</li>
</ul>""",
            sources=[("IRCC: create a profile and enter the pool (in French)", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/soumettre-profil.html"),
                     ("IRCC: Express Entry overview (in French)", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/resdience-permanente/entree-express.html"),
                     ("IRCC: note on Express Entry (in French)", "https://rechercher.ouvert.canada.ca/notespq/record/cic%2CIRCC-2025-QP-00004")]),
    ),
    dict(
        key='guide3', slug={'fr': 'immigrer-depuis-la-france', 'en': 'immigrate-from-france'},
        fr=dict(
            title='Immigrer au Canada depuis la France : les voies possibles',
            desc="Depuis la France, plusieurs voies mènent au Canada : Expérience internationale Canada, Mobilité francophone, Entrée express. Les repères pour choisir.",
            lead="Il n'existe pas une seule porte d'entrée. Le bon choix dépend de votre âge, de votre situation et de votre projet.",
            body="""<p>Depuis la France, vous pouvez faire ces démarches <strong class=hl>en ligne, à distance</strong>. Voici trois pistes courantes.</p>
<h2>Trois pistes courantes</h2>
<ul>
<li><strong class=hl>Expérience internationale Canada (EIC).</strong> Un programme pour les jeunes de 18 à 35 ans, qui permet de travailler au Canada jusqu'à 2 ans selon la catégorie. Il faut d'abord recevoir une invitation à présenter une demande. Vérifiez sur la page d'IRCC si votre pays et votre catégorie sont admissibles.</li>
<li><strong class=hl>Mobilité francophone.</strong> Un permis de travail lié à un employeur, pour un emploi hors Québec, sans EIMT. L'employeur doit déposer l'offre auprès d'IRCC.</li>
<li><strong class=hl>Entrée express.</strong> La voie vers la résidence permanente pour les travailleurs qualifiés, selon votre profil et votre note.</li>
</ul>
<h2>Pour vous repérer</h2>
<ul>
<li>Vous voulez d'abord découvrir le pays ? L'EIC est à examiner si vous remplissez l'âge et les conditions.</li>
<li>Vous avez déjà une offre d'emploi d'un employeur hors Québec ? La Mobilité francophone est à examiner.</li>
<li>Vous visez une installation durable ? Entrée express et les programmes provinciaux sont à comparer.</li>
</ul>""",
            sources=[("IRCC : à propos d'Expérience internationale Canada", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/eic/au-sujet.html"),
                     ("IRCC : EIC, présenter une demande", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/eic/presenter-demande-permis-travail.html"),
                     ("IRCC : Mobilité francophone", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/instructions-speciales/mobilite-francophone.html")]),
        en=dict(
            title='Immigrating to Canada from France: the options',
            desc='From France, several routes lead to Canada: International Experience Canada, Francophone Mobility, Express Entry. How to choose.',
            lead='There is no single entry point. The right choice depends on your age, your situation and your project.',
            body="""<p>From France, you can take these steps <strong class=hl>online, from abroad</strong>. Here are three common options.</p>
<h2>Three common options</h2>
<ul>
<li><strong class=hl>International Experience Canada (IEC).</strong> A program for young people aged 18 to 35, allowing you to work in Canada for up to 2 years depending on the category. You must first receive an invitation to apply. Check IRCC's page to see whether your country and category are eligible.</li>
<li><strong class=hl>Francophone Mobility.</strong> An employer-specific work permit for a job outside Quebec, without an LMIA. The employer must submit the offer to IRCC.</li>
<li><strong class=hl>Express Entry.</strong> The route to permanent residence for skilled workers, based on your profile and score.</li>
</ul>
<h2>Finding your way</h2>
<ul>
<li>You want to discover the country first? IEC is worth looking at if you meet the age and other conditions.</li>
<li>You already have a job offer from an employer outside Quebec? Francophone Mobility is worth looking at.</li>
<li>You are aiming for a lasting move? Compare Express Entry and the provincial programs.</li>
</ul>""",
            sources=[("IRCC: about International Experience Canada (in French)", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/eic/au-sujet.html"),
                     ("IRCC: IEC, apply for a work permit (in French)", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/eic/presenter-demande-permis-travail.html"),
                     ("IRCC: Francophone Mobility", I + "/en/immigration-refugees-citizenship/services/work-canada/permit/francophone-mobility.html")]),
    ),
    dict(
        key='guide4', slug={'fr': 'permis-de-travail-erreurs', 'en': 'work-permit-mistakes'},
        fr=dict(
            title='Permis de travail : les erreurs à éviter',
            desc="Offre d'emploi non conforme, demande incomplète, mauvais type de permis : les pièges à éviter avant de déposer votre demande de permis de travail.",
            lead="Un refus ou un retard vient souvent d'une erreur évitable. Voici les points à vérifier.",
            body="""<h2>Les erreurs à éviter</h2>
<ol>
<li><strong class=hl>Confondre permis lié à un employeur et permis ouvert.</strong> Un permis lié à un employeur vous autorise à travailler seulement pour l'employeur qui a soutenu la demande. Un permis ouvert permet de travailler pour n'importe quel employeur admissible.</li>
<li><strong class=hl>Une offre d'emploi qui ne tient pas la route.</strong> IRCC peut refuser si l'employeur n'est pas véritablement actif en affaires ou si l'offre ne correspond pas à ses besoins raisonnables.</li>
<li><strong class=hl>Oublier une étape de l'employeur.</strong> Pour certains programmes, l'employeur doit déposer l'offre et payer des frais de conformité. Sans cela, la demande peut être refusée.</li>
<li><strong class=hl>Déposer une demande incomplète.</strong> S'il manque un document ou une information, la demande peut être refusée.</li>
<li><strong class=hl>Attendre d'être au Canada.</strong> IRCC recommande de demander le permis avant de vous rendre au Canada. La demande à un point d'entrée n'est possible que si vous remplissez les conditions.</li>
<li><strong class=hl>Ne pas respecter les conditions du permis.</strong> Travailler ou étudier sans autorisation, ou enfreindre les conditions, peut compromettre vos demandes futures.</li>
</ol>
<p>Chaque situation est différente : un même refus peut avoir des causes très variées.</p>""",
            sources=[("IRCC : qu'est-ce qu'un permis de travail ouvert ?", "https://www.ircc.canada.ca/francais/centre-aide/reponse.asp?qnum=176"),
                     ("IRCC : authenticité de l'offre d'emploi", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/residents-temporaires/travailleurs-etrangers/authenticite.html"),
                     ("IRCC : présenter une demande de permis de travail", "https://ircc.canada.ca/francais/centre-aide/questions-reponses-par-sujet.asp?st=17.2")]),
        en=dict(
            title='Work permits: mistakes to avoid',
            desc='Non-compliant job offer, incomplete application, wrong type of permit: the pitfalls to avoid before you apply for a work permit.',
            lead='A refusal or a delay often comes from an avoidable mistake. Here is what to check.',
            body="""<h2>Mistakes to avoid</h2>
<ol>
<li><strong class=hl>Mixing up an employer-specific permit and an open permit.</strong> An employer-specific permit lets you work only for the employer who supported the application. An open permit lets you work for any eligible employer.</li>
<li><strong class=hl>A job offer that does not hold up.</strong> IRCC can refuse if the employer is not genuinely active in business or if the offer does not match the employer's reasonable needs.</li>
<li><strong class=hl>Missing an employer step.</strong> For some programs, the employer must submit the offer and pay a compliance fee. Without it, the application can be refused.</li>
<li><strong class=hl>Submitting an incomplete application.</strong> If a document or piece of information is missing, the application can be refused.</li>
<li><strong class=hl>Waiting until you are in Canada.</strong> IRCC recommends applying before you travel to Canada. Applying at a port of entry is only possible if you meet the conditions.</li>
<li><strong class=hl>Not respecting the permit conditions.</strong> Working or studying without authorization, or breaking conditions, can jeopardize future applications.</li>
</ol>
<p>Every situation is different: the same refusal can have very different causes.</p>""",
            sources=[("IRCC: what is an open work permit? (in French)", "https://www.ircc.canada.ca/francais/centre-aide/reponse.asp?qnum=176"),
                     ("IRCC: genuineness of a job offer (in French)", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/residents-temporaires/travailleurs-etrangers/authenticite.html"),
                     ("IRCC: apply for a work permit (in French)", "https://ircc.canada.ca/francais/centre-aide/questions-reponses-par-sujet.asp?st=17.2")]),
    ),
    dict(
        key='guide5', slug={'fr': 'residence-permanente-voies', 'en': 'permanent-residence-routes'},
        fr=dict(
            title='Résidence permanente : les principales voies',
            desc="Immigration économique, Entrée express, programmes provinciaux, parrainage familial : les grandes voies vers la résidence permanente au Canada.",
            lead="Plusieurs voies mènent à la résidence permanente. Elles reposent sur des critères différents.",
            body="""<p>Voici les grandes familles de voies. Le bon choix dépend de votre âge, de votre langue, de vos études, de votre expérience et de votre situation familiale.</p>
<ul>
<li><strong class=hl>Immigration économique.</strong> Pour les travailleurs qualifiés. Une partie passe par Entrée express (programmes fédéraux), une autre par des programmes régionaux ou pilotes, comme le Programme d'immigration au Canada atlantique, ou propres à certains secteurs.</li>
<li><strong class=hl>Programmes des candidats des provinces.</strong> Les provinces et territoires sélectionnent des candidats selon leurs besoins. Certains volets sont liés à Entrée express.</li>
<li><strong class=hl>Programmes propres au Québec.</strong> Les programmes économiques du Québec ne passent pas par Entrée express.</li>
<li><strong class=hl>Réunification familiale.</strong> Des citoyens canadiens et des résidents permanents peuvent parrainer certains proches.</li>
</ul>
<p>Les programmes changent, parfois vite : vérifiez toujours la page officielle d'IRCC avant d'agir.</p>""",
            sources=[("IRCC : explorer les programmes", "https://ircc.canada.ca/explorer-programmes"),
                     ("IRCC : catégories d'immigration économique", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/resdience-permanente/categories-immigration-economique.html"),
                     ("IRCC : voies d'accès actuelles et futures", I + "/fr/immigration-refugies-citoyennete/organisation/transparence/comites/cimm-07-nov-2023/voies-acces-rp-actuelles-futures.html")]),
        en=dict(
            title='Permanent residence: the main routes',
            desc='Economic immigration, Express Entry, provincial programs, family sponsorship: the main routes to permanent residence in Canada.',
            lead='Several routes lead to permanent residence. They rely on different criteria.',
            body="""<p>Here are the main families of routes. The right choice depends on your age, language, education, experience and family situation.</p>
<ul>
<li><strong class=hl>Economic immigration.</strong> For skilled workers. Part of it goes through Express Entry (federal programs), another part through regional or pilot programs, such as the Atlantic Immigration Program, or sector-specific ones.</li>
<li><strong class=hl>Provincial nominee programs.</strong> Provinces and territories select candidates according to their needs. Some streams are linked to Express Entry.</li>
<li><strong class=hl>Quebec-specific programs.</strong> Quebec's economic programs do not go through Express Entry.</li>
<li><strong class=hl>Family reunification.</strong> Canadian citizens and permanent residents can sponsor certain relatives.</li>
</ul>
<p>Programs change, sometimes quickly: always check IRCC's official page before acting.</p>""",
            sources=[("IRCC: explore programs", "https://ircc.canada.ca/explorer-programmes"),
                     ("IRCC: economic immigration categories (in French)", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/resdience-permanente/categories-immigration-economique.html"),
                     ("IRCC: current and future pathways (in French)", I + "/fr/immigration-refugies-citoyennete/organisation/transparence/comites/cimm-07-nov-2023/voies-acces-rp-actuelles-futures.html")]),
    ),
    dict(
        key='guide6', slug={'fr': 'audit-ou-consultation', 'en': 'audit-or-consultation'},
        fr=dict(
            title="Audit ou consultation en immigration : lequel choisir ?",
            desc="Audit Éclair ou consultation : à quoi sert chacun, et lequel choisir selon votre situation.",
            lead="Vous hésitez ? Voici les repères.",
            body=None, table=True),
        en=dict(
            title='Audit or consultation: which one to choose?',
            desc='Express Audit or consultation: what each one is for, and which to choose depending on your situation.',
            lead='Not sure? Here is how to decide.',
            body=None, table=True),
    ),
]

KEYS = [g['key'] for g in GUIDES]


def register(T, URL, OFFER_PAGES):
    """Adds the guide pages to the site's tables."""
    for g in GUIDES:
        OFFER_PAGES.append(g['key'])
        for lang in ('fr', 'en'):
            pre = '/guides/' if lang == 'fr' else '/en/guides/'
            URL[lang][g['key']] = pre + g['slug'][lang] + '/'
            T[lang]['titles'][g['key']] = g[lang]['title']
            T[lang]['descs'][g['key']] = g[lang]['desc']
