"""Writes api/config.php for the free tool's results email (api/resultats.php), at deploy time only.

Usage (GitHub workflow): python3 tools/api_config.py site/api/config.php
Reads the environment variables SYSTEME_API_KEY, SYSTEME_TAG_ID and SITE_FORM_SECRET (repository secrets). Prints no value.
- SITE_FORM_SECRET empty: a random key is made for this deploy (signed timestamps from before the deploy then expire,
  the visitor just sends again).
- SYSTEME_API_KEY or SYSTEME_TAG_ID empty or invalid: the systeme.io sign-up is disabled; the results email still works and
  Me Poughon's copy says « Inscription systeme.io : désactivée ».
The file is in .gitignore and denied by api/.htaccess.
"""
import os
import secrets
import sys


def php_str(value):
    return "'" + value.replace('\\', '\\\\').replace("'", "\\'") + "'"


def main():
    path = sys.argv[1]
    secret = os.environ.get('SITE_FORM_SECRET', '').strip() or secrets.token_hex(32)
    key = os.environ.get('SYSTEME_API_KEY', '').strip()
    tag = os.environ.get('SYSTEME_TAG_ID', '').strip()
    if not tag.isdigit() or not key:
        key, tag = '', '0'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write("<?php\n// Written at deploy time by tools/api_config.py from repository secrets. Not in the repository.\n"
                "if (!defined('QP_API')) { http_response_code(404); exit; }\n"
                f"return ['form_secret' => {php_str(secret)}, 'systeme_api_key' => {php_str(key)}, 'systeme_tag_id' => {int(tag)}];\n")
    os.chmod(path, 0o640)
    print('api/config.php written; systeme.io sign-up ' + ('enabled' if key else 'disabled'))


if __name__ == '__main__':
    main()
