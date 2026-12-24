# Follow-up

What's left on the new site, which has replaced her old one.

Today: the new site lives at https://www.ottavilawfirm.com, on her GoDaddy cPanel.
`vpavocat.com` and `www.vpavocat.com` redirect to it.

## 1. Sign-up forms

Guide, CV and newsletter are done: their buttons open her systeme.io pages (`/guidegratuit`, `/cvcanadien-e5451c58-4a4b1be3`,
`/newsletter`), which collect the email. The home page section is shareable at `/#newsletter` and `/en/#newsletter`.

- [ ] "S'installer au Canada" guide (PDF, 9 pages, French): funnel 7796028 exists (capture `/sinstaller-au-canada`, thank-you `/mercisinstalleraucanada`) and `INSTALL_GUIDE`
      points to it, but the delivery rule is NOT saved: no email goes out on sign-up. In the capture page's automation rules, create "opt-in → send email" with the email
      "Votre guide « S'installer au Canada » est arrivé" (PDF attached, body was truncated on save, retype it), then test with a real address. Do not deploy the site link before that.
- [ ] Test the guide, CV and newsletter pages with a test email address: contact created, document received

Her old forms and thank-you pages only exist on `www.vpavocat.com`, so they stop working when `www` switches.

## Intake form (`/formulaire/mobilite-francophone/`, French only for now)

Private link Me Poughon sends to clients: answers save in the client's browser, a progress file moves them to another
device, and the PDF is made in the browser and emailed by the client. Nothing reaches a server.

- [x] Questions = IMM 5710 (work permit inside Canada), in IRCC's wording (2026-11-23); questionnaire version 2
- [x] Francophone Mobility (2026-11-24): first question = where the client is; in Canada → IMM 5710, outside → IMM 1295; questionnaire version 3
- [ ] IMM 5707 (family information) set aside by the owner: PDF + `assets/ircc/imm5707-map.js` kept; re-add to `tools/ircc/prepare.py` FORMS and the questionnaire when needed
- [ ] Me Poughon reviews the questionnaire wording and the English translations of the questions
- [x] « Valider » passes in Acrobat on an IMM 5710 (client in Canada) and an IMM 1295 (client in France) made by the tool (owner, 2026-11-24)
- [ ] Re-run « Valider » on the first real client files (other statuses, permit types, US/phone cases not covered by the test client)
- [ ] When IRCC publishes a new IMM 5710 or IMM 1295: replace the PDF in `tools/ircc/`, run `tools/ircc/prepare.py`, check the field paths in `assets/ircc/imm5710-map.js` / `imm1295-map.js`
- [x] Address that receives the PDFs: `contact@vpavocat.com` (owner, 2026-11-23)
- [x] Privacy page: line saying the questionnaires keep answers on the client's device and send nothing (2026-11-30)
- [ ] Test on a phone (iPhone Safari + Android Chrome): resume after closing the browser, progress file, PDF download
- [ ] Later: read `reponses.json` from received PDFs in LawyerTool's import, so nothing is retyped

## Permanent residence questionnaire (`/formulaire/immigration-permanente/`, French only)
- [ ] Me Poughon reads the questions (merged from her « Création de profil Entrée express » and the detailed questionnaire), especially the choices in `DECISIONS.md` (2026-11-25).
- [ ] Phone/Safari test, like the mobility form.

## Travel and address history questionnaire (`/formulaire/historique-voyages/`, French only)
- [ ] Me Poughon reads the questions (her IRCC-style wording: trips over 10 years / since 18th birthday for the client and family, then all addresses with no gap).
- [ ] Phone/Safari test, like the other forms. No IRCC tool reads these answers (PDF + `reponses.json` only).

## 2. Content to confirm with her

- [x] Address: 236 Paint Horse Drive, Cochrane (Alberta) T4C 0X1 since 2026-12-08 (owner); Info-Barreau confirmed an address outside Québec is allowed
- [x] Photo: replaced by the photo she sent (2026-11-30)
- [ ] Review the English translations

## Legal pages (draft)

`/cgv/` and `/confidentialite/` (and EN) come from `tools/legal.py` and are drafts.

- [x] CGV: her answers applied (2026-11-01), except taxes
- [x] Privacy page: her answers applied (2026-11-01), host corrected to GoDaddy
- [ ] Me Poughon rereads the new wording: CGV 14-day EU withdrawal and "quelques jours ouvrables"; privacy retention
- [ ] Privacy impact assessment for providers outside Québec: she confirmed the provider list, not that an assessment was done
- [ ] Then remove `DRAFT_NOTE` and the `todo()` calls (none left on the pages)
- [ ] Taxes: the 3 products are at 0 % (Exclue) in systeme.io while the site says "+ tx". Each product has one rate field
      (Ressources > Produits physiques), with no rate per province or country, and the assistant account can open it.
      She must give the rate(s) and her GST/QST registration. The CGV says "taxes applicables, le cas échéant" until then
- [ ] After approval, change the payment pages' tick boxes to link the CGV (the guide's says "présentes conditions générales")
      and to add the EU waiver: she asks for immediate delivery and gives up the 14-day withdrawal. Without it the CGV's early end doesn't hold

## SEO

On the site since the `seo-foundations` PR: canonical and absolute hreflang tags, `sitemap.xml` (generated by `tools/build.py`), `robots.txt`,
a title and description per page, clearer H1s, schema.org data, browser cache headers.

- [ ] Google Search Console: add `www.ottavilawfirm.com` (DNS TXT, user types the SMS code), submit `sitemap.xml`, request indexing of the home page
- [ ] Search Console, Change of Address tool: old site `vpavocat.com` to the new one, once both are verified
- [ ] Bing Webmaster Tools: import from Search Console
- [ ] Settle the address first (section 2): it feeds the page text, the structured data (`ADDRESS` in `tools/content.py`) and every listing below
- [ ] Google Business Profile for the firm, same name, address and phone as the site
- [ ] Update the site link on her Instagram, Barreau, AQAADI and CILA profiles to `www.ottavilawfirm.com` (the links are also the best backlinks she can get)
- [ ] Content: the site has 5 real pages, so it can't rank for much beyond her name. Add pages she reviews and signs, one topic each:
      Entrée express, Mobilité francophone, permis d'études, Alberta programs for French speakers. Don't target "avocat Alberta": she isn't a Law Society of Alberta member

## 3. Before switching `www`

- [ ] She approves https://www.ottavilawfirm.com
- [ ] Real test purchase from the new site: worker audit (`commande-22ec70a7`, funnel AUDIT TRAVAILLEUR PAYMENT → confirmation email)
- [ ] Student audit removed from the site (owner, 2026-12-08). Removed from the CGV too (owner OK, 2026-12-08). Still to do in her Chrome (owner asked; no computer was connected): remove the student audit from ManyChat and systeme.io (order page `d4acbe58-5b116c48`, funnel AUDIT ETUDES PAYMENT, any link to `/services/#audit-etudiant`), which now lands on the top of the Services page.
- [ ] Real test purchase: ebook (`guidealbertaachat-ee964b16`, funnel EBOOK ALBERTA PAYMENT): file delivered, emails, automation rules
- [ ] Find where she shares `www.vpavocat.com/audit_travailleur` or `/commande` (Instagram, emails, ads); add redirect
      pages on the new site to the `a5c6-contact.systeme.io` pages of the same name

## 4. The switch (GoDaddy DNS: user types the SMS code to save)

- [x] `ottavilawfirm.com` moved to her cPanel: GoDaddy set the DNS when the domain was added, and AutoSSL issued the certificate
- [x] GitHub Pages disabled and `CNAME` removed
- [x] systeme.io pages: header/footer links and favicon now point to `www.ottavilawfirm.com` (the 3 PAYMENT order pages, CV, `/commande`)
- [x] Delete `robots.txt` (done before her approval, user's decision)
- [x] `vpavocat.com` and `www.vpavocat.com`: GoDaddy forwarding (301) to `https://www.ottavilawfirm.com`, done before her approval (user's decision).
      Paths aren't kept. To restore her old home page, set `www` back to CNAME `d2m106fbjcka9h.cloudfront.net`
- [ ] Delete the `new` CNAME on `vpavocat.com` once the new domain works
- [ ] On `vpavocat.com`, don't touch: MX, SPF, DMARC, Microsoft 365 records, systeme.io DKIM (`systemeio1/2._domainkey`), Amazon SES
- [ ] After: full purchase test again, and an email to `contact@vpavocat.com` still arrives

The full DNS list before any change is saved in the session notes (27 records, 2026-10-28).

## 5. Repo

- [ ] Commit author shows the user's personal Gmail and computer name. Set this repo's git email to the GitHub
      noreply address or `contact@kallistesoft.ca` (and decide whether to rewrite past history: force-push)

## Services page list (owner, 2026-11-26) — PR feature/services-faq-prix-nom
- Anonymized sample audit report: waiting for Me Poughon's file; then add it under the audit (no client testimonials, ever: ethics rule).
- Checkout checkbox on the systeme.io order pages: make its wording match CGV section 5 (refund only if the report is never sent).
- "OttaviLaw Firm Inc." / "vpavocat.com" variants are on the systeme.io pages (checkout, thank-you, injected header/footer), not in this repo: rename to "Ottavi Law Firm" in Chrome.

## Audit Éclair Travailleur page (2026-11-30) — PR feature/page-audit-travailleur
- [ ] Me Poughon rereads the new wording of the Audit Éclair Travailleur page (`/audit-eclair-travailleur/`). Everything else on the
      page is her existing audit text. New texts (`tools/content.py`, keys `aw*` and `titles`/`descs['auditWorker']`, FR and EN):
      SEO title and description; « Pour qui » title and the 4 profiles; 
      « Ce que contient votre bilan » title, lead and the 3 items (points forts, points faibles, programmes à cibler);
      the eyebrows « En 4 étapes » and « Pourquoi »; « Et après votre audit ? » and its paragraph;
      the final call to action title and line; the Services link « Tout savoir sur l'Audit Éclair Travailleur ».

## Ethics review (2026-12-03)

Done on the site (PR « Ethics review »): softer wording (no "de confiance", "meilleure stratégie", "faux pas", "hasard", "Nous assurons la conformité"),
fees note (IRCC fees and disbursements not included, other services may be needed) on Services, the audit page and in the CGV,
footer disclaimer (general information, not legal advice), ebook "Valeur totale : 39 $" removed, fonts self-hosted (no Google Fonts), Québec privacy law named.

Waiting on Me Poughon:
- [ ] "Avocate en immigration canadienne" (page titles, photo alt): keep, or "Avocate — pratique en droit de l'immigration"? To check with Info-Déonto (art. 12, 19)
- [ ] Practising from Alberta without being a Law Society of Alberta member: confirm with the Barreau du Québec and the LSA; check the liability insurance covers it
- [x] Professional address: Info-Barreau (2026-12-08) says an address outside Québec is allowed (used to mail the member card); site now shows Cochrane, AB
- [x] "Nous" kept: she does not work alone (2026-12-03)
- [x] Bio: no years in Canada added (owner, 2026-12-03); the nine years stay marked « en France »
- [x] Ebook « Valeur totale : 39 $ » removed (owner, 2026-12-03)
- [x] CGV §7: audit report = personalised analysis, lawyer-client relationship limited to it, fee conciliation and arbitration (Barreau du Québec); FAQ aligned (2026-12-03)
- [x] Privacy §4: providers' countries named (where each company is based); payment provider = systeme.io's (2026-12-03)
- [x] Payment provider: Stripe (owner, 2026-12-03), named in privacy §4
- [ ] Confirm whether a privacy impact assessment was done
- [ ] Questionnaire PDFs arrive by plain email: offer a secure upload or a password-protected PDF
- [ ] systeme.io forms (guide, CV, newsletter): separate, explicit consent to the newsletter (CASL / LCAP)
- [ ] Ads archive (art. 150): the git history keeps every version of the site; keep copies of Instagram/ManyChat ads 12 months

## Free tool « Quel programme ? » (2026-12-08) — PR feature/outil-quel-programme
- [ ] Me Poughon valide les règles et les textes de l'outil Quel programme (assets/outil-programmes/programmes.js) avant diffusion:
      questions, program names, « pourquoi cette piste », general conditions, notes, « points à renforcer », disclaimer, next steps,
      the mailto summary, and the page title/description/card texts (`quiz*` keys and `titles`/`descs['quiz']` in `tools/content.py`).
      Points to check first: Mobilité francophone French level (NCLC 5, which skills), EIC countries and age limits (Suisse, Belgique, rest of the EU),
      Start-up Visa status (intake caps/pause), pilots' names and French level, Québec PSTQ wording (no PEQ mentioned), super visa insurance and income.
- [ ] Open each official link in the tool (canada.ca was not reachable from the build session) and replace the general Canada.ca link
      where she has the exact page (Mobilité francophone, permis de travail, pilotes, Atlantique).
- [ ] Phone test (iPhone Safari, Android Chrome): the two email buttons open the mail app with the summary; print / PDF.

### Results by email (api/resultats.php) and « 100 % gratuit » badges
- [ ] After merge, test the email on the live site: ask for the results with a Gmail and an Outlook address; check inbox AND spam,
      the copy « [Outil] … » at contact@vpavocat.com (first name, email, newsletter OUI/NON, « Inscription systeme.io » line), FR and EN pages.
- [ ] Her GoDaddy DNS: check SPF (and DKIM if cPanel offers it, cPanel > Email Deliverability) for ottavilawfirm.com, so mail from
      no-reply@ottavilawfirm.com sent by the hosting isn't flagged as spam. Do not touch the Search Console TXT record.
- [ ] systeme.io sign-up for visitors who tick the newsletter box (owner steps; Claude never handles the key):
      1. systeme.io > Paramètres > Clé API publique: create a key;
      2. create the tag « outil-quel-programme » and note its numeric ID;
      3. GitHub repo > Settings > Secrets and variables > Actions: add `SYSTEME_API_KEY`, `SYSTEME_TAG_ID` (and optionally `SITE_FORM_SECRET`,
         any long random text; without it a random key is made at each deploy);
      4. push/redeploy, then build her automation rule « tag ajouté (outil-quel-programme) → séquence ».
      Until then the copy says « Inscription systeme.io : désactivée » and she adds consenting people by hand.
- [ ] À vérifier: the systeme.io API calls were written from memory (developer.systeme.io was not reachable from the session):
      POST /api/contacts {email, locale, fields[{slug: first_name, value}]}, on 422/409/400 GET /api/contacts?email=…, then
      POST /api/contacts/{id}/tags {tagId}, header X-API-Key. Check against the docs, then test once with her key (the copy shows OK/échec).
- [ ] Me Poughon rereads the new wording: form labels and consent boxes, privacy line, email texts (`send*`, `email*` keys in programmes.js),
      the privacy policy sentence (section 2) and the « 100 % gratuit » badge.

## Ebook « Décrocher un emploi au Canada depuis l'Europe » (2026-12-10)
- Page /guide-emploi-canada/ prête. Achat via la page Systeme.io (`EBOOK_EMPLOI`, tools/content.py, depuis le 2026-12-11 ; l'ancien lien Stripe n'est plus utilisé). Workflow Systeme.io « Ebook emploi - suivi après achat » : tag `achat-ebook-emploi` + e-mail avec le lien du PDF. Mot-clé ManyChat TRAVAIL → /guide-emploi-canada/.
- 1er janvier 2027 : 39 $ CAD (29 $ jusqu'au 31 décembre 2026) (page, produit, prix Stripe). Textes à relire par Me Poughon, dont la question remboursement.

## Consentement infolettre sur les pages Systeme.io gratuites (2026-12-16)
- [ ] Guide « S'installer au Canada » et modèle de CV : ajouter sur le formulaire Systeme.io une case infolettre facultative, non cochée,
      avec nom et adresse du cabinet, désabonnement possible et lien vers /confidentialite/. N'ajouter à la liste que les personnes qui cochent.
      (LCAP, Loi 25, RGPD : à valider par Me Poughon.)
- [ ] Page `/canimmikit/` (owner 2026-12-20): texts taken from the Google Play listing; Me Poughon to reread them. Add the screenshots of the app and the icon when available (not on the page yet).
- [ ] Working Holiday / Young Professionals questionnaire (`/formulaire/pvt-jeunes-professionnels/`, 2026-12-24): Me Poughon reads the questions (wording follows IRCC, facts checked on canada.ca); confirm the age limits per country (not asked on the form, she checks eligibility with the client) and the portal link (`PORTAL` still empty)
