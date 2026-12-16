# Loopback verified playbooks (seeded demo data)

Seeded demo playbooks for ContextCon. Not real customers. Stored in the
Loopback Meko datapack as shared knowledge; applicability conditions must
be checked before reuse.

## PB-SSO — Clear stale IdP session + rotate SAML cert
- State: Verified (2 successful outcomes in scope), confidence 92%
- Source case: C-0971
- Scope: Acme Cloud 4.x, SAML IdP (not OIDC)
- Symptoms: SSO login loops back to sign-in (redirect loop, not invalid password)
- Also described as: federated sign-in cycling, identity provider bounce,
  session not sticking after authentication, users returned to the login
  page, single sign-on never completing, IdP handoff repeating
- Plain customer words: cannot get into the app, kicked back to the
  start screen, sent back to sign-in after company login, prove identity
  then forgotten, dashboard never opens, access granted then lost,
  corporate portal login restarting, staff locked out after authenticating
- Applicability: product matches Acme Cloud; version in 4.x; error is a
  redirect loop; IdP is SAML
- Steps: confirm IdP clock skew under 2 minutes; clear the stale IdP
  session for the workspace; rotate the SAML signing certificate; ask the
  user to sign in in a private window
- History: v3 re-verified after cert rotation; v2 scope narrowed to 4.x;
  v1 promoted from C-0971

## PB-EXPORT — Chunked export with signed download link
- State: Verified (3 successful outcomes in scope), confidence 88%
- Source case: C-0910
- Scope: Acme Reports 2.x
- Symptoms: CSV export times out over 50k rows
- Also described as: large report generation stalling, bulk download
  pending, spreadsheet file never ready, data extract hanging on big
  tables, report preparation stuck, download of many records failing
- Plain customer words: file never becomes ready, download stalls or
  takes forever, big spreadsheet cooking for hours, pulling months of
  records into one file, saving the full customer list to a file,
  monthly data pull never downloadable, extracting transactions stalls
- Applicability: rows over 50k; version in 2.x; no PII columns selected
- Steps: split export into 10k-row chunks; generate signed link with 24h
  expiry; notify requester when ready
- History: v2 signed-link expiry added; v1 promoted from C-0910

## PB-WEBHOOK — Idempotency key on invoice webhook (STALE)
- State: Stale / retired for Acme Billing 1.9, confidence 35%
- Source case: C-0802
- Scope: Acme Billing 1.7 only — do not apply to 1.9 until re-verified
- Symptoms: webhook retries duplicate invoices
- Also described as: billing events delivered more than once, payment
  notifications replayed, duplicate charges from retried callbacks,
  invoice created twice by the same event, handler not deduplicating
- Plain customer words: charged twice, billed again for the same order,
  two bills from one payment, duplicate charge records, same purchase
  showing as two charges, payment notice repeated making copies
- Steps: do not apply until re-verified for 1.9
