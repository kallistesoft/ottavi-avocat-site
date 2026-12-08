# Decisions

Non-blocking choices Claude made with its default; owner validates later. When a choice isn't blocking, write it
here with the default taken and keep working; ask only when it blocks.

| Date | Decision | Default taken | Status |
|---|---|---|---|
| 2026-12-03 | Ethics review: ebook « Valeur totale : 39 $ » | removed | owner, 2026-12-03 |
| 2026-12-03 | Ethics review: « Avocate en immigration canadienne » | kept (no « spécialiste »/« expert » on the site); listed in FOLLOW-UP for Info-Déonto | to validate |
| 2026-12-03 | Fonts | Fraunces + Inter served from `assets/fonts/` (latin and latin-ext only) instead of Google Fonts, so no visitor IP goes to Google | to validate |
| 2026-11-30 | More gold, little pink (owner): where plum stays and which gold | plum `#9B3F78` (hover `#7C2F5F`) only on primary buttons (incl. the closing band's main button), the logo's double rule (light plum `#C77BA9` on dark) and the active Services chip; everything else gold: `#7F6128` text/icons on ivory and white (4.9:1 to 5.8:1, `#8A6A2E` failed on the tints), `#D9B979` on dark (6.0:1 to 9.1:1), gold fills `#D9B979` with dark text (9.1:1), warm gold glows on the dark bands, closing band now dark. Intake form and /outil/ follow; favicon and the intake PDF's plum headings unchanged | to validate |
| 2026-11-30 | Worker audit page (`/audit-eclair-travailleur/`, `/en/express-audit-worker/`): main nav | not in the nav or the footer links (nav kept as is); reached from the home audit card, a link in the Services audit section, and the sitemap. On that page the phone bar shows Consultation + « Réserver mon audit » | to validate |
| 2026-11-30 | Services page: band rhythm after moving the FAQ under the worker Audit Éclair | student offer no longer tinted (audit light, FAQ tint, student light, consult dark, flash light, mandate tint, ebook light) so no two dark bands touch | to validate |
| 2026-11-25 | Permanent residence questionnaire: merging the two Word questionnaires | one question file `assets/formulaire/form-def-rp.js`, each question asked once; Me Poughon's Express Entry questions + the detailed background questionnaire (addresses, family, offices, organizations, military, 12 background questions); no other firm's name anywhere; the « trajet » table became one optional text box under « séjours au Canada » | to validate |
| 2026-11-25 | Permanent residence: IRCC tool | none: the Express Entry profile and the PR application are filled online, so the PDF is for Me Poughon to read (no /outil page) | to validate |
| 2026-11-25 | Permanent residence: periods | jobs and diplomas' dates to the day (her questionnaire), addresses, stays, offices, organizations and military to the month | to validate |
| 2026-11-21 | What `tools/check.sh` checks | a rebuild with `tools/build.py` that must change no file (stale committed pages fail the push) | to validate |
| 2026-11-23 | Intake form: address the clients email the PDF to | `contact@vpavocat.com` (the site's `EMAIL`), shown on the end screen and in the mailto | validated by the owner 2026-11-23 |
| 2026-11-23 | Intake form: fonts in the PDF | Noto Sans (covers Latin, Greek, Cyrillic); other scripts (Arabic, Chinese…) print as `?` | to validate |
| 2026-11-23 | Intake form: answers as data in the PDF | `reponses.json` attached + a paperclip and a printed line on page 1 (icon shows in Acrobat, not in Preview or Chrome) | to validate |
| 2026-11-23 | Intake form: privacy | page-only CSP `connect-src 'none'; form-action 'none'`, noindex, `robots.txt` Disallow, no analytics on the page | to validate |
| 2026-11-23 | IMM 5710: who fills it | the client answers the questionnaire; Me Poughon drops the PDF on private `/outil/imm5710/`, which fills IRCC's form in her browser (owner's choice) | validated by the owner |
| 2026-11-23 | IMM 5710: IUC and EIMT number | typed by Me Poughon on `/outil/imm5710/`, not asked to the client (owner) | validated by the owner |
| 2026-11-23 | IMM 5710: IRCC lists on the English questionnaire | French labels (owner declined downloading the English form); questions translated by Claude | validated by the owner |
| 2026-11-24 | Francophone Mobility: IMM 5707 with the IMM 5710 | one questionnaire (`/formulaire/mobilite-francophone/`, French only); `/outil/mobilite-francophone/` (was `/outil/imm5710/`) fills both forms from one dropped PDF (owner) | validated by the owner |
| 2026-11-24 | IMM 5707: blocks Acrobat shows or hides | the fill also writes Acrobat's form state (spouse hidden without spouse, « mariage en personne » when married, children hidden or extra rows) | to validate in Acrobat |
| 2026-11-24 | IMM 5707: deceased relative, signatures | « Décédé(e), ville, pays, date » in « Adresse actuelle » and « Non » for accompanying (IRCC's instructions); signatures and dates left for the client | to validate |
| 2026-11-24 | IMM 5710 = applicant already in Canada | question 7 asks only the status in Canada (IRCC locks the country to Canada and erases a citizen/PR status given with dates); the mailing address is in Canada (country locked too) | found in testing, owner confirmed the in-Canada rule |
| 2026-11-24 | Questionnaire: where the client is | first question « Où vous trouvez-vous actuellement? »: in Canada, country shown locked to Canada and a Canadian mailing address; outside, the client gives country, status and dates, and where they apply from (owner) | validated by the owner |
| 2026-11-24 | Questionnaire wording | no IRCC form name or number shown to the client (owner) | validated by the owner |
| 2026-11-24 | Which IRCC form | client in Canada = IMM 5710, outside Canada = IMM 1295 (owner); IMM 5707 set aside for now (owner): PDF and map kept in the repo, not on the site | validated by the owner |
| 2026-11-24 | Job offer number (LMIA exemption, e.g. Francophone Mobility) | typed with its letter: A + 7 digits, as IRCC's validator requires for permit type ELMO on both forms; an LMIA number stays digits 6000000-99999999 | found in IRCC's template |
| 2026-11-24 | Phone numbers in the IRCC forms | always IRCC's « Autre » layout (country code + number, code 1 for Canada/US): the « Canada/États-Unis » boxes only appear after a click in Acrobat, and IRCC's check rejects that box ticked while they are hidden | « Valider » passes (2026-11-24) |
| 2026-11-24 | Characters in the IRCC forms | every answer cleaned to IRCC's accepted characters (’ → ', « » → ", – → -, ñ → n…); the tool lists each change | found with « Valider » |
| 2026-11-23 | IMM 5710: how the PDF is filled | incremental update (IRCC's bytes kept, XFA datasets re-encrypted with the form's key): certification and Reader rights stay valid | to validate |

## 2026-12-08 · Audit Éclair Étudiant retiré du site (propriétaire : « ça perd les gens »)
- Retiré : la carte « Je veux étudier au Canada » de l'accueil, le bloc et la pastille sur Services, la note sur la page Audit Éclair Travailleur, la ligne sur Contact et l'offre dans les données structurées (SEO). Description SEO de Services : « Audit Éclair Travailleur, … ».
- CGV : mentions retirées aussi (accord de la propriétaire, 2026-12-08), date de mise à jour au 8 décembre 2026. ManyChat et systeme.io : à faire dans son Chrome (voir FOLLOW-UP).
