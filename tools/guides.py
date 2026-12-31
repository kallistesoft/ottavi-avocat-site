"""Eight practical guides (FR + EN), written from IRCC's public pages. General information only, no legal advice.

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
<h2>Les trois programmes</h2>
<ul>
<li><strong class=hl>Catégorie de l'expérience canadienne (CEC).</strong> Pour les travailleurs qualifiés qui ont de l'expérience de travail <strong class=hl>au Canada</strong>.</li>
<li><strong class=hl>Programme des travailleurs qualifiés (fédéral).</strong> Pour les travailleurs qualifiés qui ont de l'expérience de travail <strong class=hl>à l'étranger ou au Canada</strong>.</li>
<li><strong class=hl>Programme des travailleurs de métiers spécialisés (fédéral).</strong> Pour les personnes qui exercent un métier spécialisé.</li>
</ul>
<p>Vous ne choisissez pas le programme : <strong class=hl>IRCC détermine</strong> ceux pour lesquels votre profil est admissible.</p>
<h2>Les principales conditions</h2>
<ul>
<li><strong class=hl>Expérience de travail qualifié :</strong> un travail rémunéré, d'au moins une année de travail ou 1 560 heures au total (30 heures par semaine). Dans la CEC, cette expérience doit avoir été acquise au Canada dans les 3 années précédant la demande. Dans le Programme des travailleurs qualifiés (fédéral), elle peut l'être au Canada ou à l'étranger, dans les 10 dernières années.</li>
<li><strong class=hl>Type d'emploi :</strong> pour la CEC et le Programme des travailleurs qualifiés (fédéral), un emploi des catégories FEER 0, 1, 2 ou 3 de la CNP (FEER : formation, études, expérience et responsabilités).</li>
<li><strong class=hl>Langue :</strong> CEC, NCLC 7 pour un emploi FEER 0 ou 1, NCLC 5 pour un emploi FEER 2 ou 3. Travailleurs qualifiés (fédéral), NCLC 7. Métiers spécialisés, NCLC 5 à l'oral et NCLC 4 à l'écrit.</li>
<li><strong class=hl>Études :</strong> des études secondaires sont requises pour le Programme des travailleurs qualifiés (fédéral). Des études postsecondaires peuvent vous donner des points supplémentaires.</li>
</ul>
<h2>Les documents à préparer</h2>
<ul>
<li>Les <strong class=hl>résultats d'un test de langue</strong>, qui doivent être valides.</li>
<li>Une <strong class=hl>évaluation des diplômes d'études (EDE)</strong>, qui doit être valide, si elle s'applique à votre situation.</li>
<li>La <strong class=hl>preuve de fonds suffisants</strong>, si elle s'applique à votre programme.</li>
<li>Les détails de votre <strong class=hl>expérience de travail</strong> et, le cas échéant, votre permis de travail valide.</li>
<li>Une offre d'emploi valide, qui est facultative et peut améliorer votre note dans certains cas.</li>
</ul>
<p>IRCC détaille la liste complète sur sa page « Préparer vos documents ».</p>
<h2>Les étapes</h2>
<ol>
<li><strong class=hl>Vérifiez votre admissibilité</strong> à l'un des programmes gérés par Entrée express.</li>
<li><strong class=hl>Préparez vos documents</strong> : test de langue, EDE, preuve de fonds, expérience de travail.</li>
<li><strong class=hl>Créez un profil</strong> dans votre compte sécurisé IRCC. Vous pouvez l'interrompre et le reprendre plus tard, car vos données sont sauvegardées. Déclarez votre époux, conjoint de fait ou partenaire conjugal, même s'il ne fait pas de demande avec vous.</li>
<li><strong class=hl>Soumettez votre profil</strong> dans un délai de 60 jours. Passé ce délai, il faut tout recommencer.</li>
<li><strong class=hl>IRCC vous attribue une note</strong> avec le Système de classement global (SCG), un système de points fondé sur votre profil, vos compétences et votre expérience.</li>
<li><strong class=hl>IRCC procède à des sélections</strong> : seuls les candidats les mieux classés reçoivent une invitation à présenter une demande (IPD). Les rondes peuvent être générales, propres à un programme ou ciblées sur une catégorie.</li>
<li><strong class=hl>Après l'invitation</strong>, vous avez 60 jours pour déposer votre demande complète. Les enfants à charge ne sont à déclarer qu'à ce moment. Refuser une invitation vous remet dans le bassin.</li>
<li>IRCC rend sa décision. Son objectif est de traiter 80 % des demandes en six mois ou moins.</li>
</ol>
<h2>La note : le SCG</h2>
<p>Le Système de classement global (SCG) est un système de points qui sert à <strong class=hl>noter et classer</strong> votre profil dans le bassin. Il se compose de quatre parties :</p>
<ul>
<li><strong class=hl>Facteurs de base :</strong> âge, niveau de scolarité, maîtrise d'une langue officielle et, depuis le 3 novembre 2026, un facteur d'intégration au marché du travail. Maximum de 530 points avec époux ou conjoint de fait, et de 570 points sans.</li>
<li><strong class=hl>Facteurs liés à l'époux ou conjoint de fait :</strong> scolarité, langue et expérience de travail au Canada, jusqu'à 40 points.</li>
<li><strong class=hl>Transférabilité des compétences :</strong> combinaisons d'études, d'expérience et de langue, jusqu'à 100 points.</li>
<li><strong class=hl>Points supplémentaires :</strong> désignation par une province ou un territoire (600 points), compétences en français (jusqu'à 50 points), études postsecondaires au Canada (jusqu'à 30 points) et frère ou sœur vivant au Canada (15 points).</li>
</ul>
<p>Depuis le 3 novembre 2026, IRCC a modifié la façon d'attribuer les points pour l'expérience de travail au Canada et les offres d'emploi valides, et l'évaluation de l'impact sur le marché du travail (EIMT) n'est plus exigée pour les offres d'emploi dans Entrée express. Les critères évoluent : consultez la page officielle du SCG pour la grille à jour et utilisez la calculatrice d'IRCC pour estimer votre note.</p>
<h2>Les rondes par catégories</h2>
<p>En plus des rondes générales, IRCC organise des rondes ciblées sur une catégorie, liée à un objectif économique. Vous devez aussi être admissible à l'un des trois programmes. Les catégories actuelles sont :</p>
<ul>
<li>Compétences en français (niveau 7 minimum dans les quatre habiletés).</li>
<li>Professions de la santé et des services sociaux, des STIM, des métiers, de l'éducation et des transports (au moins 12 mois d'expérience à temps plein dans une profession visée, dans les 3 dernières années, au Canada ou à l'étranger).</li>
<li>Médecins, cadres supérieurs et chercheurs, avec de l'expérience de travail au Canada.</li>
<li>Recrues militaires qualifiées.</li>
</ul>
<p>Les catégories changent : vérifiez la liste à jour sur la page d'IRCC.</p>
<h2>À savoir</h2>
<ul>
<li>Être dans le bassin ne garantit pas une invitation : tout dépend de votre classement lors des rondes.</li>
<li>Certains éléments (test de langue, EDE, fonds, expérience) peuvent expirer. Il faut alors mettre votre profil à jour.</li>
<li>Les règles et les critères du SCG évoluent. Vérifiez la page officielle d'IRCC avant d'agir.</li>
<li>Une fausse déclaration peut entraîner un refus, une interdiction de territoire ou une interdiction de présenter une demande pendant 5 ans.</li>
</ul>""",
            sources=[("IRCC : créer un profil et entrer dans le bassin", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/soumettre-profil.html"),
                     ("IRCC : qui peut présenter une demande", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/qui-presenter-demande.html"),
                     ("IRCC : Catégorie de l'expérience canadienne", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/qui-presenter-demande/categorie-experience-canadienne.html"),
                     ("IRCC : Programme des travailleurs qualifiés (fédéral)", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/qui-presenter-demande/travailleurs-qualifies-federal.html"),
                     ("IRCC : critères du Système de classement global", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/verifier-note/criteries-scg.html"),
                     ("IRCC : sélection axée sur les catégories (en anglais)", I + "/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/rounds-invitations/category-based-selection.html"),
                     ("IRCC : aperçu d'Entrée express", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/resdience-permanente/entree-express.html"),
                     ("IRCC : note sur Entrée express", "https://rechercher.ouvert.canada.ca/notespq/record/cic%2CIRCC-2025-QP-00004")]),
        en=dict(
            title='Express Entry: how it works',
            desc='Express Entry: profile, candidate pool, CRS score, invitation to apply. How the system works, step by step, with IRCC sources.',
            lead="IRCC's online system for managing permanent residence applications from skilled workers.",
            body="""<p>Express Entry is not a program in itself: it is the <strong class=hl>online system</strong> IRCC uses to manage permanent residence applications from skilled workers, under federal economic immigration programs. Quebec's economic programs do not go through it.</p>
<h2>The three programs</h2>
<ul>
<li><strong class=hl>Canadian Experience Class (CEC).</strong> For skilled workers with eligible work experience <strong class=hl>in Canada</strong>.</li>
<li><strong class=hl>Federal Skilled Worker Program.</strong> For skilled workers with eligible work experience <strong class=hl>abroad or in Canada</strong>.</li>
<li><strong class=hl>Federal Skilled Trades Program.</strong> For people who work in a skilled trade.</li>
</ul>
<p>You do not choose the program: <strong class=hl>IRCC determines</strong> the ones your profile qualifies for.</p>
<h2>The main requirements</h2>
<ul>
<li><strong class=hl>Skilled work experience:</strong> paid work, at least one year of work or 1,560 hours in total (30 hours per week). For the CEC, it must have been gained in Canada in the 3 years before you apply. For the Federal Skilled Worker Program, it can be gained in Canada or abroad, within the last 10 years.</li>
<li><strong class=hl>Type of job:</strong> for the CEC and the Federal Skilled Worker Program, a job in TEER category 0, 1, 2 or 3 of the NOC (TEER: training, education, experience and responsibilities).</li>
<li><strong class=hl>Language:</strong> CEC, CLB 7 for a TEER 0 or 1 job, CLB 5 for a TEER 2 or 3 job. Federal Skilled Worker, CLB 7. Federal Skilled Trades, CLB 5 for speaking and listening and CLB 4 for reading and writing.</li>
<li><strong class=hl>Education:</strong> high school is required for the Federal Skilled Worker Program. Post-secondary studies can earn you extra points.</li>
</ul>
<h2>The documents to prepare</h2>
<ul>
<li>Your <strong class=hl>language test results</strong>, which must be valid.</li>
<li>An <strong class=hl>educational credential assessment (ECA)</strong>, which must be valid, if it applies to your situation.</li>
<li><strong class=hl>Proof of funds</strong>, if it applies to your program.</li>
<li>The details of your <strong class=hl>work experience</strong> and, if applicable, your valid work permit.</li>
<li>A valid job offer, which is optional and can improve your score in some cases.</li>
</ul>
<p>IRCC gives the complete list on its “Prepare your documents” page.</p>
<h2>The steps</h2>
<ol>
<li><strong class=hl>Check your eligibility</strong> for one of the programs managed through Express Entry.</li>
<li><strong class=hl>Prepare your documents</strong>: language test, ECA, proof of funds, work experience.</li>
<li><strong class=hl>Create a profile</strong> in your secure IRCC account. You can pause and resume later, because your data is saved. Declare your spouse, common-law or conjugal partner, even if they are not applying with you.</li>
<li><strong class=hl>Submit your profile</strong> within 60 days. After that, you must start over.</li>
<li><strong class=hl>IRCC gives you a score</strong> using the Comprehensive Ranking System (CRS), a points system based on your profile, skills and experience.</li>
<li><strong class=hl>IRCC holds draws</strong>: only the top-ranked candidates receive an invitation to apply (ITA). Draws can be general, program-specific or category-based.</li>
<li><strong class=hl>After the invitation</strong>, you have 60 days to submit your complete application. Dependent children only need to be declared at that point. Declining an invitation puts you back in the pool.</li>
<li>IRCC makes its decision. Its goal is to process 80% of applications in six months or less.</li>
</ol>
<h2>The score: the CRS</h2>
<p>The Comprehensive Ranking System (CRS) is a points system used to <strong class=hl>score and rank</strong> your profile in the pool. It has four parts:</p>
<ul>
<li><strong class=hl>Core factors:</strong> age, level of education, official language proficiency and, since November 3, 2026, a labour market integration factor. Maximum of 530 points with a spouse or common-law partner, and 570 points without.</li>
<li><strong class=hl>Spouse or common-law partner factors:</strong> education, language and Canadian work experience, up to 40 points.</li>
<li><strong class=hl>Skill transferability:</strong> combinations of education, experience and language, up to 100 points.</li>
<li><strong class=hl>Additional points:</strong> provincial or territorial nomination (600 points), French-language skills (up to 50 points), post-secondary education in Canada (up to 30 points) and a sibling living in Canada (15 points).</li>
</ul>
<p>Since November 3, 2026, IRCC has changed how points are awarded for Canadian work experience and valid job offers, and a labour market impact assessment (LMIA) is no longer required for job offers in Express Entry. The criteria change: check IRCC's official CRS page for the current grid, and use IRCC's calculator to estimate your score.</p>
<h2>Category-based draws</h2>
<p>Besides general draws, IRCC holds draws targeted at a category tied to an economic goal. You must also be eligible for one of the three programs. The current categories are:</p>
<ul>
<li>French-language proficiency (minimum level 7 in all four abilities).</li>
<li>Healthcare and social services, STEM, trades, education and transport occupations (at least 12 months of full-time experience in a listed occupation in the past 3 years, in Canada or abroad).</li>
<li>Physicians, senior managers and researchers, with Canadian work experience.</li>
<li>Skilled military recruits.</li>
</ul>
<p>Categories change: check the current list on IRCC's page.</p>
<h2>Good to know</h2>
<ul>
<li>Being in the pool does not guarantee an invitation: everything depends on your ranking in the draws.</li>
<li>Some items (language test, ECA, funds, experience) can expire. You then need to update your profile.</li>
<li>The rules and CRS criteria change. Check IRCC's official page before acting.</li>
<li>A false statement can lead to a refusal, inadmissibility, or a 5-year ban on applying.</li>
</ul>""",
            sources=[("IRCC: create a profile and enter the pool (in French)", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/soumettre-profil.html"),
                     ("IRCC: Express Entry, who can apply", I + "/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/who-can-apply.html"),
                     ("IRCC: Canadian Experience Class", I + "/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/who-can-apply/canadian-experience-class.html"),
                     ("IRCC: Federal Skilled Worker Program", I + "/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/who-can-apply/federal-skilled-workers.html"),
                     ("IRCC: CRS criteria (in French)", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/verifier-note/criteries-scg.html"),
                     ("IRCC: Category-based selection", I + "/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/rounds-invitations/category-based-selection.html"),
                     ("IRCC: Express Entry overview (in French)", I + "/fr/immigration-refugies-citoyennete/organisation/publications-guides/bulletins-guides-operationnels/resdience-permanente/entree-express.html"),
                     ("IRCC: note on Express Entry (in French)", "https://rechercher.ouvert.canada.ca/notespq/record/cic%2CIRCC-2025-QP-00004")]),
    ),
    dict(
        key='guide3', slug={'fr': 'immigrer-depuis-la-france', 'en': 'immigrate-from-france'},
        fr=dict(
            title='Immigrer au Canada depuis la France : les voies',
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
        key='guide7', slug={'fr': 'pvt-canada-2027-offre-emploi', 'en': 'working-holiday-2027-job-offer'},
        fr=dict(
            title="PVT Canada 2027 : les tirages avec offre d'emploi",
            desc="PVT Canada 2027 : une partie des places est réservée par tirage aux candidats avec offre d'emploi admissible. Conditions, dates et limites, selon IRCC.",
            lead="Nouveauté de la saison 2027 d'Expérience internationale Canada : des tirages réservés aux candidats du volet Vacances-travail qui ont une offre d'emploi.",
            body="""<p>Pour la saison 2027, IRCC réserve une <strong class=hl>petite partie du quota</strong> du volet Vacances-travail (le PVT) à des tirages visant les candidats qui ont reçu une offre d'emploi admissible. Aucun nombre de places n'est annoncé. Ces tirages ont lieu <strong class=hl>chaque semaine</strong>.</p>
<h2>Quelle offre d'emploi ?</h2>
<p>L'offre doit répondre à au moins une condition : l'emploi appartient à un groupe admissible de la Classification nationale des professions (profession hautement spécialisée ou secteur en pénurie de main-d'œuvre), ou le lieu de travail se trouve dans un petit centre de population, hors des grandes régions métropolitaines.</p>
<ul>
<li>Elle indique le nom et les coordonnées de l'employeur, votre nom, le titre du poste et l'adresse de travail.</li>
<li>Elle est signée et datée par l'employeur.</li>
<li>L'employeur ne figure pas sur la liste des employeurs non conformes.</li>
<li>Une offre conditionnelle est admissible.</li>
</ul>
<h2>Calendrier</h2>
<p>Pour l'instant, IRCC n'accepte pas encore les offres : la marche à suivre sera publiée pendant la saison 2027. Les offres seront acceptées jusqu'au <strong class=hl>31 mars 2027</strong>.</p>
<h2>Ce que cela change</h2>
<p>Il faut d'abord créer et soumettre son profil EIC, puis transmettre la preuve de l'offre. Une offre admissible augmente les chances de recevoir une invitation, sans la garantir. Une invitation obtenue par ce tirage permet de demander le permis de travail ouvert. Sans offre d'emploi, vous pouvez toujours entrer dans le bassin et participer aux tirages habituels.</p>
<p>Les règles peuvent encore changer : vérifiez toujours la page officielle d'IRCC avant d'agir.</p>""",
            sources=[("IRCC : tirages pour les candidats du volet Vacances-travail ayant une offre d'emploi", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/eic/admisibilite/vt-offre-emploi.html")]),
        en=dict(
            title='Working Holiday 2027: draws for candidates with a job offer',
            desc='Canada Working Holiday 2027: part of the places is reserved by draw for candidates with an eligible job offer. Conditions, dates and limits, per IRCC.',
            lead='New for the 2027 International Experience Canada season: draws reserved for Working Holiday candidates who have a job offer.',
            body="""<p>For the 2027 season, IRCC reserves a <strong class=hl>small part of the quota</strong> of the Working Holiday category for draws aimed at candidates who have received an eligible job offer. No number of places has been announced. These draws are held <strong class=hl>every week</strong>.</p>
<h2>Which job offer?</h2>
<p>The offer must meet at least one condition: the job belongs to an eligible group of the National Occupational Classification (highly skilled occupation or labour-shortage sector), or the workplace is in a small population centre, outside the large metropolitan areas.</p>
<ul>
<li>It shows the employer's name and contact details, your name, the job title and the work address.</li>
<li>It is signed and dated by the employer.</li>
<li>The employer is not on the list of non-compliant employers.</li>
<li>A conditional offer is eligible.</li>
</ul>
<h2>Timeline</h2>
<p>For now, IRCC is not accepting offers yet: how to submit one will be published during the 2027 season. Offers will be accepted until <strong class=hl>March 31, 2027</strong>.</p>
<h2>What it changes</h2>
<p>You first create and submit your IEC profile, then send proof of the offer. An eligible offer improves your chances of receiving an invitation, without guaranteeing it. An invitation received through this draw lets you apply for the open work permit. Without a job offer, you can still enter the pool and take part in the regular draws.</p>
<p>The rules may still change: always check IRCC's official page before acting.</p>""",
            sources=[("IRCC: draws for Working Holiday candidates with a job offer (in French)", I + "/fr/immigration-refugies-citoyennete/services/travailler-canada/eic/admisibilite/vt-offre-emploi.html")]),
    ),
    dict(
        key='guide8', slug={'fr': 'score-scg-entree-express', 'en': 'crs-score-express-entry'},
        fr=dict(
            title="Score SCG Entrée express : comment il est calculé",
            desc="Score SCG d'Entrée express : les quatre blocs de points (capital humain, conjoint, transférabilité, points supplémentaires) et le nouveau facteur du 3 novembre 2026.",
            lead="Le Système de classement global (SCG) note votre profil et vous classe dans le bassin d'Entrée express. Voici comment les points sont répartis, selon IRCC.",
            body="""<p>Le SCG est un <strong class=hl>système de points</strong> : IRCC évalue votre profil et vous classe dans le bassin de candidats d'Entrée express. Le détail ci-dessous reprend les maximums publiés par IRCC. Le calcul de votre note exacte dépend de votre situation : utilisez toujours le calculateur officiel.</p>
<h2>Les quatre blocs</h2>
<ul>
<li><strong class=hl>A. Capital humain</strong> : au maximum 570 points sans époux ou conjoint de fait, 530 avec.</li>
<li><strong class=hl>B. Facteurs liés à l'époux ou conjoint de fait</strong> : jusqu'à 40 points (uniquement si vous avez un conjoint).</li>
<li><strong class=hl>C. Transférabilité des compétences</strong> : jusqu'à 100 points.</li>
<li><strong class=hl>D. Points supplémentaires</strong> : jusqu'à 600 points.</li>
</ul>
<h2>Dans le bloc A (sans conjoint / avec conjoint)</h2>
<ul>
<li>Âge : jusqu'à 110 / 100 points.</li>
<li>Niveau de scolarité : jusqu'à 150 / 140.</li>
<li>Langues officielles : jusqu'à 160 / 150, dont 136 / 128 pour la première langue et 24 / 22 pour la seconde.</li>
<li>Facteur d'intégration au marché du travail : jusqu'à 150 / 140.</li>
</ul>
<h2>Nouveau depuis le 3 novembre 2026</h2>
<p>Le facteur d'intégration au marché du travail combine l'expérience de travail au Canada et les professions à salaire élevé, ou bien une offre d'emploi à salaire élevé, mais jamais les deux. Selon IRCC, une étude d'impact sur le marché du travail (EIMT) n'est plus exigée pour ces offres d'emploi.</p>
<h2>Les points supplémentaires (bloc D)</h2>
<ul>
<li>Désignation d'une province ou d'un territoire : jusqu'à 600 points.</li>
<li>Frère ou sœur au Canada (18 ans ou plus, citoyen ou résident permanent) : 15 points.</li>
<li>Français (NCLC 7 ou plus dans les quatre habiletés) : 25 points, ou 50 points si votre niveau d'anglais est CLB 5 ou plus dans les quatre habiletés.</li>
<li>Études postsecondaires au Canada : 15 points pour un titre de un ou deux ans, 30 points pour un titre de trois ans ou plus.</li>
</ul>
<p>Une note élevée ne garantit rien : IRCC invite les candidats par rondes, et la note minimale change à chaque ronde. Vérifiez toujours la page officielle avant d'agir.</p>""",
            sources=[("IRCC : critères du Système de classement global (SCG)", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/verifier-note/criteries-scg.html")]),
        en=dict(
            title='Express Entry CRS score: how it is calculated',
            desc='Express Entry CRS score: the four blocks of points (human capital, spouse, skill transferability, additional points) and the new factor from November 3, 2026.',
            lead="The Comprehensive Ranking System (CRS) scores your profile and ranks you in the Express Entry pool. Here is how the points are split, according to IRCC.",
            body="""<p>The CRS is a <strong class=hl>points system</strong>: IRCC assesses your profile and ranks you in the Express Entry pool. The breakdown below uses the maximums published by IRCC. Your exact score depends on your situation: always use the official calculator.</p>
<h2>The four blocks</h2>
<ul>
<li><strong class=hl>A. Human capital</strong>: at most 570 points without a spouse or common-law partner, 530 with one.</li>
<li><strong class=hl>B. Spouse or common-law partner factors</strong>: up to 40 points (only if you have a partner).</li>
<li><strong class=hl>C. Skill transferability</strong>: up to 100 points.</li>
<li><strong class=hl>D. Additional points</strong>: up to 600 points.</li>
</ul>
<h2>Inside block A (without / with a partner)</h2>
<ul>
<li>Age: up to 110 / 100 points.</li>
<li>Level of education: up to 150 / 140.</li>
<li>Official languages: up to 160 / 150, including 136 / 128 for the first language and 24 / 22 for the second.</li>
<li>Labour market integration factor: up to 150 / 140.</li>
</ul>
<h2>New since November 3, 2026</h2>
<p>The labour market integration factor combines Canadian work experience and high-wage occupations, or else a high-wage job offer, but never both. According to IRCC, a labour market impact assessment (LMIA) is no longer required for these job offers.</p>
<h2>Additional points (block D)</h2>
<ul>
<li>Provincial or territorial nomination: up to 600 points.</li>
<li>Brother or sister in Canada (18 or older, citizen or permanent resident): 15 points.</li>
<li>French (NCLC 7 or higher in all four abilities): 25 points, or 50 points if your English is CLB 5 or higher in all four abilities.</li>
<li>Canadian post-secondary education: 15 points for a one- or two-year credential, 30 points for a credential of three years or more.</li>
</ul>
<p>A high score guarantees nothing: IRCC invites candidates in rounds, and the cut-off changes every round. Always check the official page before acting.</p>""",
            sources=[("IRCC: Comprehensive Ranking System (CRS) criteria (in French)", I + "/fr/immigration-refugies-citoyennete/services/immigrer-canada/entree-express/verifier-note/criteries-scg.html")]),
    ),
    dict(
        key='guide6', slug={'fr': 'audit-ou-consultation', 'en': 'audit-or-consultation'},
        fr=dict(
            title="Consultation Flash ou stratégique : laquelle choisir ?",
            desc="Consultation Flash ou consultation stratégique en immigration : à quoi sert chacune et laquelle choisir selon votre situation.",
            lead="Vous hésitez ? Voici les repères.",
            body=None, table=True),
        en=dict(
            title='Flash or strategy consultation: which one to choose?',
            desc='Flash or strategy consultation: what each one is for and which to choose depending on your situation.',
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
