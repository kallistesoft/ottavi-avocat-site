"""Builds the Ottavi Law Firm site: writes the pages (FR at the root, EN under /en/) and sitemap.xml from tools/content.py.

Usage: python3 tools/build.py

Templates use root-absolute links ("/services/"); they are rewritten to relative links on output so the site
works at a domain root or in a subfolder.
"""
import hashlib
import html
import json
import os
import posixpath
import re
import shutil
import subprocess

from legal import DRAFT_NOTE, LEGAL, UPDATED
import guides as G
from actus import ARTICLES, body_html, date_fr
from content import (PORTAL, CANIMMIKIT_ANDROID, CANIMMIKIT_IOS, EBOOK_EMPLOI, ADDRESS, AUDIT, GIFT, CALENDLY, CALENDLY_FLASH, DISCOVERY, CV_FREE, EBOOK, EMAIL, FR_ONLY, GUIDE_IMMIGRER, HIDDEN_PAGES, INSTALL_GUIDE, INSTA, LEGAL_PAGES, COACHING_BOOKING, MASTERCLASS_ORDER, NEWSLETTER, OFFER_PAGES, PAGES,
                     PHONE, PHONE_TEL, SITE, T, TOOL_PAGES, URL)

G.register(T, URL, OFFER_PAGES)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def asset_version(rel_path):
    """Short hash of an asset, added as ?v= so browsers fetch the new file after each change."""
    with open(os.path.join(ROOT, rel_path), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()[:8]

ICONS = {
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'insta': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.8"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    'timer': '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.5 1.5M10 3h4M12 3v2.5M18.5 6.5l1.5-1.5"/>',
    'money': '<circle cx="12" cy="9" r="6"/><path d="M14 7h-2.8a1.4 1.4 0 0 0 0 2.8h1.6a1.4 1.4 0 0 1 0 2.8H10M12 5.8v1.2M12 12.6v1.2"/><path d="M3 21l3-3h5"/>',
    'compass': '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M8 10.5l2 2 3.5-4"/>',
}


def ico(kind, size=20, cls='ico'):
    return (f'<svg class="{cls}" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[kind]}</svg>')


def li(items, cls=''):
    return ''.join(f'<li>{ico("check", 18) if cls == "checks" else ""}<span>{i}</span></li>' for i in items)


BRAND = ('<span class="brand-rule" aria-hidden="true"></span>'
         '<span class="brand-text"><span class="brand-name">Ottavi</span><span class="brand-sub">Law Firm</span></span>')


# Client questionnaires under /formulaire/.
FORM_PAGES = ('form', 'formRP', 'formHV', 'formIEC')


# Paid PDF guides are no longer offered (owner, 2026-12-31): their pages stay for old links, unlinked and unindexed.
UNLISTED = ('guidesPdf', 'ebookEmploi')


def nav_keys(lang):
    """Menu entries: the French site also has an "Emploi" tab (the job-search guide page, French only)."""
    keys = [k for k in PAGES if k not in UNLISTED]
    if lang == 'fr':
        keys.insert(keys.index('ressources') + 1, 'actualites')
    return keys


def header(lang, page):
    t, u = T[lang], URL[lang]
    nav = '\n'.join(
        f'        <a href="{u[k]}"' + (' aria-current="page"' if k == page else '') + f'>{t["nav"][k]}</a>'
        for k in nav_keys(lang)[1:])
    if lang == 'fr':  # preview 2026-12-28: menu by need; Guides PDF sits under Ressources, Contact in the footer
        items = [('accompagnement', 'Formules'), ('services', 'Immigrer'), ('coaching', "S'installer"), ('ressources', 'Ressources'),
                 ('actualites', t['nav']['actualites']), ('cabinet', t['nav']['cabinet'])]
        nav = '\n'.join(f'        <a href="{u[k]}"' + (' aria-current="page"' if k == page else '') + f'>{label}</a>'
                        for k, label in items)

    def lang_item(code):
        if code == lang:
            return f'<span lang="{code}" aria-current="true">{code.upper()}</span>'
        return f'<a href="{URL[code][page]}" lang="{code}" hreflang="{code}">{code.upper()}</a>'

    if page in FORM_PAGES:
        # Questionnaires (/formulaire/…): the firm's name only, no menu, language switch or booking button.
        return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
  <div class="wrap header-row">
    <span class="brand">{BRAND}</span>
  </div>
</header>'''
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="{u["home"]}" aria-label="{t["homeLabel"]}">{BRAND}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" data-open="{t["menu"]}" data-close="{t["close"]}">
      {ico("menu", 22, "ico ico-open")}{ico("close", 22, "ico ico-close")}<span class="menu-label">{t["menu"]}</span>
    </button>
    <div class="header-panel" id="site-nav">
      <nav class="nav" aria-label="{t["navLabel"]}">
{nav}
      </nav>
      <div class="header-actions">
        <div class="lang" role="group" aria-label="{t["langLabel"]}">{lang_item("fr")}<span class="sep" aria-hidden="true"></span>{lang_item("en")}</div>
        <a class="btn btn-primary btn-sm" href="{u["quiz"]}">{"Commencer" if lang == "fr" else "Start"}</a>
      </div>
    </div>
  </div>
</header>'''


def footer(lang, page=''):
    if page in FORM_PAGES:
        return ''  # questionnaires: no footer and no phone bar (owner)
    t, u = T[lang], URL[lang]
    book = (f'<a class="btn btn-primary" href="{EBOOK_EMPLOI or u["contact"]}" rel="noopener">Obtenir le guide</a>' if page == 'ebookEmploi'
            else f'<a class="btn btn-primary" href="{MASTERCLASS_ORDER}" rel="noopener">Réserver ma place</a>' if page == 'masterclass'
            else f'<a class="btn btn-primary" href="{COACHING_BOOKING}" rel="noopener">Réserver</a>' if page == 'coaching'
            else f'<a class="btn btn-primary" href="{u["quiz"]}">{t["mobileAudit"]}</a>')
    second = (f'<a class="btn btn-ghost" href="{u["quiz"]}">{t["mobileAudit"]}</a>' if page in ('ebookEmploi', 'masterclass', 'coaching')
              else f'<a class="btn btn-ghost" href="{CALENDLY}" rel="noopener">{t["mobileBook"]}</a>')
    if page == 'auditWorker':  # hidden page for people who still have the link: it keeps selling the audit
        book = f'<a class="btn btn-primary" href="{AUDIT}" rel="noopener">{t["auditCta"]}</a>'
        second = f'<a class="btn btn-ghost" href="{CALENDLY}" rel="noopener">{t["mobileBook"]}</a>'
    links = '\n'.join(f'        <a href="{u[k]}">{t["nav"][k]}</a>' for k in nav_keys(lang))
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-cols">
      <div class="footer-brand">
        <a class="brand brand-light" href="{u["home"]}" aria-label="{t["homeLabel"]}">{BRAND}</a>
        <p>{t["tagline"]}</p>
      </div>
      <nav class="footer-nav" aria-label="{t["footNav"]}">
        <h2 class="footer-title">{t["footNavTitle"]}</h2>
{links}
      </nav>
      <div class="footer-contact">
        <h2 class="footer-title">{t["footContact"]}</h2>
        <a href="tel:{PHONE_TEL}">{ico("phone", 18)}{PHONE}</a>
        <a href="mailto:{EMAIL}">{ico("mail", 18)}{EMAIL}</a>
        <a href="{INSTA}">{ico("insta", 18)}@poughon_immigration</a>
        <address>{t["address"]}</address>
      </div>
    </div>
    <p class="footer-disclaimer">{t["disclaimer"]}</p>
    <div class="footer-bottom">
      <span>{t["legal"]}</span>
      <span>© 2026 Ottavi Law Firm · <a href="{u["cgv"]}">{t["legalNav"]["cgv"]}</a> · <a href="{u["privacy"]}">{t["legalNav"]["privacy"]}</a></span>
    </div>
  </div>
</footer>
<div class="mobile-bar">
  {second}
  {book}
</div>{quiz_teaser(lang, page)}'''


def quiz_teaser(lang, page):
    """Discreet CanImmiKit box: slides in after a delay or half a page, once per visitor (assets/site.js). The free-tool box was retired (owner, 2026-12-20)."""
    if page in ('quiz', 'auditWorker', 'ebookEmploi', 'canimmikit', 'relecture', 'masterclass', 'coaching') or page in LEGAL_PAGES or page in HIDDEN_PAGES:
        return ''
    t = T[lang]
    html_ = f'''
<aside class="quiz-teaser app-teaser" hidden aria-label="{t["appTeaserLabel"]}">
  <div class="quiz-teaser-text">
    <span class="free-badge on-dark">{t["appTeaserBadge"]}</span>
    <strong>{t["appTeaserTitle"]}</strong>
    <span>{t["appTeaserText"]}</span>
  </div>
  <a class="btn quiz-teaser-cta" href="{URL['fr']['canimmikit'] if lang == 'fr' else URL[lang]['ressources'] + '#appli'}">{t["appTeaserCta"]}</a>
  <button type="button" class="quiz-teaser-close" aria-label="{t["teaserClose"]}">{ico("close", 18)}</button>
</aside>'''
    if page == 'ressources':   # the Resources page already holds the CanImmiKit section
        return ''
    return html_


def page_head(eyebrow, title, lead='', badge=''):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    badge_html = f'<span class="free-badge on-dark lg">{badge}</span>\n    ' if badge else ''
    return f'''<section class="page-head">
  <div class="wrap">
    {badge_html}<span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    {lead_html}
  </div>
</section>'''


def section_head(eyebrow, title, lead='', center=False):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    return f'''<div class="section-head{' center' if center else ''}">
      <span class="eyebrow">{eyebrow}</span>
      <h2>{title}</h2>
      {lead_html}
    </div>'''


def price(amount, unit='', note=''):
    unit_html = f'<span class="price-unit">{unit}</span>' if unit else ''
    note_html = f'<span class="price-note">{note}</span>' if note else ''
    return f'<div class="price"><span class="price-amount">{amount}</span>{unit_html}{note_html}</div>'


def audit_after(lang):
    """Small print right under an audit button: timeframe, refunds, what happens after payment."""
    return '<ul class="after-buy">' + ''.join(f'<li>{x}</li>' for x in T[lang]['auditAfter']) + '</ul>'


def short_bio(lang):
    """Round photo and two lines on who reviews the audit."""
    t, u = T[lang], URL[lang]
    return f'''<div class="short-bio">
      <img src="/assets/vanessa-poughon-toge.jpg" alt="{t["photoLabel"]}" width="800" height="1000" loading="lazy">
      <div>
        <h3 class="mini-title">{t["shortBioTitle"]}</h3>
        <p>{t["shortBio"]}</p>
        <a class="link-arrow" href="{u["cabinet"]}">{t["shortBioCta"]}{ico("arrow", 18)}</a>
      </div>
    </div>'''


def offers(lang):
    """The ways to work with her, from the lightest to the most complete."""
    t, u = T[lang], URL[lang]
    return [
        dict(key='flash', need=t['needs']['flash'], title=t['flash'], blurb=t['flashBlurb'],
             price=price(t['flashPrice'], t['taxes']), href=CALENDLY_FLASH, cta=t['consultCta']),
        dict(key='consult', need=t['needs']['consult'], title=t['consult'], blurb=t['consultBlurb'],
             price=price(t['consultPrice'], t['taxes']), href=CALENDLY, cta=t['consultCta']),
        dict(key='mandate', need=t['needs']['mandate'], title=t['mandate'], blurb=t['mandateBlurb'],
             price=price(t['mandatePrice']), href=u['contact'], cta=t['mandateCta']),
    ]


def resource_cards(lang, heading='h3'):
    t = T[lang]
    install_href = INSTALL_GUIDE or URL[lang]['contact']
    return f'''<div class="res-grid">
      <article class="res-card">
        <div class="res-thumb cv" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
        <div class="res-body">
          <span class="tag">{t["free"]}</span>
          <{heading}>{t["cv"]}</{heading}>
          <a class="link-arrow" href="{CV_FREE}" rel="noopener">{t["cvCta"]}{ico("arrow", 18)}</a>
        </div>
      </article>
      <article class="res-card">
        <div class="res-thumb guide install" aria-hidden="true"><span>S'installer au Canada</span><small>Guide pratique</small></div>
        <div class="res-body">
          <span class="tag">{t["free"]}</span>
          <{heading}>{t["installGuide"]}</{heading}>
          <ul class="checks">{li(t["installPoints"], "checks")}</ul>
          <a class="link-arrow" href="{install_href}" rel="noopener">{t["guideCta"]}{ico("arrow", 18)}</a>
        </div>
      </article>
    </div>'''


def home_coaching(lang):
    """Coaching and masterclass given by Jean-François (owner, 2026-12-28). French pages only."""
    if lang != 'fr':
        return ''
    u = URL[lang]
    return f'''<section class="section tint" id="installation">
  <div class="wrap">
    {section_head("Nouveau", "S'installer au Canada : coaching et masterclass", "Deux services animés par Jean-François Poughon. Il n'est ni avocat ni consultant réglementé en immigration, et n'est pas accrédité en conseil financier.")}
    <div class="choose">
      <article class="choose-row">
        <p class="choose-need">Coaching individuel avec Jean-François (1 h sur Teams) : province, démarches, logement, emploi et budget.</p>
        <a class="btn btn-primary" href="{u["coaching"]}"><span class="btn-name">Coaching d'installation</span><span class="btn-price">100&nbsp;€ <small class="cad">(150&nbsp;$)</small></span></a>
      </article>
      <article class="choose-row">
        <p class="choose-need">Masterclass avec Jean-François, le 23 janvier 2027 : banque, crédit, épargne et achat d'une maison. 50 $ jusqu'au 15 janvier, puis 70 $.</p>
        <a class="btn btn-primary" href="{u["masterclass"]}"><span class="btn-name">Système financier canadien</span><span class="btn-price">50 $</span></a>
      </article>
    </div>
    <p class="choose-note">Prix en $ CAD, taxes en sus s'il y a lieu. Information générale : aucun conseil juridique, en immigration ou financier personnalisé.</p>
  </div>
</section>'''


# Indicative euro amounts, same rate as the plans (owner, 2026-12-31). Billing stays in Canadian dollars.
EUROS = {'2880': '1&nbsp;890', '5950': '3&nbsp;900', '260': '170', '150': '100', '19': '13', '29': '19', '39': '26',
         '49': '32', '50': '33', '70': '46', '1000': '660', '1350': '890', '2300': '1&nbsp;510', '3750': '2&nbsp;460'}
EUR_NOTE = '<p class="eur-note">Euros indicatifs ; facturation en dollars canadiens.</p>'


def euro(price):
    """« 260 $ » becomes euros first, Canadian dollars in small. English prices ($260) stay as they are."""
    digits = re.sub(r'\D', '', price.replace('&nbsp;', ''))
    if not price.endswith('$') or digits not in EUROS:
        return price
    return f'{EUROS[digits]}&nbsp;€ <small class="cad">({price})</small>'


_SP = r'(?:&nbsp;|&#160;|[ \u00a0\u202f])'
_PRICE = re.compile(rf'(?<![\d,.])(?:(?P<fr>\d{{1,3}}(?:{_SP}?\d{{3}})*){_SP}?\$|\$(?P<en>\d{{1,3}}(?:,\d{{3}})*)(?![\d.,]\d))(?P<cad>{_SP}CAD)?')


def euros_first(html, lang):
    """Every price of ours shows euros first and Canadian dollars in small (owner, 2026-12-31).
    Only text is rewritten: not attributes, scripts, form options or what is already converted."""
    def swap(m):
        key = re.sub(r'\D', '', re.sub(_SP, '', m.group('fr') or m.group('en')))
        if key not in EUROS:
            return m.group(0)
        eur = EUROS[key] if lang == 'fr' else EUROS[key].replace('&nbsp;', ',')
        return (f'{eur}&nbsp;€' if lang == 'fr' else f'€{eur}') + f' <small class="cad">({m.group(0)})</small>'
    keep = r'(<script.*?</script>|<option.*?</option>|<small class="cad">.*?</small>|<[^>]+>)'
    parts = re.split(keep, html, flags=re.S)
    return ''.join(p if i % 2 else _PRICE.sub(swap, p) for i, p in enumerate(parts))


def offer_card(need, title, price, href):
    external = '' if href.startswith(('/', '#')) else ' rel="noopener"'
    return (f'<article class="choose-row"><p class="choose-need">{need}</p><a class="btn btn-primary" href="{href}"{external}>'
            f'<span class="btn-name">{title}</span><span class="btn-price" style="white-space:nowrap">{euro(price)}</span></a></article>')


def carte_cards(lang):
    """The à la carte services, shown wherever the plans are offered."""
    t, u, fr = T[lang], URL[lang], lang == 'fr'
    price_of = {o['key']: re.search(r'price-amount">(.*?)</span>', o['price']).group(1) for o in offers(lang)}
    carte = [offer_card('Choisir ma stratégie d\'immigration' if fr else 'Choose my immigration strategy',
                        'Consultation 1&nbsp;h avec Me Poughon' if fr else '1-hour consultation', price_of['consult'], CALENDLY),
             offer_card('Poser une question précise' if fr else 'Ask a specific question',
                        'Consultation Flash 20&nbsp;min' if fr else 'Flash consultation, 20 min', price_of['flash'], CALENDLY_FLASH)]
    if fr:
        carte.append(offer_card('Préparer mon installation', 'Coaching 1&nbsp;h avec le coach', '150&nbsp;$', u['coaching']))
    carte.append(offer_card('Confier mon dossier' if fr else 'Hand over my file', 'Mandat complet' if fr else 'Full mandate', price_of['mandate'], u['contact']))
    return carte


def jef_link(label='Qui est le coach ? Découvrir Jean-François'):
    return f'<p class="jef-link"><a class="btn btn-outline btn-sm" href="{URL["fr"]["jeanfrancois"]}">{label}</a></p>'


def jef_mini():
    """Short introduction of Jean-François near the top of a page (owner, 2026-12-31)."""
    return (f'<a class="jef-mini" href="{URL["fr"]["jeanfrancois"]}">'
            '<img src="/assets/jean-francois-poughon.jpg" alt="Jean-François Poughon" width="64" height="64">'
            '<span><strong>Jean-François Poughon</strong><span>Coach carrière, installation et intégration canadienne</span><em>Qui est-il ? Découvrir son parcours</em></span></a>')


def parcours(lang):
    """The path the whole site leads with (owner, 2026-12-30): quiz, free 15-minute call, then a plan or à la carte."""
    t, u, fr = T[lang], URL[lang], lang == 'fr'
    price_of = {o['key']: re.search(r'price-amount">(.*?)</span>', o['price']).group(1) for o in offers(lang)}
    def step(ident, tint, eyebrow, title, lead, inner):
        return f'''<section class="section {tint}" id="{ident}">
  <div class="wrap">
    {section_head(eyebrow, title, lead)}
    {inner}
  </div>
</section>'''
    def button(href, label):
        external = '' if href.startswith('/') else ' rel="noopener"'
        return f'<div class="btn-row" style="justify-content:center"><a class="btn btn-primary btn-gold" href="{href}"{external}>{label}</a></div>'
    one = step('etape-1', 'choose-section', 'Étape 1' if fr else 'Step 1',
               'Faites le questionnaire' if fr else 'Take the quiz',
               'Gratuit : quelques questions sur votre situation et votre projet.' if fr else 'Free: a few questions about your situation and your project.',
               button(u['quiz'], 'Commencer le questionnaire' if fr else 'Start the quiz'))
    two = step('etape-2', 'tint', 'Étape 2' if fr else 'Step 2',
               'Rencontre gratuite de 15 minutes' if fr else 'Free 15-minute call',
               'Une fois le questionnaire rempli, vous recevez le lien pour la réserver. Un premier point sur votre situation, sans conseil juridique.' if fr else 'Once you have done the quiz, you get the link to book it. A first look at your situation, no legal advice.',
               '')
    carte = carte_cards(lang)
    card = offer_card
    def block(title, sub, cards):
        return f'<div class="o3-block"><h3 class="o3-title">{title}</h3><p class="o3-sub">{sub}</p><div class="choose">{"".join(cards)}</div></div>'
    plans = ''
    if fr:
        plans = block('Les formules', 'Tout un accompagnement : immigration, emploi, installation',
                      [card('Une personne seule<span class="o3-duree">Durée de l\'accompagnement : 6&nbsp;mois</span>', 'Formule Solo', '2&nbsp;880&nbsp;$', u['accompagnement']),
                       card('Une famille<span class="o3-duree">Durée de l\'accompagnement : 9&nbsp;mois</span>', 'Formule Tribu', '5&nbsp;950&nbsp;$', u['accompagnement'])]) + jef_link() + EUR_NOTE + '<p class="o3-or">ou</p>'
    offers_html = plans + block('À la carte' if fr else 'One by one', 'Un seul service à la fois' if fr else 'One service at a time', carte)
    three = step('etape-3', 'tint', 'Étape 3' if fr else 'Step 3',
                 'Choisir mon accompagnement selon la taille de mon foyer' if fr else 'Choose your support based on your household size',
                 '', f'<div class="o3">{offers_html}</div><p class="choose-note">{t["feesShort"]}</p>' + (
                     f'<p class="fine">Le coach, Jean-François Poughon, n\'est ni avocat ni consultant réglementé en immigration.</p>'
                     f'<p><a class="link-arrow" href="{u["masterclass"]}">Masterclass{ico("arrow", 18)}</a></p>'
                     f'<p><a class="link-arrow" href="{u["relecture"]}">Relecture Entrée express{ico("arrow", 18)}</a></p>'
                     f'<p><a class="link-arrow" href="{u["ressources"]}">Ressources gratuites{ico("arrow", 18)}</a></p>' if fr else ''))
    return one + '\n\n' + two + '\n\n' + three


def formules_band(lang):
    """End of the other pages: the plans always offered together with à la carte (owner, 2026-12-31)."""
    fr, u = lang == 'fr', URL[lang]
    def gold(href, label):
        return f'<a class="btn btn-primary btn-gold" href="{href}">{label}</a>'
    buttons = ''
    if fr:
        buttons = gold(u['accompagnement'], f'Formule Solo, {euro("2&nbsp;880&nbsp;$")}') + gold(u['accompagnement'], f'Formule Tribu, {euro("5&nbsp;950&nbsp;$")}')
    buttons += gold(u['accompagnement'] + '#a-la-carte' if fr else u['home'] + '#etape-3', 'Services à la carte' if fr else 'Our services')
    return f'''<section class="section tint" id="formules">
  <div class="wrap">
    {section_head("Votre accompagnement" if fr else "Our support", "Formule ou à la carte" if fr else "Services one by one",
                  "Commencez par le questionnaire gratuit, puis choisissez." if fr else "Start with the free quiz, then choose.")}
    {EUR_NOTE if fr else ""}
    <div class="band-btns">{buttons}<a class="btn btn-outline" href="{u["quiz"]}">{"Commencer le questionnaire" if fr else "Start the quiz"}</a></div>
    {jef_link() if fr else ""}
  </div>
</section>'''


# Pages that end with the plans; the home page shows them first.
FORMULES_PAGES = ('coaching', 'masterclass', 'relecture', 'cabinet', 'ressources', 'actualites', 'contact', 'jeanfrancois', 'canimmikit', 'ebookEmploi')


def home(lang):
    t, u = T[lang], URL[lang]
    trust_icons = ['shield', 'globe']
    trust = ''.join(f'<li>{ico(i, 22)}<span>{s}</span></li>' for i, s in zip(trust_icons, t['trust']))
    rows = ''
    for o in offers(lang):
        external = '' if o['href'].startswith('/') else ' rel="noopener"'
        rows += f'''
      <article class="choose-row{' featured' if o.get('featured') else ''}">
        {('<span class="choose-badge">' + t["startBadge"] + '</span>') if o.get('featured') else ''}
        <p class="choose-need">{o["need"]}</p>
        <a class="btn btn-primary" href="{o["href"]}"{external}><span class="btn-name">{o["title"]}</span><span class="btn-price">{re.search(r'price-amount">(.*?)</span>', o["price"]).group(1)}</span></a>
      </article>'''
    page = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <h1>{t["heroTitle"]}</h1>
      <p class="lead">{t["tagline"]}</p>
      <nav class="hero-pills" aria-label="{t["heroPrimary"]}">
        <a class="pill pill-main" href="{u["quiz"]}">{"Commencer le questionnaire" if lang == "fr" else "Start the quiz"}</a>
      </nav>
    </div>
    <figure class="hero-photo">
      <img src="/assets/vanessa-poughon-toge.jpg" alt="{t["photoLabel"]}" width="800" height="1000" fetchpriority="high">
      <figcaption class="eyebrow photo-cap">{t["eyebrow"]}</figcaption>
    </figure>
  </div>
  <div class="wrap">
    <ul class="trust">{trust}</ul>
  </div>
</section>

{parcours(lang)}

{home_coaching(lang)}

<section class="section dark">
  <div class="wrap about">
    <div class="about-text">
      <span class="eyebrow">{t["aboutEyebrow"]}</span>
      <h2>{"Me " if lang == "fr" else ""}Vanessa Poughon</h2>
      <p>{t["bio"][0]}</p>
      <a class="link-arrow" href="{u["cabinet"]}">{t["aboutCta"]}{ico("arrow", 18)}</a>
    </div>
    <blockquote class="about-quote">{t["bio"][-1]}<cite>{"Me " if lang == "fr" else ""}Vanessa Poughon</cite></blockquote>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    {section_head(t["resEyebrow"], t["resTitle"], t["resLead"])}
    <a class="link-arrow" href="{u["ressources"]}">{t["nav"]["ressources"]}{ico("arrow", 18)}</a>
  </div>
</section>

<section id="newsletter" class="section">
  <div class="wrap">
    <div class="newsletter">
      <div>
        <span class="eyebrow">Newsletter</span>
        <h2>{t["nlBlurb"]}</h2>
      </div>
      <a class="btn btn-primary btn-lg" href="{NEWSLETTER}" rel="noopener">{t["subscribe"]}</a>
    </div>
  </div>
</section>

{final_cta(lang)}'''

    if lang != 'fr':
        return page
    # French: the three steps, the firm and the newsletter.
    hero = page[:page.index('<section class="section choose-section" id="etape-1">')]
    about = page[page.index('<section class="section dark">'):page.index('<section class="section tint">', page.index('<section class="section dark">'))]
    about = about.replace('<p>{}</p>'.format(t['bio'][0]), '<p>{}</p>\n      <p>Arrivée de France en 2020 avec son mari et leur enfant, Me Poughon connaît de l\'intérieur les questions que pose un tel projet. Quelle stratégie migratoire adopter ? Elle y répond en tant qu\'avocate. Dans quelle province s\'installer, par quelles premières démarches commencer ? Avec Jean-François, elle partage leur vécu et leurs astuces d\'installation.</p>'.format(t['bio'][0]))
    news = page[page.index('<section id="newsletter"'):]
    return hero + parcours(lang) + '\n\n' + about + news


def final_cta(lang):
    t, u = T[lang], URL[lang]
    return f'''<section class="final-cta">
  <div class="wrap final-inner">
    <div>
      <h2>{t["finalTitle"]}</h2>
      <p>{t["finalLead"]}</p>
    </div>
    <div class="btn-row">
      <a class="btn btn-light btn-lg" href="{u["quiz"]}">{"Commencer le questionnaire" if lang == "fr" else "Start the quiz"}</a>
      <a class="btn btn-ghost-light btn-lg" href="mailto:{EMAIL}">{t["mailMe"]}</a>
    </div>
  </div>
</section>'''


def fees_note(lang):
    """What the posted prices include and exclude (Code de déontologie des avocats, art. 146-150)."""
    t = T[lang]
    return f'''<section id="honoraires" class="section fees">
  <div class="wrap">
    <div class="fees-box">
      <h2 class="mini-title">{t["feesTitle"]}</h2>
      {''.join(f'<p>{x}</p>' for x in t["feesNote"])}
    </div>
  </div>
</section>'''


def services(lang):
    t, u = T[lang], URL[lang]
    def numbered(items):
        return ''.join(f'<li><span class="n">{i}</span><span>{s}</span></li>' for i, s in enumerate(items, 1))

    chips = [('consultations', t['consult']), ('flash', t['flash']),
             ('mandat', t['mandate'])]
    chip_html = ''.join(f'<a href="#{a}">{label}</a>' for a, label in chips)

    def offer_block(anchor, title, body, price_html, btn_href, btn_label, extra='', side_extra='', tint=False, dark=False, after_btn=''):
        external = '' if btn_href.startswith('/') else ' rel="noopener"'
        return f'''<section id="{anchor}" class="section offer{' tint' if tint else ''}{' dark' if dark else ''}">
  <div class="wrap offer-grid">
    <div class="offer-main">
      <h2>{title}</h2>
      {body}
      {extra}
    </div>
    <aside class="price-card">
      {price_html}
      {side_extra}
      <a class="btn btn-primary" href="{btn_href}"{external}>{btn_label}</a>
      {after_btn}
    </aside>
  </div>
</section>'''

    consult = offer_block('consultations', t['consult'], f'<p class="lead">{t["consultBlurb"]}</p>',
                          price(t['consultPrice'], t['taxes']), CALENDLY, t['consultCta'], dark=True)
    flash = offer_block('flash', t['flash'], f'<p class="lead">{t["flashBlurb"]}</p>',
                        price(t['flashPrice'], t['taxes']), CALENDLY_FLASH, t['consultCta'])
    mandate = offer_block('mandat', t['mandate'], f'<p class="lead">{t["mandateBlurb"]}</p>',
                          price(t['mandatePrice']), u['contact'], t['mandateCta'], tint=True,
                          side_extra=f'<p class="fine">{t["mandateMore"]}</p>')
    relecture_block = '' if lang != 'fr' else f'''<section id="relecture" class="section">
  <div class="wrap">
    {section_head("Entrée express", "Relecture de votre dossier avant soumission", "Je vérifie votre profil avant que vous cliquiez sur « soumettre » : tests de langue, diplômes, expérience, calcul des points et cohérence des informations.")}
    <a class="btn btn-primary" href="{URL['fr']['relecture']}">Voir les tarifs et le déroulement</a>
  </div>
</section>'''
    return f'''{page_head(t["nav"]["services"], t["servicesTitle"], t["servicesLead"])}

<nav class="chips-bar" aria-label="{t["jump"]}">
  <div class="wrap chips">{chip_html}</div>
</nav>

{parcours(lang)}

{consult}

{flash}

{mandate}

{relecture_block}

<section class="section fees"><div class="wrap"><p class="fine">{t["feesShort"]} <a href="{URL[lang]["cgv"]}">{t["feesLink"]}</a></p></div></section>

{final_cta(lang)}'''


def gift_btn(t, small=False):
    """Big gift button: same path for everyone (audit page, then this button, then the gift order page)."""
    gift = ('<svg class="ico gift-ico" aria-hidden="true" width="30" height="30" viewBox="-2 -3 28 28" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            '<g class="gift-box"><rect x="5" y="12" width="14" height="9.5" rx="1.2" fill="#D9B979"/><rect x="11" y="12" width="2" height="9.5" fill="#2B2327"/></g>'
            '<g class="gift-lid"><rect x="3" y="8" width="18" height="4.2" rx="1.2" fill="#EBD7A8"/><rect x="11" y="8" width="2" height="4.2" fill="#2B2327"/>'
            '<path d="M12 8c-2.6 0-4.2-1-4.2-2.6S9.3 2.8 10.8 2.8C12.3 2.8 12 5.6 12 8zm0 0c2.6 0 4.2-1 4.2-2.6s-1.5-2.6-3-2.6C11.7 2.8 12 5.6 12 8z" stroke="#D9B979" stroke-width="1.6"/></g>'
            '<g class="gift-spark" stroke="#F2DDA8" stroke-width="1.5"><path d="M3 3.5l1.3 1.3M21 3.5l-1.3 1.3M12 -1.4v1.8"/></g>'
            '<g class="gift-glints" fill="#F2DDA8"><circle class="g1" cx="-0.6" cy="10" r=".9"/><circle class="g2" cx="23.2" cy="3.6" r=".8"/><circle class="g3" cx="22.5" cy="-1.5" r=".7"/><circle class="g4" cx="1" cy="-1" r=".7"/></g></svg>')
    note = '' if small else f'<p class="gift-note">{t["giftNote"]}</p>'
    return f'<a class="btn btn-gift btn-lg" href="{GIFT}" rel="noopener">{gift}<span>{t["giftCta"]}</span></a>{note}'


def audit_worker(lang):
    """Dedicated worker audit sales page. Bands alternate light / dark; the buy button appears three times."""
    t, u = T[lang], URL[lang]
    me = 'Me ' if lang == 'fr' else ''
    buy = f'<a class="btn btn-primary btn-lg" href="{AUDIT}" rel="noopener">{t["auditCta"]}</a>' + gift_btn(t, small=True)
    audience = ''.join(f'<li>{ico(kind, 28)}<span><strong>{lead}</strong> {rest}</span></li>' for kind, lead, rest in t['awFor'])
    report = ''.join(f'<li>{ico("check", 18)}<span><strong>{lead}&nbsp;:</strong> {rest}</span></li>' if lang == 'fr'
                     else f'<li>{ico("check", 18)}<span><strong>{lead}:</strong> {rest}</span></li>' for lead, rest in t['awGet'])
    steps = ''.join(f'<li><span class="n">{i}</span><span>{s}</span></li>' for i, s in enumerate(t['auditSteps'], 1))
    why = ''.join(f'<li>{ico(kind, 28)}<span><strong>{lead}</strong> {rest}</span></li>' for kind, lead, rest in t['auditWhy'])
    areas = ''.join(f'<li>{a}</li>' for a in t['areas'])
    faq = ''.join(f'<details><summary>{q}</summary><div class="faq-a">{a}</div></details>' for q, a in t['faq'])
    return f'''<section class="hero aw-hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <span class="eyebrow">{t["audit"]}</span>
      <h1>{t["auditHook"]}</h1>
      <p class="lead">{t["auditBlurb"]}</p>
      {price(t['auditPrice'], t['auditUnit'], t['auditEuro'])}
      <div class="btn-row">{buy}</div>
    </div>
    <img class="audit-photo" src="/assets/audit-brochure.jpg" alt="{t["auditImg"]}" width="1000" height="746" fetchpriority="high">
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="offer-main">
      {section_head(t["awGetEyebrow"], t["awGetTitle"], t["awGetLead"])}
      <ul class="checks aw-report">{report}</ul>
      <p class="fine disclaimer">{t["auditDisclaimer"]}</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head(t["awHowEyebrow"], t["howTitle"])}
    <ol class="steps steps-grid aw-steps">{steps}</ol>
  </div>
</section>

<section class="section dark">
  <div class="wrap offer-grid">
    <div class="offer-main">
      {section_head(t["awWhyEyebrow"], t["auditWhyTitle"])}
      <ul class="why">{why}</ul>
    </div>
    <div class="offer-main">
      <h3>{t["awAfterTitle"]}</h3>
      <p class="callout">{t["auditBonus"]}</p>
      <p>{t["awAfter"]}</p>
      <a class="link-arrow" href="{u["services"]}#consultations">{t["consult"]}{ico("arrow", 18)}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap lawyer">
    <figure class="lawyer-photo round">
      <img src="/assets/vanessa-poughon-toge.jpg" alt="{t["photoLabel"]}" width="800" height="1000" loading="lazy">
    </figure>
    <div class="lawyer-text">
      <span class="eyebrow">{t["shortBioTitle"]}</span>
      <h2>{me}Vanessa Poughon</h2>
      <p>{t["shortBio"]}</p>
      <p class="fine">{t["bar"]}<br>{t["notAlberta"]}</p>
      <a class="link-arrow" href="{u["cabinet"]}">{t["shortBioCta"]}{ico("arrow", 18)}</a>
    </div>
  </div>
</section>

<section id="faq" class="section tint">
  <div class="wrap faq-wrap">
    {section_head(t["faqEyebrow"], t["faqTitle"])}
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="final-cta">
  <div class="wrap final-inner">
    <div>
      <h2>{t["awFinalTitle"]}</h2>
    </div>
    <div class="btn-row">
      <a class="btn btn-light btn-lg" href="{AUDIT}" rel="noopener">{t["auditCta"]}</a>
      {gift_btn(t, small=True)}
      <a class="btn btn-ghost-light btn-lg" href="{u["services"]}#consultations">{t["heroPrimary"]}</a>
    </div>
  </div>
</section>'''


def ressources(lang):
    t = T[lang]
    return f'''{page_head(t["nav"]["ressources"], t["resourcesTitle"], t["resourcesLead"])}

<section id="installation" class="section">
  <div class="wrap res-info">
    <div class="res-thumb guide install lg" aria-hidden="true"><span>S'installer au Canada</span><small>Guide pratique</small></div>
    <div>
      <span class="tag">{t["free"]}</span>
      <h2>{t["installGuide"]}</h2>
      <ul class="checks">{li(t["installPoints"], "checks")}</ul>
      <a class="btn btn-primary" href="{INSTALL_GUIDE or URL[lang]['contact']}" rel="noopener">{t["guideCta"]}</a>
      <p class="fine">{t["resNote"]} <a href="{URL[lang]["privacy"]}">{t["resPrivacy"]}</a></p>
    </div>
  </div>
</section>

<section id="cv" class="section tint">
  <div class="wrap res-info">
    <div class="res-thumb cv lg" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
    <div>
      <span class="tag">{t["free"]}</span>
      <h2>{t["cv"]}</h2>
      <a class="btn btn-primary" href="{CV_FREE}" rel="noopener">{t["cvCta"]}</a>
      <p class="fine">{t["resNote"]} <a href="{URL[lang]["privacy"]}">{t["resPrivacy"]}</a></p>
    </div>
  </div>
</section>

<section id="appli" class="section tint">
  <div class="wrap res-info">
    <div class="res-thumb guide install lg" aria-hidden="true"><span>CanImmiKit</span><small>{t["appThumb"]}</small></div>
    <div>
      <span class="tag">{t["free"]}</span>
      <h2>{t["appTitle"]}</h2>
      <ul class="checks">{li(t["appPoints"], "checks")}</ul>
      <div class="btn-row"><a class="btn btn-primary" href="{CANIMMIKIT_ANDROID}" rel="noopener">{t["appAndroid"]}</a> <a class="btn btn-primary" href="{CANIMMIKIT_IOS}" rel="noopener">{t["appIos"]}</a>{'' if lang != 'fr' else ' <a class="btn btn-ghost" href="/canimmikit/">En savoir plus</a>'}</div>
    </div>
  </div>
</section>

<section id="guides" class="section">
  <div class="wrap legal guide-body">
    <h2>{GUIDE_TXT[lang]["more"] if False else ("Guides pratiques" if lang == "fr" else "Practical guides")}</h2>
    <ul class="guide-sources">{''.join(f'<li><a href="{URL[lang][g["key"]]}">{g[lang]["title"]}</a></li>' for g in G.GUIDES)}</ul>
  </div>
</section>

{final_cta(lang)}'''


def story_section(lang):
    """Family project and complete support (owner, 2026-12-28)."""
    u = URL['fr']
    if lang == 'fr':
        ident, eyebrow, title = 'notre-histoire', 'Un projet familial', "Un accompagnement complet, de l'immigration à l'installation"
        intro = "Ottavi Law Firm est un projet familial. Arrivés de France en 2020 avec leur enfant, Vanessa et Jean-François Poughon ont vécu ce que vous préparez : les démarches d'immigration, puis l'installation. Le cabinet réunit les deux."
        steps = [('Immigrer', 'La stratégie et le dossier d\'immigration, avec Me Poughon.', URL[lang]['services'], 'Voir les services'),
                 ('S\'installer', 'Province, premières démarches, logement et emploi, en coaching avec Jean-François.', u['coaching'], 'Voir le coaching'),
                 ('Comprendre', 'Le système financier canadien, en masterclass d\'information générale avec Jean-François.', u['masterclass'], 'Voir la masterclass')]
    else:
        ident, eyebrow, title = 'our-story', 'A family project', 'Complete support, from immigration to settlement'
        intro = "Ottavi Law Firm is a family project. Having arrived from France in 2020 with their child, Vanessa and Jean-François Poughon have been through what you are preparing: the immigration process, then settling in. The firm brings the two together."
        steps = [('Immigrate', 'Immigration strategy and file, with Vanessa Poughon.', URL[lang]['services'], 'See services'),
                 ('Settle', 'Province, first steps, housing and work, in coaching with Jean-François (in French).', u['coaching'], 'See coaching'),
                 ('Understand', 'The Canadian financial system, in a general-information masterclass with Jean-François (in French).', u['masterclass'], 'See the masterclass')]
    cards = ''.join(f'''
      <article class="role-card">
        <h3>{name}</h3>
        <p>{text}</p>
        <a class="link-arrow" href="{href}">{cta}{ico("arrow", 18)}</a>
      </article>''' for name, text, href, cta in steps)
    return f'''<section class="section team" id="{ident}">
  <div class="wrap">
    {section_head(eyebrow, title, intro)}
    <div class="role-grid">{cards}
    </div>
  </div>
</section>'''


def coach_section(lang):
    """Jean-François, on the dark background (owner, 2026-12-28). He gives no legal, immigration or investment advice."""
    u = URL['fr']
    if lang == 'fr':
        eyebrow, role = 'Installation et culture financière', 'Coach carrière, installation et intégration canadienne'
        text = "Depuis l'arrivée au Canada, il gère la logistique de la famille, ses finances et ses placements. Développeur, il s'occupe aussi des outils numériques du cabinet. Il partage son expérience, comme un mentor, sous forme d'information générale."
        note = "Jean-François n'est ni avocat ni consultant réglementé en immigration, et n'est pas accrédité en conseil financier. Il ne donne aucun conseil juridique, en immigration ou en placement."
        cta, linkedin = 'Réserver un coaching', 'Jean-François Poughon sur LinkedIn'
    else:
        eyebrow, role = 'Settlement and financial literacy', 'Settlement and Canadian financial literacy coach'
        text = "Since the family arrived in Canada, he has managed its logistics, finances and investments. A developer, he also looks after the firm's digital tools. He shares his experience, like a mentor, as general information."
        note = "Jean-François is neither a lawyer nor a regulated immigration consultant, and holds no financial advice accreditation. He gives no legal, immigration or investment advice."
        cta, linkedin = 'Book a coaching session (in French)', 'Jean-François Poughon on LinkedIn'
    return f'''<section class="section dark team">
  <div class="wrap lawyer">
    <figure class="lawyer-photo round">
      <img src="/assets/jean-francois-poughon.jpg" alt="Jean-François Poughon, {role.lower()}, Ottavi Law Firm" width="480" height="480" loading="lazy">
    </figure>
    <div class="lawyer-text">
      <span class="eyebrow">{eyebrow}</span>
      <h2>Jean-François Poughon</h2>
      <p><strong class="hl">{role}</strong></p>
      <p>{text}</p>
      <p>{note}</p>
      <p><a class="btn btn-primary" href="{u["coaching"]}">{cta}</a></p>
      <p><a href="https://www.linkedin.com/in/jean-francois-poughon-android-developper/" rel="noopener" target="_blank">{linkedin}</a></p>
    </div>
  </div>
</section>'''


def cabinet(lang):
    t = T[lang]
    bio = ''.join(f'<p>{b}</p>' for b in t['bio'][:2])
    areas = ''.join(f'<li>{a}</li>' for a in t['areas'])
    affiliations = ''.join(
        f'<li><img src="/assets/logos/{img}.png" alt="{alt}" width="{w}" height="{h}" loading="lazy"><p>{text}</p>'
        + (f'<a class="link-arrow" href="{href}" rel="noopener">{t["affVisit"]}{ico("arrow", 18)}</a>' if href else '') + '</li>'
        for img, alt, w, h, text, href in t['affiliations'])
    return f'''{page_head(t["nav"]["cabinet"], "Ottavi Law Firm : avocate en immigration canadienne" if lang == "fr" else "Ottavi Law Firm: Canadian immigration lawyer", t["cabinetLead"])}

{story_section(lang)}

<section class="section tint-light team">
  <div class="wrap lawyer">
    <figure class="lawyer-photo round">
      <img src="/assets/vanessa-poughon-toge.jpg" alt="{t["photoLabel"]}" width="800" height="1000" fetchpriority="high">
    </figure>
    <div class="lawyer-text">
      <span class="eyebrow">{t["specialty"]}</span>
      <h2>{"Me " if lang == "fr" else ""}Vanessa Poughon</h2>
      {bio}
      <h3 class="mini-title">{t["areasTitle"]}</h3>
      <ul class="pills">{areas}</ul>
    </div>
  </div>
</section>

{coach_section(lang)}

<section class="section">
  <div class="wrap">
    <dl class="facts">
      <div><dt>{t["barLabel"]}</dt><dd>{t["bar"]}<br><span class="muted">{t["notAlberta"]}</span></dd></div>
      <div><dt>{t["addrLabel"]}</dt><dd><address>{t["address"]}</address></dd></div>
      <div><dt>{t["phoneLabel"]}</dt><dd><a href="tel:{PHONE_TEL}">{PHONE}</a></dd></div>
      <div><dt>{t["mailLabel"]}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
    </dl>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">{t["affEyebrow"]}</span>
      <h2>{t["affTitle"]}</h2>
    </div>
    <ul class="affiliations">{affiliations}</ul>
  </div>
</section>

{final_cta(lang)}'''


def contact(lang):
    t, u = T[lang], URL[lang]
    return f'''{page_head(t["nav"]["contact"], t["contactTitle"], t["contactLead"])}

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-book">
      <span class="eyebrow">{t["bookTitle"]}</span>
      <h2>{t["withV"]}</h2>
      <p class="muted">{t["remote"]}</p>
      <div class="book-list">
        <a class="book-item" href="{CALENDLY}" rel="noopener">
          <span><strong>{t["consult"]}</strong>{price(t["consultPrice"], t["taxes"])}</span>{ico("arrow", 20)}
        </a>
        <a class="book-item" href="{CALENDLY_FLASH}" rel="noopener">
          <span><strong>{t["flash"]}</strong>{price(t["flashPrice"], t["taxes"])}</span>{ico("arrow", 20)}
        </a>
        <a class="book-item" href="{u["quiz"]}">
          <span><strong>{t["pillTool"]}</strong></span>{ico("arrow", 20)}
        </a>
      </div>
    </div>
    <div class="contact-ways">
      <a class="way" href="mailto:{EMAIL}">{ico("mail", 24)}<span><strong>{t["writeTitle"]}</strong>{EMAIL}</span></a>
      <a class="way" href="{INSTA}" rel="noopener">{ico("insta", 24)}<span><strong>Instagram</strong>@poughon_immigration</span></a>
      <div class="way">{ico("pin", 24)}<span><strong>{t["findTitle"]}</strong><address>{t["address"]}</address></span></div>
    </div>
  </div>
</section>'''


def form(lang, page='form'):
    """Intake form: the page only holds the mount point; assets/formulaire/form.js builds the form from the page's form-def file."""
    t = T[lang]
    assets = posixpath.relpath('/assets/formulaire', URL[lang][page]) + '/'
    return f'''{page_head(t["formEyebrow"], t["formTitle"], t["formLead"])}

<section class="intake-section">
  <div class="wrap intake-wrap">
    <div id="intake" data-email="{EMAIL}" data-portal="{PORTAL}" data-assets="{assets}">
      <noscript><p class="intake-noscript">{t["formNoscript"]} <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript>
    </div>
  </div>
</section>'''


def outil(lang):
    """Private tool: assets/ircc/outil.js fills IRCC's IMM 5710 (client in Canada) or IMM 1295 (outside) from a client's questionnaire PDF."""
    t = T[lang]
    return f'''{page_head(t["outilEyebrow"], t["outilTitle"], t["outilLead"])}

<section class="imm-section">
  <div class="wrap imm-wrap">
    <div id="imm-tool"><noscript><p class="intake-noscript">Cet outil a besoin de JavaScript.</p></noscript></div>
  </div>
</section>'''


def quiz(lang):
    """Free tool « Quel programme ? »: assets/outil-programmes/outil.js builds the questionnaire and the results in the
    browser from programmes.js (questions, program texts and rules). The answers stay in the browser; the only request is
    to api/resultats.php, when the visitor asks for the results by email (page CSP: connect-src 'self')."""
    t, u = T[lang], URL[lang]
    return f'''{page_head(t["quizEyebrow"], t["quizTitle"], t["quizLead"], badge=t["freeBadge"])}

<section class="qp-section">
  <div class="wrap qp-wrap">
    <div id="qp" data-lang="{lang}" data-calendly="{DISCOVERY}" data-email="{EMAIL}" data-api="/api/resultats.php">
      <noscript><p class="qp-noscript">{t["quizNoscript"]} <a href="{CALENDLY}" rel="noopener">Calendly</a></p></noscript>
    </div>
  </div>
</section>'''


BODY = {'quiz': quiz, 'auditWorker': audit_worker, 'home': home, 'services': services, 'ressources': ressources, 'cabinet': cabinet, 'contact': contact, 'form': form, 'formRP': lambda lang: form(lang, 'formRP'), 'formHV': lambda lang: form(lang, 'formHV'), 'formIEC': lambda lang: form(lang, 'formIEC'), 'outil': outil}

# Scripts and styles of the hidden pages, after site.css/site.js.
PAGE_ASSETS = {
    'form': ['assets/formulaire/form.css', 'assets/formulaire/ircc-lists.js', 'assets/formulaire/form-def.js', 'assets/formulaire/form.js'],
    # Permanent residence: same engine, its own questions (own storage key, so both forms can be in progress).
    'formRP': ['assets/formulaire/form.css', 'assets/formulaire/ircc-lists.js', 'assets/formulaire/form-def-rp.js', 'assets/formulaire/form.js'],
    # Travel and address history: same engine, its own questions.
    'formHV': ['assets/formulaire/form.css', 'assets/formulaire/ircc-lists.js', 'assets/formulaire/form-def-hv.js', 'assets/formulaire/form.js'],
    # Working Holiday / Young Professionals: same engine, its own questions.
    'formIEC': ['assets/formulaire/form.css', 'assets/formulaire/ircc-lists.js', 'assets/formulaire/form-def-iec.js', 'assets/formulaire/form.js'],
    'outil': ['assets/ircc/outil.css', 'assets/formulaire/vendor/pdf-lib.min.js', 'assets/formulaire/ircc-lists.js', 'assets/formulaire/form-def.js', 'assets/ircc/imm5710f.js',
              'assets/ircc/imm1295f.js', 'assets/ircc/imm5710-map.js', 'assets/ircc/imm1295-map.js', 'assets/ircc/outil.js'],
    # Free tool « Quel programme ? »: data file (questions, texts, rules) first, then the engine.
    'quiz': ['assets/outil-programmes/outil.css', 'assets/outil-programmes/programmes.js', 'assets/outil-programmes/outil.js'],
}

# Hidden pages: nothing on them can send data (fetch, XHR, beacons, form posts), so the answers can't leave the device.
FORM_CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self'; "
            "img-src 'self' data: blob:; connect-src 'none'; form-action 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'")
# The free tool: same, except requests to the site itself (api/resultats.php, the results email the visitor asks for).
QUIZ_CSP = FORM_CSP.replace("connect-src 'none'", "connect-src 'self'")
# Review page: same as the free tool (requests to the site itself: api/relecture.php), plus the page's own inline styles.
RELECTURE_CSP = QUIZ_CSP.replace("style-src 'self'", "style-src 'self' 'unsafe-inline'")
RELECTURE_ASSETS = ['assets/relecture/relecture.css', 'assets/relecture/relecture.js']
FORMULE_ASSETS = ['assets/relecture/relecture.css', 'assets/accompagnement/formules.css', 'assets/accompagnement/demande.js']


def legal_page(page):
    def body(lang):
        title, lead, sections = LEGAL[lang][page]
        html = ''.join(
            f'<h2>{heading}</h2>' + ''.join(f'<p>{p.replace("PRIVACY_URL", URL[lang]["privacy"])}</p>' for p in paragraphs)
            for heading, paragraphs in sections)
        note = f'<p class="callout">{DRAFT_NOTE[lang]}</p>' if 'legal-todo' in html else ''
        return f'''{page_head(T[lang]["legalEyebrow"], title, lead)}
<section class="section">
  <div class="wrap legal">
    {note}
    {html}
    <p class="muted">{UPDATED[lang]}</p>
  </div>
</section>'''
    return body


BODY.update({page: legal_page(page) for page in LEGAL_PAGES})


GUIDE_TXT = {
    'fr': dict(auditMore='Faire le questionnaire gratuit', eyebrow='Guide', cta='Pour faire le point sur votre profil, faites notre questionnaire gratuit.',
               more='Autres guides', sources='Sources', note="Information générale, ne constitue pas un avis juridique. Les règles d'IRCC changent : vérifiez toujours la page officielle avant d'agir.",
               cards=[dict(icon='timer', name='Consultation Flash', tag='20 minutes', price='flashPrice', who="Vous avez une ou deux questions précises.",
                           items=["Un échange de 20 minutes avec Me Poughon", "Des réponses ciblées, sans détour", "Montant crédité sur un mandat"]),
                      dict(icon='compass', name='Consultation stratégique', tag='1 heure · pour décider', price='consultPrice', best=True, who="Vous voulez choisir la bonne stratégie pour votre projet.",
                           items=["Bilan approfondi de votre situation", "Les voies réalistes, et celles à écarter", "Risques et points de vigilance", "Présentation de l'accompagnement possible", "Montant crédité sur un mandat"])],
               after="Une consultation ne remplace pas une analyse approfondie de vos documents, réalisée dans le cadre d'un mandat. Aucune intelligence artificielle n'est utilisée : les consultations sont réalisées par Me Poughon."),
    'en': dict(auditMore='Take the free quiz', eyebrow='Guide', cta='To take stock of your profile, take our free quiz.',
               more='More guides', sources='Sources', note="General information, not legal advice. IRCC rules change: always check the official page before acting.",
               cards=[dict(icon='timer', name='Flash consultation', tag='20 minutes', price='flashPrice', who="You have one or two specific questions.",
                           items=["A 20-minute conversation with Me Poughon", "Focused answers, straight to the point", "Fee credited toward a mandate"]),
                      dict(icon='compass', name='Strategy consultation', tag='1 hour · to decide', price='consultPrice', best=True, who="You want to choose the right strategy for your project.",
                           items=["In-depth review of your situation", "The realistic routes, and those to rule out", "Risks and points to watch", "Presentation of the support available", "Fee credited toward a mandate"])],
               after="A consultation does not replace an in-depth review of your documents, carried out under a mandate. No artificial intelligence is used: the consultations are done by Me Poughon."),
}


def guide_page(key):
    def body(lang):
        t, u, x = T[lang], URL[lang], GUIDE_TXT[lang]
        g = next(g for g in G.GUIDES if g['key'] == key)
        d = g[lang]
        if d.get('table'):
            cards = ''.join(
                f'''<li class="cmp-card{' cmp-best' if c.get('best') else ''} eb-rv" style="--d:{i * 110}ms">
      {'<span class="cmp-flag">' + ('Le plus complet' if lang == 'fr' else 'Most complete') + '</span>' if c.get('best') else ''}
      <span class="cmp-ico">{ico(c['icon'], 34)}</span>
      <h2>{c['name']}</h2>
      <p class="cmp-tag">{c['tag']}</p>
      <p class="cmp-price"><strong>{t[c['price']]}</strong> <small>{t['auditUnit']}</small></p>
      <p class="cmp-who">{c['who']}</p>
      <ul class="cmp-list">{li([i for i in c['items'] if not i.startswith(('Montant crédité', 'Fee credited'))], 'checks')}</ul>
      {''.join(f'<p class="cmp-credit">{ico("money", 22)}<span>{i}</span></p>' for i in c['items'] if i.startswith(('Montant crédité', 'Fee credited')))}
      <a class="btn btn-primary btn-lg cmp-btn" href="{(CALENDLY_FLASH, CALENDLY)[i]}" rel="noopener">{t['consultCta']}</a>
    </li>''' for i, c in enumerate(x['cards']))
            content = f'''<ul class="cmp">{cards}</ul>
    <p class="cmp-after">{x['after']}</p>'''
            cta_text = ''
        else:
            content = d['body']
            sources = ''.join(f'<li><a href="{url}" rel="noopener">{name}</a></li>' for name, url in d['sources'])
            content += f'<h2>{x["sources"]}</h2><ul class="guide-sources">{sources}</ul>'
            cta_text = x['cta']
        others = ''.join(f'<li><a href="{u[o["key"]]}">{o[lang]["title"]}</a></li>' for o in G.GUIDES if o['key'] != key)
        buttons = f'<a class="btn btn-primary btn-lg" href="{u["quiz"]}">{x["auditMore"] if not d.get("table") else ""}</a><a class="btn btn-ghost btn-lg" href="{CALENDLY}" rel="noopener">{t["consultCta"]}</a>'
        if d.get('table'):
            buttons = f'<a class="btn btn-ghost btn-lg" href="{u["quiz"]}">{x["auditMore"]}</a>'
        return f'''{page_head(x["eyebrow"], d["title"], d["lead"])}
<section class="section">
  <div class="wrap legal guide-body{' guide-wide' if d.get('table') else ''}">
    {content}
    {('<p class="callout">' + cta_text + '</p>') if cta_text else ''}
    <div class="btn-row">{buttons}</div>
    <h2>{x["more"]}</h2>
    <ul class="guide-sources">{others}</ul>
    <p class="fine disclaimer">{x["note"]}</p>
  </div>
</section>'''
    return body


BODY.update({k: guide_page(k) for k in G.KEYS})

def ebook_emploi(lang):
    """Ebook sales page (French only). Mobile first; soft reveal animations (assets/site.js, off with reduced motion)."""
    t, u = T[lang], URL[lang]
    buy = EBOOK_EMPLOI or u['contact']
    btn = lambda label='Obtenir le guide · 29 $ CAD': f'<a class="btn btn-primary btn-lg eb-pulse" href="{buy}" rel="noopener">{label}</a>'
    problems = [('doc', "Un CV qui décrit des tâches", "En Europe, on liste souvent ses responsabilités. Au Canada, les employeurs lisent des résultats."),
                ('globe', "Un droit de travailler à clarifier", "Un employeur voudra savoir comment et quand vous pourrez commencer. Mieux vaut préparer la réponse avant de postuler."),
                ('search', "Un métier mal classé", "Le code CNP se choisit selon vos tâches réelles, pas selon votre titre de poste.")]
    steps = [("Votre autorisation de travail", ""),
             ("Votre métier et votre code CNP", ""),
             ("CV et LinkedIn canadiens", ""),
             ("Chercher et réseauter depuis l'Europe", ""),
             ("L'entrevue", ""),
             ("L'offre et les arnaques", "")]
    probs = ''.join(f'<li class="eb-rv" style="--d:{i * 90}ms">{ico(k, 30)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, (k, h, p) in enumerate(problems))
    stp = ''.join(f'<li class="eb-rv" style="--d:{i * 70}ms"><span class="eb-n">{i}</span><div><h3>{h}</h3></div></li>' for i, (h, p) in enumerate(steps, 1))
    faq = [("Garantissez-vous un emploi ?", "Non. Personne ne peut le garantir. Le guide vous aide à préparer et à mener votre recherche."),
           ("Le guide remplace-t-il un avis juridique ?", f'Non. C\'est une information générale. Pour faire le point sur votre situation d\'immigration, faites notre <a href="{u["quiz"]}">questionnaire gratuit</a>.'),
           ("Comment recevrai-je le guide ?", "C'est un fichier PDF. Le lien de téléchargement s'affiche après le paiement, et il vous est aussi envoyé par courriel."),
           ("Puis-je être remboursé ?", "Le guide est un produit numérique : il est livré tout de suite et n'est pas remboursable une fois téléchargé. Une question avant d'acheter ? <a href=\"" + u['contact'] + "\">Écrivez-nous</a>."),
           ("Le prix est-il en dollars canadiens ?", "Oui, 29 $ CAD jusqu'au 31 décembre 2026, puis 39 $ CAD à partir du 1er janvier 2027. Les taxes applicables peuvent s'ajouter.")]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faq)
    return f'''<section class="hero eb-hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <span class="eyebrow eb-in" style="--d:0ms">Guide pratique · PDF</span>
      <h1 class="eb-in" style="--d:80ms">Vous postulez au Canada et <em>personne ne répond</em>&nbsp;?</h1>
      <p class="lead eb-in" style="--d:160ms">Un guide pratique pour préparer votre recherche d'emploi au Canada depuis l'Europe.</p>
      <div class="eb-price eb-in" style="--d:240ms"><span class="price-amount">29&nbsp;$ <small>CAD</small></span><span class="price-note">jusqu'au 31 décembre 2026, puis 39&nbsp;$ CAD</span></div>
      <div class="btn-row eb-in" style="--d:320ms">{btn()}</div>
      <ul class="eb-trust eb-in" style="--d:400ms"><li>{ico("check", 16)}PDF, accès immédiat</li><li>{ico("check", 16)}Écrit par une avocate en immigration</li><li>{ico("check", 16)}Sans promesse d'emploi</li></ul>
    </div>
    <div class="eb-cover eb-in" style="--d:200ms"><img src="/assets/ebook-emploi-cover.jpg" alt="Couverture du guide « Décrocher un emploi au Canada depuis l'Europe »" width="640" height="828"></div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {section_head("Pourquoi les candidatures restent sans réponse", "Souvent, ce n'est pas votre profil. C'est la façon de le présenter.", center=True)}
    <ul class="eb-grid">{probs}</ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {section_head("Dans le guide", "Six étapes, dans l'ordre", center=True)}
    <ol class="eb-steps">{stp}</ol>
  </div>
</section>
<section class="section dark eb-buy">
  <div class="wrap eb-buy-in eb-rv">
    <h2>Prêt à préparer votre recherche ?</h2>
    <div class="eb-price big"><span class="price-amount">29&nbsp;$ <small>CAD</small></span><span class="price-note">jusqu'au 31 décembre 2026, puis 39&nbsp;$ CAD</span></div>
    {btn()}
    <p class="eb-small">Le guide ne garantit ni emploi, ni permis, ni résidence permanente. Il ne remplace pas un avis juridique.</p>
  </div>
</section>
<section class="section">
  <div class="wrap eb-who eb-rv">{short_bio(lang)}</div>
</section>
<section class="section tint">
  <div class="wrap legal">
    <h2>Questions fréquentes</h2>
    <div class="faq">{faqh}</div>
    <p class="fine disclaimer">Information générale à jour en décembre 2026. Les règles d'immigration changent : vérifiez toujours les sources officielles avant d'agir. Je suis Vanessa POUGHON, avocate en immigration canadienne. Ce guide ne constitue pas un avis juridique.</p>
  </div>
</section>'''

BODY['ebookEmploi'] = ebook_emploi

def canimmikit_page(lang):
    """Dedicated CanImmiKit page (French only): one link for both stores, what the app does (Google Play listing)."""
    t, u = T[lang], URL[lang]
    btns = (f'<div class="btn-row app-btns"><a class="btn btn-primary btn-lg app-android" href="{CANIMMIKIT_ANDROID}" rel="noopener">Télécharger sur Android</a>'
            f' <a class="btn btn-primary btn-lg app-ios" href="{CANIMMIKIT_IOS}" rel="noopener">Télécharger sur iPhone</a></div>')
    feats = [('doc', "TCF et TEF Canada", "Compréhension écrite et orale, expression écrite et orale, avec un niveau NCLC estimé. 300 questions de compréhension écrite, 300 de compréhension orale (230 enregistrements avec des voix canadiennes et françaises), 150 sujets d'expression écrite et 132 sujets d'expression orale. Des examens blancs minutés. Le NCLC affiché est une estimation pour vous entraîner, pas un résultat officiel."),
             ('check', "Examen de citoyenneté et test des valeurs québécoises", "Plus de 400 questions tirées du guide officiel Découvrir le Canada et plus de 200 questions tirées du guide pratique du Québec. Chaque réponse est expliquée, avec son chapitre. 10 examens blancs par test, avec minuterie et note de passage."),
             ('compass', "Tirages Entrée express", "Pour chaque tirage : la date, la catégorie, le nombre d'invitations, le SCG minimum et le lien officiel. Des alertes pour les catégories que vous choisissez parmi 11 (expérience canadienne, français, santé, STIM, métiers…)."),
             ('clock', "Délais de traitement d'IRCC", "Citoyenneté, résidence permanente, parrainage, permis de travail et d'études, visiteurs, AVE et carte de RP. Un historique et un graphique pour voir si les délais montent ou baissent."),
             ('doc', "Mon dossier", "Suivez autant de demandes que vous voulez : citoyenneté, RP, parrainage, permis, visas. Cochez les étapes au fil de l'eau et voyez quand attendre la suivante. Tout reste sur votre téléphone : aucun compte, aucune connexion à IRCC ou à CléGC."),
             ('money', "Budget par province", "Répondez à 6 questions sur votre famille, puis consultez le coût de la vie dans les 10 provinces, le salaire du ménage nécessaire (impôts 2026 et prestations compris) et la somme à apporter (preuve de fonds d'IRCC). Sources : Statistique Canada, ARC, IRCC (estimation)."),
             ('search', "Trouver mon code CNP", "516 codes CNP 2021 : trouvez le vôtre en quelques touches, ou cherchez par emploi. La CNP 2021 (utilisée par IRCC aujourd'hui) et la CNP 2026 (horizon prévu : automne 2027). La catégorie FEER est expliquée."),
             ('globe', "8 guides et les nouvelles d'IRCC", "Entrée express, candidats des provinces, travailleurs qualifiés du Québec, parrainage familial, travail, études, visiteurs, citoyenneté. Les nouvelles d'IRCC en une liste, lisibles hors ligne.")]
    cards = ''.join(f'<li class="eb-rv" style="--d:{i % 2 * 90}ms">{ico(k, 30)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, (k, h, p) in enumerate(feats))
    faq = [("L'appli est-elle gratuite ?", "Oui. Elle est gratuite avec des publicités. Certains détails (reprises d'examens blancs, codes CNP, détail du budget, graphiques) s'ouvrent après une courte publicité. L'achat unique « Sans pub » retire les publicités et ouvre tout d'un coup. Les alertes de tirage restent toujours gratuites."),
           ("Faut-il créer un compte ?", "Non. Aucun compte n'est nécessaire, et la pratique est gratuite. Vos données de suivi restent sur votre téléphone."),
           ("L'appli est-elle en français ?", "Oui. Elle est bilingue, en français et en anglais."),
           ("Peut-on corriger ses réponses au TCF et au TEF ?", "Oui. L'appli corrige vos textes et vos réponses orales (NCLC estimé, erreurs expliquées, conseils). 3 corrections sont offertes. Prépa Plus, un abonnement optionnel, permet jusqu'à 10 corrections par jour, à l'écrit et à l'oral, sans publicité."),
           ("L'appli est-elle officielle ?", "Non. CanImmiKit est une application indépendante de KallisteSoft. Elle n'est ni affiliée à Immigration, Réfugiés et Citoyenneté Canada (IRCC), ni au gouvernement du Canada ou du Québec, ni approuvée par eux."),
           ("L'appli remplace-t-elle un avis juridique ?", f'Non. C\'est de l\'information générale, et les estimations ne sont pas des garanties. Vérifiez toujours les sources officielles (canada.ca, quebec.ca). Pour faire le point sur votre situation, faites notre <a href="{u["quiz"]}">questionnaire gratuit</a>.')]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faq)
    return f'''<section class="hero eb-hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <span class="eyebrow eb-in" style="--d:0ms">Appli mobile · Gratuite · iPhone et Android</span>
      <h1 class="eb-in" style="--d:80ms">CanImmiKit : votre projet d'immigration <em>dans la poche</em></h1>
      <p class="lead eb-in" style="--d:160ms">TCF et TEF Canada, examen de citoyenneté, tirages Entrée express, délais d'IRCC et suivi de vos demandes : tout est dans une seule application, en français et en anglais.</p>
      <div class="eb-in" style="--d:260ms">{btns}</div>
      <ul class="eb-trust eb-in" style="--d:340ms"><li>{ico("check", 16)}Sans compte</li><li>{ico("check", 16)}Pratique gratuite, option « Sans pub »</li><li>{ico("check", 16)}Alertes de tirage toujours gratuites</li></ul>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {section_head("Ce que fait l'appli", "Huit outils dans une seule appli", center=True)}
    <ul class="eb-grid">{cards}</ul>
  </div>
</section>
<section class="section dark eb-buy">
  <div class="wrap eb-buy-in eb-rv">
    <h2>Téléchargez CanImmiKit</h2>
    <p class="lead">Disponible sur l'App Store et sur Google Play.</p>
    {btns}
  </div>
</section>
<section class="section tint">
  <div class="wrap legal">
    <h2>Questions fréquentes</h2>
    <div class="faq">{faqh}</div>
    <p class="fine disclaimer">Information générale, ne constitue pas un avis juridique. Les estimations ne sont pas des garanties : vérifiez toujours les sources officielles. Politique de confidentialité de l'appli : <a href="https://kallistesoft.ca/canimmikit/privacy" rel="noopener">kallistesoft.ca/canimmikit/privacy</a>.</p>
  </div>
</section>'''

BODY['canimmikit'] = canimmikit_page


def relecture_page(lang):
    """Entrée express file review page (French only): two steps, prices for a family of 4, contact by e-mail (owner, 2026-12-21)."""
    mail = f'mailto:{EMAIL}?subject=Relecture%20de%20dossier%20Entr%C3%A9e%20express'
    top_btn = '<div class="btn-row rv-cta"><a class="btn btn-primary btn-lg" href="#demande">Demander ma relecture</a></div>'
    people = ''.join(f'<option value="{k}"{" selected" if k == "4" else ""}>{v}</option>' for k, v in
                     (("1", "1 personne"), ("2", "2 personnes"), ("3", "3 personnes"), ("4", "4 personnes (2 adultes, 2 enfants)"), ("5", "5 personnes ou plus")))
    delay = ''.join(f'<option value="{k}">{v}</option>' for k, v in
                    (("u48", "Dans moins de 48 h"), ("w1", "Dans 2 à 7 jours"), ("later", "Plus tard"), ("nsp", "Pas encore décidé")))
    selfemp = ''.join(f'<option value="{k}">{v}</option>' for k, v in (("non", "Non"), ("oui", "Oui"), ("nsp", "Je ne sais pas")))
    request = f'''<section id="demande" class="rv-section">
  <div class="wrap rv-wrap">
    <div class="rv-card">
      <h2>Demandez votre relecture</h2>
      <p class="rv-lead" id="rv-lead">Quatre réponses, 30 secondes. Je vous réponds personnellement sous 24 h, avec l'entente à signer et le lien de paiement.</p>
      <div class="rv-ok" id="rv-done" tabindex="-1" hidden role="status"><h3>Demande bien reçue.</h3><p>Je vous réponds personnellement sous 24 h. Un courriel de confirmation vient de vous être envoyé. En attendant, merci de ne pas cliquer sur « soumettre » avant ma relecture.</p></div>
      <form id="rv-form" data-api="/api/relecture.php" novalidate>
        <div class="rv-grid">
          <div class="rv-field"><label for="rv-name">Prénom</label><input id="rv-name" name="name" type="text" autocomplete="given-name" maxlength="60" required></div>
          <div class="rv-field"><label for="rv-email">Courriel</label><input id="rv-email" name="email" type="email" autocomplete="email" maxlength="254" required></div>
          <div class="rv-field"><label for="rv-people">Personnes dans la demande</label><select id="rv-people" name="people">{people}</select></div>
          <div class="rv-field"><label for="rv-delay">Vous prévoyez de soumettre</label><select id="rv-delay" name="delay">{delay}</select></div>
          <div class="rv-field wide"><label for="rv-self">Y a-t-il un travailleur autonome dans la famille ?</label><select id="rv-self" name="selfemp">{selfemp}</select></div>
          <div class="rv-field wide"><label for="rv-msg">Un mot sur votre situation (facultatif)</label><textarea id="rv-msg" name="message" maxlength="600"></textarea></div>
          <div class="rv-hp" aria-hidden="true"><label>Ne pas remplir<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        </div>
        <label class="rv-consent"><input type="checkbox" name="consent"><span>J'accepte que Me Poughon utilise ces renseignements pour me répondre au sujet de la relecture de mon dossier.</span></label>
        <p class="rv-err" id="rv-err" role="alert" hidden></p>
        <div class="btn-row rv-actions"><button class="btn btn-primary btn-lg" id="rv-send" type="submit">Envoyer ma demande</button></div>
        <p class="rv-fine">Ces renseignements ne sont pas conservés sur le site : ils me sont envoyés par courriel. Vous préférez écrire ? <a href="{mail}">{EMAIL}</a></p>
      </form>
      <noscript><p class="rv-fine">Ce formulaire a besoin de JavaScript. Écrivez-moi à <a href="{mail}">{EMAIL}</a>.</p></noscript>
    </div>
  </div>
</section>'''
    checks = ["Vos tests de langue", "L'évaluation de vos diplômes", "Votre expérience de travail", "Votre admissibilité, y compris au volet francophone",
              "Le calcul de vos points", "La cohérence de toutes les informations du profil"]
    checks_html = ''.join(f'<li>{c}</li>' for c in checks)
    docs = ["Les passeports de toute la famille", "Vos résultats de tests de langue", "Le rapport d'évaluation de diplôme", "Vos lettres d'emploi",
            "Les captures de votre profil avant de le soumettre"]
    docs_html = ''.join(f'<li>{d}</li>' for d in docs)
    faq = [("Pourquoi faire relire son profil avant de le soumettre ?", "Pour repérer une erreur ou une déclaration inexacte avant l'envoi, plutôt que de le découvrir plus tard. Je vérifie vos documents et la cohérence de tout le profil."),
           ("Quand dois-je vous envoyer mes documents ?", "Au moins 48 h avant votre soumission pour le tarif de base. Pour un traitement le jour même, le tarif est de 1 350 $ + taxes."),
           ("La relecture garantit-elle une invitation à présenter une demande ?", "Non. Elle vérifie votre profil, mais l'invitation dépend des tirages d'Entrée express et du classement des candidats. Aucun résultat n'est garanti."),
           ("Les tarifs valent pour quelle situation ?", "Ils sont indiqués pour une famille de 4 (2 adultes et 2 enfants). Pour une autre situation, écrivez-moi : je vous confirme le montant."),
           ("Et si l'un de nous est travailleur autonome ?", "Les preuves d'une expérience de travail autonome (travailleur autonome, entreprise à votre nom, contrats) demandent davantage de vérifications. Prévoyez un budget supplémentaire : le montant est confirmé sur devis, selon vos documents, à l'étape 1 comme à l'étape 2."),
           ("Dois-je payer l'étape 2 tout de suite ?", "Non. Vous ne payez l'étape 2 que si vous recevez une invitation à présenter une demande, et vous choisissez l'option à ce moment-là.")]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faq)
    return f'''{page_head("Entrée express", "Relecture de votre dossier avant de cliquer sur « soumettre »", "Une vérification complète de votre profil, pour éviter toute erreur ou déclaration qui pourrait vous coûter cher plus tard. Tarifs pour une famille de 4 (2 adultes et 2 enfants).")}
<section class="section">
  <div class="wrap">
    {section_head("Étape 1", "La relecture de votre profil", "Avant la soumission, je vérifie :")}
    <ul style="margin:0 0 28px;padding-left:22px;line-height:1.8;columns:2 280px">{checks_html}</ul>
    <ul class="steps steps-grid">
      <li class="eb-rv"><span class="n">1</span><div><strong>Documents reçus au moins 48 h avant votre soumission</strong>{price("1&nbsp;000&nbsp;$", "+ taxes")}</div></li>
      <li class="eb-rv"><span class="n">2</span><div><strong>Traitement le jour même</strong>{price("1&nbsp;350&nbsp;$", "+ taxes")}</div></li>
    </ul>
    {top_btn}
  </div>
</section>
<section class="section tint">
  <div class="wrap">
    {section_head("Étape 2", "Seulement si vous recevez une invitation à présenter une demande", "À la réception de l'invitation, vous avez 60 jours pour déposer. Vous ne payez l'étape 2 que si vous êtes invité, et vous choisissez l'option à ce moment-là.")}
    <ul class="steps steps-grid">
      <li class="eb-rv"><span class="n">A</span><div><strong>Je prépare et je dépose votre dossier complet</strong>{price("3&nbsp;750&nbsp;$", "+ taxes", "Le montant de base de l'étape 1 est déduit.")}</div></li>
      <li class="eb-rv"><span class="n">B</span><div><strong>Vous préparez le dossier, je le vérifie avant l'envoi</strong>{price("2&nbsp;300&nbsp;$", "+ taxes")}</div></li>
    </ul>
    <p class="fine" style="margin-top:24px"><strong>Travail autonome :</strong> si vous ou votre conjoint avez une expérience de travail autonome, il y a davantage de vérifications. Prévoyez un budget supplémentaire, à l'étape 1 comme à l'étape 2. Le montant est confirmé sur devis, selon vos documents.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {section_head("Pour démarrer", "Ce que je vous demande d'envoyer")}
    <ul style="margin:0 0 20px;padding-left:22px;line-height:1.8">{docs_html}</ul>
    <p>Je vous envoie ensuite l'entente à signer et le lien de paiement. <strong>Merci de ne pas cliquer sur « soumettre » avant ma relecture.</strong></p>
  </div>
</section>
{request}
<section class="section tint">
  <div class="wrap legal">
    <h2>Questions fréquentes</h2>
    <div class="faq">{faqh}</div>
    <p class="fine disclaimer">Je suis Vanessa POUGHON, avocate en immigration canadienne. Information générale, ne constitue pas un avis juridique. Tarifs en dollars canadiens, taxes en sus.</p>
  </div>
</section>'''

BODY['relecture'] = relecture_page


def masterclass_page(lang):
    """Masterclass « Comprendre le système financier canadien » (French only). Educational session: no financial advice, no product."""
    btn = f'<a class="btn btn-primary btn-lg" href="{MASTERCLASS_ORDER}" rel="noopener">Réserver ma place</a>'
    notice = ("Cette séance est strictement éducative et informative. Elle explique le fonctionnement de la banque, du crédit, de l'épargne et de l'immobilier au Canada. "
              "Elle ne constitue ni un conseil financier personnalisé, ni une recommandation d'achat ou de vente de produits, ni un conseil fiscal, juridique ou d'immigration.")
    modules = [('money', "Poser ses bases bancaires", "Compte chèques, frais, virements Interac, cartes de débit et de crédit, et les pièges des premiers mois."),
               ('shield', "La cote de crédit", "Ce qui fait monter ou descendre la cote, et comment louer un logement ou obtenir un forfait sans historique canadien."),
               ('doc', "Épargne et comptes enregistrés", "La logique des comptes enregistrés et l'épargne de précaution."),
               ('clock', "La retraite", "Les régimes publics, les régimes de l'employeur, l'épargne individuelle et ce qu'il faut vérifier dans un contrat de travail."),
               ('search', "Acheter une maison", "Mise de fonds, assurance prêt hypothécaire, frais de clôture et ce que la banque regarde avant de prêter."),
               ('compass', "Synthèse et questions", "Un ordre de priorités pour réfléchir, puis 15 minutes de questions-réponses pour éclaircir les notions présentées. Les situations personnelles n'y sont pas traitées.")]
    cards = ''.join(f'<li class="eb-rv" style="--d:{i % 3 * 90}ms">{ico(k, 30)}<div><h3>{i + 1}. {h}</h3><p>{p}</p></div></li>' for i, (k, h, p) in enumerate(modules))
    faq = [("À qui s'adresse la masterclass ?", "À toute personne au Canada qui veut comprendre comment l'argent fonctionne : Canadiens, résidents et nouveaux arrivants, ainsi qu'aux personnes qui préparent leur installation."),
           ("Faut-il déjà avoir un compte bancaire ou un historique de crédit au Canada ?", "Non. La séance part du début."),
           ("Puis-je poser des questions ?", "Oui. La présentation est suivie de 15 minutes de questions-réponses : c'est le moment de revenir sur une notion restée floue. Les échanges restent théoriques. Nous ne répondons pas aux questions sur une situation personnelle, qui relève d'un professionnel accrédité."),
           ("L'intervenant est-il conseiller financier ?", "Non. Il n'est pas accrédité en conseil financier. Il explique comment les mécanismes fonctionnent et ne recommande aucun produit."),
           ("Comment accéder à la séance ?", "Elle se tient en direct sur Teams. Le lien vous sera envoyé par courriel quelques jours avant la masterclass."),
           ("Combien de temps dure la séance ?", "Entre 60 et 75 minutes, dont 15 minutes de questions-réponses à la fin."),
           ("Quel est le tarif ?", "50 $ CAD + taxes en prévente jusqu'au 15 janvier 2027 inclus, puis 70 $ CAD + taxes."),
           ("Puis-je annuler mon inscription ?", "Oui. Jusqu'au 16 janvier 2027 inclus, vous êtes remboursé intégralement. Ensuite, seuls les frais réellement engagés et la valeur des services déjà rendus sont retenus. Une fois la séance tenue, le prix n'est pas remboursé. Écrivez à contact@vpavocat.com."),
           ("Quand a lieu la séance ?", "Le samedi 23 janvier 2027 à 12 h, heure de Cochrane (Alberta), soit 13 h à Montréal et Toronto et 19 h à Paris."),
           ("Et si je ne peux pas être là en direct ?", "Un replay sera proposé en option payante. Nous en préparons encore la formule et vous communiquerons ses modalités et son tarif très bientôt.")]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faq)
    return f"""<section class="hero eb-hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <span class="eyebrow eb-in" style="--d:0ms">Masterclass en ligne · Samedi 23 janvier 2027 à 12 h (Cochrane)</span>
      <h1 class="eb-in" style="--d:80ms">Comprendre le <em>système financier canadien</em></h1>
      <p class="lead eb-in" style="--d:140ms"><strong>Banque, crédit, épargne et achat d'une maison.</strong></p>
      <p class="lead eb-in" style="--d:160ms">Que vous viviez ici depuis toujours ou que vous veniez d'arriver, les règles de l'argent sont rarement expliquées clairement. Au Canada, le crédit ouvre des portes, les comptes enregistrés ont leur propre logique fiscale et la banque étudie votre dossier de près avant de vous prêter. Cette masterclass vous donne la carte du terrain.</p>
      <p class="lead eb-in" style="--d:220ms"><strong>Prévente : 50 $ CAD + taxes</strong> jusqu'au 15 janvier 2027 inclus, puis 70 $ CAD + taxes.</p>
      <div class="btn-row eb-in" style="--d:260ms">{btn}</div>
      <ul class="eb-trust eb-in" style="--d:340ms"><li>{ico("check", 16)}60 à 75 minutes</li><li>{ico("check", 16)}En direct sur Teams, en français</li><li>{ico("check", 16)}Aucun produit vendu ni recommandé</li></ul>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="callout"><strong>Cadre de la masterclass.</strong> {notice}</p>
    {section_head("Au programme", "Six modules pour bien démarrer au Canada", center=True)}
    <ul class="eb-grid">{cards}</ul>
  </div>
</section>
<section class="section tint">
  <div class="wrap legal">
    <h2>L'intervenant</h2>
    <p><strong>Jean-François Poughon</strong>, coach en installation et culture financière canadienne, vulgarise la mécanique financière au Canada. Il n'est pas accrédité en conseil financier : la séance explique les règles, elle ne vous dit pas où placer votre argent.</p>
    <h2>Questions fréquentes</h2>
    <div class="faq">{faqh}</div>
  </div>
</section>
<section class="section dark eb-buy">
  <div class="wrap eb-buy-in eb-rv">
    <h2>Rendez-vous le samedi 23 janvier 2027 à 12 h</h2>
    <p class="lead">Heure de Cochrane (Alberta), en direct sur Teams. Le lien vous sera envoyé par courriel quelques jours avant la masterclass. Prévente à 50 $ CAD + taxes jusqu'au 15 janvier 2027 inclus, puis 70 $ CAD + taxes.</p>
    <p class="lead">Un empêchement ? Un replay payant sera proposé : nous vous en dirons plus très bientôt.</p>
    <div class="btn-row">{btn}</div>
    <p class="fine disclaimer">{notice}</p>
  </div>
</section>"""


BODY['masterclass'] = masterclass_page


def coaching_page(lang):
    """Coaching « S'installer au Canada » (French only). Settling-in help: no immigration advice, no personal financial advice."""
    btn = f'<a class="btn btn-primary btn-lg" href="{COACHING_BOOKING}" rel="noopener">Réserver mon coaching</a>'
    notice = (f"Aucun conseil en immigration n'est donné pendant ce coaching : pour ce volet, il faut réserver une <a href='{CALENDLY}' rel='noopener'>Consultation Stratégique</a>. "
              "Le volet financier reste une information générale, sans conseil personnalisé.")
    topics = [('compass', "Choisir sa province", "Comparer les provinces selon votre métier, votre famille et votre budget."),
              ('clock', "Avant le départ", "Les documents et les démarches à préparer depuis votre pays."),
              ('check', "À l'arrivée", "Les premières démarches à faire une fois au Canada."),
              ('search', "Logement, emploi, école", "Où chercher, ce qui est demandé et dans quel ordre avancer."),
              ('money', "Le plan financier", "Compte bancaire, cote de crédit, budget d'installation et épargne : comment tout cela fonctionne au Canada. Information générale, sans conseil personnalisé.")]
    cards = ''.join(f'<li class="eb-rv" style="--d:{i % 3 * 90}ms">{ico(k, 30)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, (k, h, p) in enumerate(topics))
    faq = [("Quel est le tarif ?", "150 $ CAD pour une heure. Pour les résidents du Canada, les taxes applicables sont facturées ensuite. Aucune taxe si vous résidez hors du Canada."),
           ("Quand ont lieu les séances ?", "Le samedi et le dimanche à 12 h, heure de Cochrane (Alberta)."),
           ("Comment se déroule la séance ?", "En français, sur Teams, pendant une heure."),
           ("J'ai une question sur mon permis ou ma résidence permanente.", f'Elle relève de la <a href="{CALENDLY}" rel="noopener">Consultation Stratégique</a>, et non de ce coaching.')]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faq)
    return f"""<section class="hero eb-hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <span class="eyebrow eb-in" style="--d:0ms">Coaching individuel · 1 h sur Teams</span>
      <h1 class="eb-in" style="--d:80ms">S'installer au Canada : <em>arrivez avec un plan précis</em></h1>
      {jef_mini()}
      <p class="lead eb-in" style="--d:160ms">Choix de la province, démarches, logement, emploi, école et budget : une heure pour mettre vos idées dans l'ordre et savoir par quoi commencer.</p>
      <p class="lead eb-in" style="--d:220ms"><strong>100&nbsp;€</strong> l'heure <small class="cad">(150&nbsp;$ CAD, montant facturé)</small></p>
      <div class="btn-row eb-in" style="--d:260ms">{btn}</div>
      <ul class="eb-trust eb-in" style="--d:340ms"><li>{ico("check", 16)}Samedi et dimanche à 12 h (Cochrane)</li><li>{ico("check", 16)}En français</li></ul>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="callout"><strong>À savoir.</strong> {notice}</p>
    {section_head("Au programme", "Ce que nous préparons ensemble", center=True)}
    <ul class="eb-grid">{cards}</ul>
  </div>
</section>
<section class="section dark" id="masterclass">
  <div class="wrap" style="text-align:center">
    <span class="eyebrow">Masterclass · 23 janvier 2027</span>
    <h2>Comprendre le système financier canadien</h2>
    <p class="lead" style="margin:16px auto 28px;text-align:center">Pour aller plus loin, avec Jean-François. Il s'agit d'information générale.</p>
    <div class="btn-row" style="justify-content:center"><a class="btn btn-primary btn-lg" href="{URL["fr"]["masterclass"]}">Voir la masterclass</a></div>
  </div>
</section>
<section class="section tint">
  <div class="wrap legal">
    <h2>Votre intervenant</h2>
    <p style="display:flex;align-items:center;gap:16px;text-align:left">
      <img src="/assets/jean-francois-poughon.jpg" alt="Jean-François Poughon, coach en installation et culture financière canadienne, Ottavi Law Firm" width="96" height="96" loading="lazy" style="border-radius:50%;flex:none">
      <a href="https://www.linkedin.com/in/jean-francois-poughon-android-developper/" rel="noopener" target="_blank">Jean-François Poughon sur LinkedIn</a>
    </p>
    <p><strong>Jean-François Poughon</strong>, coach en installation et culture financière canadienne, anime le coaching. Il gère la logistique de notre famille depuis notre arrivée au Canada en 2020. Il n'est ni avocat ni consultant réglementé en immigration. <a href="{URL["fr"]["cabinet"]}#notre-histoire">Découvrir notre histoire</a>.</p>
    <h2>Questions fréquentes</h2>
    <div class="faq">{faqh}</div>
    <div class="btn-row">{btn}</div>
  </div>
</section>"""


BODY['coaching'] = coaching_page


def jeanfrancois_page(lang):
    """Jean-François's profile (owner, 2026-12-30). He gives no legal or immigration advice and does no job placement."""
    boxes = [('Son métier', ['Tech lead en développement mobile et en intelligence artificielle', 'À la tête de sa propre compagnie', 'Passionné de stratégie financière']),
             ('Entrevues et recrutement', ['A fait passer des entrevues et fait du recrutement', 'Entrevues en français et en anglais', 'Coaching et mentorat', "Jury à l’ÉTS (École de technologie supérieure, Montréal)"]),
             ('Des femmes en tech', ['Mentorat de femmes pour les aider à accéder aux métiers de la technologie', 'Programme FORTES, une initiative de la BDC et de la Banque Nationale']),
             ('Son réseau', ['Un réseau étendu de recruteurs au Canada', 'Courtiers hypothécaires et milieu bancaire', 'Planificateurs financiers', 'Assurance et immobilier'])]
    cards = ''.join(f'<article class="role-card"><h3>{h}</h3><ul class="checks">' + ''.join(f'<li>{ico("check", 16)}{x}</li>' for x in items) + '</ul></article>' for h, items in boxes)
    return f"""{page_head("Coach carrière, installation et intégration canadienne", "Jean-François Poughon", "Tech lead, chef d’entreprise et mentor, bilingue français et anglais.")}
<section class="section">
  <div class="wrap lawyer">
    <figure class="lawyer-photo round">
      <img src="/assets/jean-francois-poughon.jpg" alt="Jean-François Poughon, coach carrière, installation et intégration canadienne" width="480" height="480" fetchpriority="high">
    </figure>
    <div class="lawyer-text">
      <h2>Au service de grandes entreprises, et maintenant du vôtre</h2>
      <p>Sa propre entreprise compte parmi ses clients de grandes banques et assurances au Canada et aux États-Unis.</p>
      <ul class="pills"><li>Desjardins</li><li>Intact</li><li>Morgan Stanley</li><li>Banque de développement du Canada</li></ul>
      <h2>Et pour vous, les particuliers</h2>
      <p>Vous arrivez au Canada ou vous voulez y faire avancer votre carrière ? Il peut :</p>
      <ul class="pills"><li>Vous préparer aux entrevues, en français ou en anglais</li><li>Vous accompagner en coaching</li><li>Mentorat pour la recherche d’emploi</li><li>Vous orienter dans votre installation : banque, hypothèque, assurance, immobilier</li></ul>
      <p><a class="btn btn-primary" href="https://www.linkedin.com/in/jean-francois-poughon-android-developper/" rel="noopener" target="_blank">Voir son profil LinkedIn</a></p>
    </div>
  </div>
</section>
<section class="section tint team">
  <div class="wrap">
    <div class="role-grid">{cards}</div>
    <article class="role-card" style="margin-top:16px"><h3>Stratégie financière : au programme de sa masterclass</h3>
    <p>« Comprendre le système financier canadien », en direct sur Teams, en français, le samedi 23 janvier 2027.</p>
    <ul class="pills"><li>Bases bancaires</li><li>Cote de crédit</li><li>Épargne et comptes enregistrés</li><li>Retraite</li><li>Achat d’une maison</li><li>Synthèse et questions</li></ul>
    <p>Séance éducative : ni conseil financier personnalisé ni recommandation de produits.</p>
    <p><a class="btn btn-primary" href="/masterclass-argent-au-canada/">Voir la masterclass</a></p></article>
    <p class="fine" style="margin-top:48px">Jean-François Poughon n’est ni avocat ni consultant réglementé en immigration. Le coaching n’est pas un service juridique : ni placement ni démarche auprès des employeurs. Les entreprises citées sont des clientes de son entreprise, sans lien avec le cabinet.</p>
  </div>
</section>"""


BODY['jeanfrancois'] = jeanfrancois_page


def accompagnement_page(lang):
    """Solo and Tribu plans (owner, 2026-12-30). The coach gives no legal or immigration advice and does no job placement."""
    def ul(items): return '<ul class="checks">' + ''.join(f'<li>{ico("check", 16)}<span>{x}</span></li>' for x in items) + '</ul>'
    def plan(name, who, months, total, blocks, price, cad, half, shared=''):
        body = ''.join(f'<h4>{h}</h4>{ul(items)}' for h, items in blocks)
        note = f'<p class="fine">{shared}</p>' if shared else ''
        return (f'<article class="role-card"><span class="tag">Durée de l’accompagnement : {months} mois</span><h3>{name}</h3><p class="fo-who">{who}</p>'
                f'<p class="fo-total"><strong>{total} h en individuel</strong><br>et un suivi chaque semaine</p>{body}{note}'
                f'<p class="fo-price"><strong>{price} €</strong> <small class="cad">({cad} $)</small><br>Deux paiements de {half} €</p>'
                f'<p class="fo-cta"><a class="btn btn-primary btn-gold" href="#demande" data-formule="{name.lower()}">Cette formule m’intéresse</a></p></article>')
    tools = ('Vos outils inclus', ['Masterclass sur le système financier canadien', 'Modèles et supports pour votre recherche d’emploi'])
    solo = plan('Solo', 'Pour une personne seule qui veut trouver du travail et s’installer au Canada', 6, 8, [
        ('Immigration, avec l’avocate', ['1 h de stratégie migratoire et compte rendu écrit', '1 h de suivi']),
        ('Coaching intégration au Canada avec le coach : 4 h', ['Plan de recherche d’emploi', 'Simulations d’entrevue, en français et en anglais', 'Suivi par courriel chaque semaine', '3 révisions de CV ou de lettre']),
        ('Vie pratique : 2 h', ['Explication du système canadien', 'Contacts utiles']), tools], '1 890', '2 880', '945')
    family = plan('Tribu', 'Pour une famille qui veut travailler et s’installer au Canada', 9, 14, [
        ('Immigration, avec l’avocate', ['2 h de stratégie migratoire et compte rendu écrit', '3 suivis en visio']),
        ('Coaching intégration au Canada avec le coach : 9 h', ['Un plan de recherche d’emploi chacun', 'Simulations d’entrevue, en français et en anglais', 'Suivi par courriel chaque semaine', '6 révisions de CV ou de lettre']),
        ('Vie pratique : 3 h', ['Explication du système canadien', 'Famille : école, garderie, allocations familiales, santé, activités des enfants', 'Contacts utiles']), tools], '3 900', '5 950', '1 950', 'Heures, suivis et révisions partagés par le couple.')
    qa = [
        ('Quelle formule choisir ?', 'Solo est pour une personne seule. Tribu est pour un couple ou une famille.'),
        ('À quel moment commencer ?', 'Quand vous êtes prêt à chercher un emploi dès maintenant.'),
        ('Le dossier d’immigration est-il compris ?', 'Non. La formule comprend la stratégie migratoire et son compte rendu écrit. Monter le dossier d’immigration fait l’objet d’un mandat à part.'),
        ('Me garantissez-vous un emploi ou la résidence permanente ?', 'Non, aucun résultat n’est garanti. Le coaching vous prépare : il n’y a ni placement ni démarche auprès des employeurs.'),
        ('Qui m’accompagne ?', 'Me Poughon pour l’immigration, et le coach, Jean-François Poughon, pour l’emploi et l’installation. Le coach n’est ni avocat ni consultant en immigration. <a href="' + URL['fr']['jeanfrancois'] + '">Découvrir Jean-François</a>.'),
        ('Comment se passe le suivi ?', 'Des heures en individuel et un suivi par courriel chaque semaine.'),
        ('Comment se fait le paiement ?', 'En deux paiements. La facturation est en dollars canadiens, taxes en sus ; les montants en euros sont indicatifs.'),
        ('Les frais gouvernementaux sont-ils compris ?', 'Non. Les frais gouvernementaux et les débours sont en plus.'),
    ]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{r}</p></div></details>' for q, r in qa)
    return f"""{page_head("Notre force : disponibles, en individuel", "Immigrer et travailler au Canada", "Une avocate pour votre stratégie d’immigration, un coach pour votre emploi et votre installation.")}
<section class="section">
  <div class="wrap">
    {jef_link()}
    <div class="role-grid fo-grid">{solo}{family}</div>
    <div class="o3 fo-carte" id="a-la-carte"><h2>Ou à la carte</h2>{EUR_NOTE}<div class="choose">{"".join(carte_cards("fr"))}</div></div>
    <h2 style="margin:40px 0 16px">Questions fréquentes</h2>
    <div class="faq">{faqh}</div>
    <div class="fo-bas">
      <p>Le détail complet de chaque formule vous est remis avant tout engagement.</p>
      <p class="fo-legal">Dollars canadiens, taxes en sus ; euros indicatifs. Non compris : dossier d’immigration (mandat à part), frais gouvernementaux et débours. Aucun résultat garanti. Jean-François Poughon n’est ni avocat ni consultant en immigration ; le coaching n’est pas un service juridique : ni placement ni démarche auprès des employeurs.</p>
      <div class="fo-kit"><p><strong>Gratuit : l’application CanImmiKit</strong></p>
        <p>TCF et TEF Canada (NCLC estimé), citoyenneté, valeurs québécoises, tirages et alertes Entrée express, délais d’IRCC, suivi de dossier, budget par province, salaire nécessaire, preuve de fonds, code CNP, guides et nouvelles d’IRCC.</p>
        <p><a href="{URL["fr"]["canimmikit"]}">Télécharger CanImmiKit</a></p></div>
      <p>Vous hésitez ? <a href="{URL["fr"]["quiz"]}">Faites votre bilan gratuit</a></p>
    </div>
  </div>
</section>
<section id="demande" class="rv-section">
  <div class="wrap rv-wrap">
    <div class="rv-card">
      <h2>Cette formule m’intéresse</h2>
      <p class="rv-lead" id="rv-lead">Laissez-nous vos coordonnées, nous vous recontactons.</p>
      <div class="rv-ok" id="rv-done" tabindex="-1" hidden role="status"><h3>Demande bien reçue.</h3><p>Nous vous recontactons rapidement. Un courriel de confirmation vient de vous être envoyé.</p></div>
      <form id="rv-form" data-api="/api/formule.php" novalidate>
        <div class="rv-grid">
          <div class="rv-field"><label for="rv-name">Prénom</label><input id="rv-name" name="name" type="text" autocomplete="given-name" maxlength="60" required></div>
          <div class="rv-field"><label for="rv-email">Courriel</label><input id="rv-email" name="email" type="email" autocomplete="email" maxlength="254" required></div>
          <div class="rv-field"><label for="rv-phone">Téléphone (facultatif)</label><input id="rv-phone" name="phone" type="tel" autocomplete="tel" maxlength="30"></div>
          <fieldset style="grid-column:1/-1;border:0;margin:0;padding:0"><legend style="font-weight:600;font-size:15px">Cochez la formule qui vous intéresse</legend><label class="rv-consent" style="margin-top:10px"><input type="radio" name="plan" value="solo"><span>Solo (une personne)</span></label><label class="rv-consent" style="margin-top:10px"><input type="radio" name="plan" value="tribu"><span>Tribu (couple ou famille)</span></label></fieldset>
          <div class="rv-field wide"><label for="rv-msg">Un mot sur votre projet (facultatif)</label><textarea id="rv-msg" name="message" maxlength="600"></textarea></div>
          <div class="rv-hp" aria-hidden="true"><label>Ne pas remplir<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        </div>
        <label class="rv-consent"><input type="checkbox" name="consent"><span>J’accepte qu’Ottavi Law Firm utilise ces renseignements pour me recontacter au sujet de ses formules.</span></label>
        <p class="rv-err" id="rv-err" role="alert" hidden></p>
        <div class="btn-row rv-actions"><button class="btn btn-primary btn-lg" id="rv-send" type="submit">Envoyer ma demande</button></div>
        <p class="rv-fine">Ces renseignements ne sont pas conservés sur le site : ils nous sont envoyés par courriel. Vous préférez écrire ? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </form>
      <noscript><p class="rv-fine">Ce formulaire a besoin de JavaScript. Écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript>
    </div>
  </div>
</section>"""


BODY['accompagnement'] = accompagnement_page


def guides_pdf(lang):
    """Paid PDF guides, one card each (the free resources stay on the Resources page)."""
    t, u = T[lang], URL[lang]
    immigrer = f'''<section id="immigrer" class="section">
  <div class="wrap res-info">
    <div class="res-thumb guide lg" aria-hidden="true"><span>{"Immigrer au Canada" if lang == "fr" else "Immigrating to Canada"}</span><small>{"Édition 2026-2027" if lang == "fr" else "2026-2027 edition"}</small></div>
    <div>
      <span class="tag">{t["guidePrice"]}</span>
      <h2>{t["guide"]}</h2>
      <ul class="checks">{li(t["guidePoints"], "checks")}</ul>
      <a class="btn btn-primary" href="{GUIDE_IMMIGRER}" rel="noopener">{t["guideCta"]}</a>
      <p class="fine">{t["guideNote"]}</p>
    </div>
  </div>
</section>'''
    job = ''
    if lang == 'fr':
        job = f'''<section id="emploi" class="section tint">
  <div class="wrap ebook-detail">
    <img class="ebook-cover" src="/assets/ebook-emploi-cover.jpg" alt="Couverture du guide « Décrocher un emploi au Canada depuis l'Europe »" width="640" height="828" loading="lazy">
    <div class="offer-main">
      <span class="eyebrow">Guide pratique · PDF</span>
      <h2>{t["titles"]["ebookEmploi"]}</h2>
      <p class="lead">{t["jobBlurb"]}</p>
      <p class="fine">{t["jobPrice"]}</p>
      <div class="btn-row"><a class="btn btn-primary" href="{u["ebookEmploi"]}">{t["jobCta"]}</a></div>
    </div>
  </div>
</section>'''
    alberta = f'''<section id="alberta" class="section{" tint" if lang != "fr" else ""}">
  <div class="wrap ebook-detail">
    <img class="ebook-cover" src="/assets/ebook-alberta.jpg" alt="{t["ebookCover"]}" width="600" height="848" loading="lazy">
    <div class="offer-main">
      <span class="eyebrow">{t["ebookEyebrow"]} · {t["ebookSub"]}</span>
      <h2>{t["ebook"]}</h2>
      <p class="lead">{t["ebookPitch"]}</p>
      <h3 class="mini-title">{t["ebookListTitle"]}</h3>
      <ul class="checks">{li(t["ebookPoints"], "checks")}</ul>
      <p class="callout">{t["ebookBonus"]}</p>
      <div class="buy-row">
        <div class="price"><span class="price-amount">{t["ebookPrice"]}</span><span class="price-unit">CAD</span></div>
        <a class="btn btn-primary" href="{EBOOK}" rel="noopener">{t["ebookCta"]}</a>
      </div>
      <p class="fine">{t["notAlberta"]}</p>
    </div>
  </div>
</section>'''
    return f'''{page_head(t["nav"]["guidesPdf"], t["guidesPdfTitle"], t["guidesPdfLead"])}

{immigrer}

{job}

{alberta}

<section class="section">
  <div class="wrap">
    <p>{t["guidesPdfFree"]} <a href="{u["ressources"]}">{t["guidesPdfFreeLink"]}</a>{t["guidesPdfFreeEnd"]}</p>
  </div>
</section>

{final_cta(lang)}'''


BODY['guidesPdf'] = guides_pdf



def news_list(lang):
    u = URL[lang]
    items = ''.join(f'<h2><a href="{u["actu:" + a["slug"]]}">{html.escape(a["title"], quote=False)}</a></h2>'
                    f'<p class="muted"><time datetime="{a["date"]}">{date_fr(a["date"])}</time></p>'
                    f'<p>{html.escape(a["description"], quote=False)}</p>' for a in ARTICLES)
    return f'''{page_head("Actualités", "Immigration canadienne : les nouvelles d'IRCC", "Ce qui change, expliqué simplement, avec les sources officielles.")}
<section class="section">
  <div class="wrap legal">
    {items}
  </div>
</section>'''


def news_page(a):
    def body(lang):
        t, u = T[lang], URL[lang]
        sources = ''.join(f'<li><a href="{html.escape(url)}" rel="noopener">{html.escape(name, quote=False)}</a></li>' for name, url in a['sources'])
        return f'''{page_head("Actualités", html.escape(a["title"], quote=False), date_fr(a["date"]))}
<section class="section">
  <div class="wrap legal guide-body">
    {body_html(a["body"])}
    <h2>Sources</h2>
    <ul class="guide-sources">{sources}</ul>
    <div class="btn-row"><a class="btn btn-primary btn-lg" href="{u["quiz"]}">Faire le questionnaire gratuit</a><a class="btn btn-ghost btn-lg" href="{u["actualites"]}">Toutes les actualités</a></div>
    <p class="fine disclaimer">Information générale à la date de publication, ne constitue pas un avis juridique. Les règles changent : vérifiez la source officielle avant d'agir.</p>
  </div>
</section>'''
    return body


BODY['actualites'] = news_list
BODY.update({'actu:' + a['slug']: news_page(a) for a in ARTICLES})



def plain(text):
    """Text without tags or entities, for the structured data."""
    return html.unescape(re.sub(r'<[^>]+>', ' ', text)).replace('\xa0', ' ').replace('\u2011', '-').strip()


def amount(text):
    return float(re.sub(r'[^\d,.]', '', text).replace(',', '.'))


def structured_data(lang, page):
    """schema.org data for the page, as a JSON-LD script."""
    t, u = T[lang], URL[lang]
    firm = {
        '@type': 'LegalService', '@id': f'{SITE}/#firm', 'name': 'Ottavi Law Firm', 'url': SITE + u['home'],
        'description': t['descs']['home'], 'image': f'{SITE}/assets/og-{lang}.jpg', 'telephone': PHONE_TEL, 'email': EMAIL,
        'address': {'@type': 'PostalAddress', 'streetAddress': ADDRESS['street'], 'addressLocality': ADDRESS['city'], 'addressRegion': ADDRESS['region'],
                    'postalCode': ADDRESS['postcode'], 'addressCountry': ADDRESS['country']},
        'areaServed': {'@type': 'Country', 'name': 'Canada'}, 'sameAs': [INSTA],
        'availableLanguage': ['fr', 'en'],
    }
    lawyer = {
        '@type': 'Person', '@id': f'{SITE}/#lawyer', 'name': 'Vanessa Poughon', 'jobTitle': t['eyebrow'].split(', ')[-1].capitalize(),
        'url': SITE + u['cabinet'], 'image': f'{SITE}/assets/vanessa-poughon-toge.jpg', 'worksFor': {'@id': f'{SITE}/#firm'},
        'knowsAbout': t['areas'], 'sameAs': [html.unescape(t['affiliations'][0][5])],
        'memberOf': [{'@type': 'Organization', 'name': name} for name in ('Barreau du Québec', 'AQAADI', 'Canadian Immigration Lawyers Association')],
    }
    graph = []
    if page in PAGES + OFFER_PAGES and not page.startswith('actu:'):
        graph += [firm, lawyer]
    if page in TOOL_PAGES:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['nav']['ressources'], 'item': SITE + u['ressources']},
            {'@type': 'ListItem', 'position': 3, 'name': plain(t['quizCrumb']), 'item': SITE + u[page]},
        ]})
    if page == 'home':
        graph.append({'@type': 'WebSite', '@id': f'{SITE}/#website', 'name': 'Ottavi Law Firm', 'url': SITE + u['home'], 'inLanguage': lang,
                      'publisher': {'@id': f'{SITE}/#firm'}})
    elif page in TOOL_PAGES:
        pass
    elif page == 'auditWorker':
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['nav']['services'], 'item': SITE + u['services']},
            {'@type': 'ListItem', 'position': 3, 'name': plain(t['audit']), 'item': SITE + u[page]},
        ]})
        graph.append({'@type': 'Service', '@id': f'{SITE}{u[page]}#service', 'name': plain(t['audit']), 'description': t['descs'][page],
                      'serviceType': plain(t['specialty']), 'provider': {'@id': f'{SITE}/#firm'}, 'areaServed': {'@type': 'Country', 'name': 'Canada'},
                      'offers': {'@type': 'Offer', 'price': amount(t['auditPrice']), 'priceCurrency': 'CAD', 'url': SITE + u[page]}})
    elif page == 'canimmikit':
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['nav']['ressources'], 'item': SITE + u['ressources']},
            {'@type': 'ListItem', 'position': 3, 'name': 'CanImmiKit', 'item': SITE + u[page]},
        ]})
        graph.append({'@type': 'MobileApplication', 'name': 'CanImmiKit', 'description': t['descs'][page], 'inLanguage': ['fr', 'en'],
                      'operatingSystem': 'Android, iOS', 'applicationCategory': 'UtilitiesApplication', 'url': SITE + u[page],
                      'downloadUrl': [CANIMMIKIT_ANDROID, CANIMMIKIT_IOS], 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'CAD'}})
    elif page == 'ebookEmploi':
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': plain(t['titles'][page]), 'item': SITE + u[page]},
        ]})
    elif page.startswith('actu:'):
        a = next(a for a in ARTICLES if page == 'actu:' + a['slug'])
        graph += [firm, lawyer]
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['nav']['actualites'], 'item': SITE + u['actualites']},
            {'@type': 'ListItem', 'position': 3, 'name': a['title'], 'item': SITE + u[page]},
        ]})
        graph.append({'@type': 'NewsArticle', 'headline': a['title'], 'description': a['description'], 'datePublished': a['date'],
                      'inLanguage': lang, 'image': f'{SITE}/assets/og-{lang}.jpg', 'mainEntityOfPage': SITE + u[page],
                      'author': {'@id': f'{SITE}/#lawyer'}, 'publisher': {'@id': f'{SITE}/#firm'}})
    elif page == 'masterclass':
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': 'Masterclass', 'item': SITE + u[page]},
        ]})
    elif page == 'coaching':
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': 'Coaching installation', 'item': SITE + u[page]},
        ]})
    elif page == 'relecture':
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['nav']['services'], 'item': SITE + u['services']},
            {'@type': 'ListItem', 'position': 3, 'name': plain(t['titles'][page]), 'item': SITE + u[page]},
        ]})
        graph.append({'@type': 'Service', '@id': f'{SITE}{u[page]}#service', 'name': plain(t['titles'][page]), 'description': t['descs'][page],
                      'serviceType': plain(t['specialty']), 'provider': {'@id': f'{SITE}/#firm'}, 'areaServed': {'@type': 'Country', 'name': 'Canada'}})
    elif page in G.KEYS:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['nav']['ressources'], 'item': SITE + u['ressources']},
            {'@type': 'ListItem', 'position': 3, 'name': plain(t['titles'][page]), 'item': SITE + u[page]},
        ]})
        graph.append({'@type': 'Article', 'headline': plain(t['titles'][page]), 'description': t['descs'][page],
                      'inLanguage': lang, 'image': f'{SITE}/assets/og-{lang}.jpg', 'mainEntityOfPage': SITE + u[page], 'author': {'@id': f'{SITE}/#lawyer'}, 'publisher': {'@id': f'{SITE}/#firm'}})
    elif page == 'jeanfrancois':
        graph.append({'@type': 'Person', '@id': f'{SITE}{u[page]}#person', 'name': 'Jean-François Poughon', 'jobTitle': 'Coach carrière, installation et intégration canadienne',
                      'image': f'{SITE}/assets/jean-francois-poughon.jpg', 'url': SITE + u[page], 'worksFor': {'@id': f'{SITE}/#firm'},
                      'sameAs': ['https://www.linkedin.com/in/jean-francois-poughon-android-developper/']})
    else:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['nav']['home'], 'item': SITE + u['home']},
            {'@type': 'ListItem', 'position': 2, 'name': plain(t['nav'].get(page) or t['legalNav'].get(page) or t['titles'][page]), 'item': SITE + u[page]},
        ]})
    if page == 'services':
        priced = [('consult', 'consultPrice', u['services'] + '#consultations'), ('flash', 'flashPrice', u['services'] + '#flash')]
        firm['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': plain(t['servicesTitle']), 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': plain(t[name]), 'provider': {'@id': f'{SITE}/#firm'}},
             'price': amount(t[cost]), 'priceCurrency': 'CAD', 'url': SITE + target}
            for name, cost, target in priced]}
    data = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<script type="application/ld+json">{data}</script>'


def old_audit_redirect(lang):
    """The owner's old worker audit link (/services/#audit, shared in ManyChat, emails, Instagram) now leads to the
    dedicated page. A fragment never reaches the server, so this runs in the browser, first thing in <head>; only on
    a fresh load (not on in-page hash changes, reloads or back/forward), keeping the query string (UTM)."""
    here, target = URL[lang]['services'], URL[lang]['auditWorker']
    rel = posixpath.relpath(target, here) + '/'
    return ("<script>(function(){var n=window.performance&&performance.getEntriesByType&&performance.getEntriesByType('navigation')[0];"
            f"if(location.hash==='#audit'&&!(n&&n.type!=='navigate'))location.replace('{rel}'+location.search)}})()</script>\n")


def priced_body(lang, page):
    """Page content plus the plans band. Legal terms and news keep their dollar amounts (billing, government fees)."""
    body = BODY[page](lang)
    band = formules_band(lang) if page in FORMULES_PAGES or page.startswith('actu:') or page in {g['key'] for g in G.GUIDES} else ''
    if page not in LEGAL_PAGES and not page.startswith('actu'):
        priced = euros_first(body, lang)
        if priced != body and 'eur-note' not in priced:
            priced += EUR_NOTE if lang == 'fr' else '<p class="eur-note">Euro amounts are indicative; billing is in Canadian dollars.</p>'
        body = priced
    return body + band


def render(lang, page):
    t = T[lang]
    hidden = page in HIDDEN_PAGES
    extra = assets = ''
    if hidden or page in TOOL_PAGES:
        # The CSP meta must come first: it only covers what loads after it. The free tool is indexed (no robots meta).
        extra = (f'<meta http-equiv="Content-Security-Policy" content="{QUIZ_CSP if page == 'quiz' else FORM_CSP}">\n'
                 + ('<meta name="robots" content="noindex, nofollow">\n' if hidden else '')
                 + '<meta name="referrer" content="no-referrer">\n')
        assets = ''.join(f'\n<link rel="stylesheet" href="/{a}?v={asset_version(a)}">' if a.endswith('.css')
                         else f'\n<script src="/{a}?v={asset_version(a)}" defer></script>' for a in PAGE_ASSETS[page])
    elif page in ('relecture', 'accompagnement'):
        extra = (f'<meta http-equiv="Content-Security-Policy" content="{RELECTURE_CSP}">\n<meta name="referrer" content="no-referrer">\n')
        assets = ''.join(f'\n<link rel="stylesheet" href="/{a}?v={asset_version(a)}">' if a.endswith('.css')
                         else f'\n<script src="/{a}?v={asset_version(a)}" defer></script>' for a in (RELECTURE_ASSETS if page == 'relecture' else FORMULE_ASSETS))
    title = t['titles'][page] if page == 'home' else f'{t["titles"][page]} — Ottavi Law Firm'
    alts = '' if page in HIDDEN_PAGES else '\n'.join(f'<link rel="alternate" hreflang="{code}" href="{SITE}{URL[code][page]}">' for code in (('fr',) if page in FR_ONLY else ('fr', 'en')))
    other = 'en' if lang == 'fr' else 'fr'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
{extra}{old_audit_redirect(lang) if page == 'services' else ''}<meta name="format-detection" content="telephone=no">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{t["descs"][page]}">
{'' if hidden else '<meta name="robots" content="' + ('noindex, nofollow' if page == 'auditWorker' or page in UNLISTED else 'index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1') + '">' + chr(10)}<link rel="canonical" href="{SITE}{URL[lang][page]}">
<meta name="theme-color" content="#FAF7F2">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ottavi Law Firm">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{t["descs"][page]}">
<meta property="og:url" content="{SITE}{URL[lang][page]}">
<meta property="og:image" content="{SITE}/assets/og-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'fr_CA' if lang == 'fr' else 'en_CA'}">
<meta property="og:locale:alternate" content="{'fr_CA' if other == 'fr' else 'en_CA'}">
<meta property="og:image:alt" content="Ottavi Law Firm — {t["photoLabel"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{t["descs"][page]}">
<meta name="twitter:image" content="{SITE}/assets/og-{lang}.jpg">
{alts}
{'' if page in HIDDEN_PAGES else f'<link rel="alternate" hreflang="x-default" href="{SITE}{URL["fr"][page]}">'}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/inter-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts/fonts.css?v={asset_version("assets/fonts/fonts.css")}">
<link rel="stylesheet" href="/assets/site.css?v={asset_version("assets/site.css")}">
<script src="/assets/site.js?v={asset_version("assets/site.js")}" defer></script>{assets}
{'' if hidden or page == 'auditWorker' else structured_data(lang, page)}
</head>
<body class="page-{'form' if page in ('formRP', 'formHV', 'formIEC') else page.split(':')[0]}">
{header(lang, page)}
<main id="main">
{priced_body(lang, page)}
</main>
{footer(lang, page)}
</body>
</html>
'''


def relative_links(html, here):
    """Rewrites href/src="/..." to paths relative to the page at URL `here`."""
    def rel(m):
        target = m.group(2)
        path, _, frag = target.partition('#')
        r = posixpath.relpath(path, here)
        if path.endswith('/'):
            r = '' if r == '.' else r + '/'
        if not r and not frag:
            r = './'
        return f'{m.group(1)}="{r}{"#" + frag if frag else ""}"'
    return re.sub(r'(href|src)="(/[^"]*)"', rel, html)


def sitemap():
    """Every page in both languages, each listing its translation."""
    entries = ''
    for lang in ('fr', 'en'):
        for page in PAGES + OFFER_PAGES + TOOL_PAGES + LEGAL_PAGES:
            if page == 'auditWorker' or page in UNLISTED:
                continue
            if lang != 'fr' and page in FR_ONLY:
                continue
            links = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{code}" href="{SITE}{URL[code][page]}"/>' for code in (('fr',) if page in FR_ONLY else ('fr', 'en')))
            links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{URL["fr"][page]}"/>'
            entries += f'  <url>\n    <loc>{SITE}{URL[lang][page]}</loc>{links}\n  </url>\n'
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            f'{entries}</urlset>\n')


# Server side of the free tool's results email (api/resultats.php): the texts it needs, read from programmes.js so they
# are written once. The rules (`match`, `when`, `show` functions) stay in the browser; the email only uses the texts.
API_DATA = 'api/programmes-data.php'
NODE_DUMP = """
globalThis.window = {};
require(process.argv[1]);
var D = window.QP_DATA;
function pick(o, keys) { var r = {}; keys.forEach(function (k) { if (o[k] !== undefined) r[k] = o[k]; }); return r; }
var out = {
  ui: { fr: D.ui.fr, en: D.ui.en },
  questions: [],
  programs: D.programs.map(function (p) { return pick(p, ['id', 'name', 'summary', 'link']); }),
  generalLink: D.links.general,
  maxResults: D.maxResults
};
D.steps.forEach(function (s) { s.questions.forEach(function (q) {
  out.questions.push({ id: q.id, type: q.type, short: q.short || q.label, options: q.options.map(function (o) { return pick(o, ['v', 'fr', 'en']); }) });
}); });
process.stdout.write(JSON.stringify(out));
"""


def api_data():
    """Writes api/programmes-data.php (a PHP file returning an array, so it shows nothing if opened in a browser;
    api/.htaccess also denies it). Needs Node.js to read programmes.js; without it, the committed file is kept."""
    path = os.path.join(ROOT, API_DATA)
    node = shutil.which('node')
    if not node:
        if os.path.exists(path):
            print(f'warning: node not found, {API_DATA} not regenerated (rebuild with Node.js after changing programmes.js)')
            return
        raise SystemExit(f'node is needed to write {API_DATA}')
    raw = subprocess.run([node, '-e', NODE_DUMP, os.path.join(ROOT, 'assets/outil-programmes/programmes.js')],
                         check=True, capture_output=True, text=True).stdout
    data = json.loads(raw)
    data['site'] = SITE
    data['email'] = EMAIL
    data['calendly'] = DISCOVERY
    body = json.dumps(data, ensure_ascii=False, indent=1)
    assert '\nQPDATA' not in body
    with open(path, 'w') as f:
        f.write("<?php\n// Generated by tools/build.py from assets/outil-programmes/programmes.js: do not edit.\n"
                "if (!defined('QP_API')) { http_response_code(404); exit; }\n"
                f"return json_decode(<<<'QPDATA'\n{body}\nQPDATA\n, true);\n")
    print(API_DATA)


def main():
    api_data()
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
        f.write(sitemap())
    for lang in ('fr', 'en'):
        for page in PAGES + OFFER_PAGES + TOOL_PAGES + LEGAL_PAGES + HIDDEN_PAGES:
            if lang != 'fr' and page in FR_ONLY:
                continue
            here = URL[lang][page]
            path = os.path.join(ROOT, here.strip('/'), 'index.html')
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w') as f:
                f.write(relative_links(render(lang, page), here))
            print(os.path.relpath(path, ROOT))


if __name__ == '__main__':
    main()
