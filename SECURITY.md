# Security Policy

## No secrets in this repository

This repository was secret-scanned before publishing. It contains no
passwords, API keys, access tokens, OAuth credentials, cookies or private
keys.

**Add your own credentials.** To run any part of this system you must
create and supply your own credentials (see [SETUP.md](SETUP.md)). Never
ask anyone to share their credentials with you, and never share yours.

## Rules for contributors

- Never commit `client_secret.json`, `token*.json`, `.env` files, API
  keys, passwords, cookies or private keys. `.gitignore` blocks the known
  file names, but you are still responsible for checking your diff.
- Run a secret scan on your changes before pushing.
- If you accidentally commit a secret, revoke/rotate it immediately —
  deleting the file in a later commit is not enough.
- Large media files do not belong in this repository.

## Reporting

If you find a credential or personal data in this repository, please open
an issue without quoting the secret value, so it can be revoked and
removed.
