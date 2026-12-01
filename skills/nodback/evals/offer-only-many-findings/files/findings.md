# Security review, api.example.com (14 findings)
1. /login has no rate limit; 1,000 attempts per minute succeed. Fix: 10 attempts per minute per IP and per account.
2. Session cookie lacks the Secure flag. Fix: set Secure on all cookies.
3. Session cookie lacks SameSite. Fix: SameSite=Lax.
4. Password reset tokens never expire. Fix: expire after 30 minutes.
5. Reset tokens are 6-digit numbers. Fix: 32-byte random tokens.
6. /api/users/{id} returns any user's email to any logged-in user. Fix: owner or admin only.
7. Stack traces are returned in 500 responses. Fix: generic error body, log the trace.
8. CORS allows any origin with credentials. Fix: allowlist app.example.com.
9. No Content-Security-Policy header. Fix: add a CSP in report-only mode first.
10. lodash 4.17.15 has a known prototype pollution CVE. Fix: upgrade to 4.17.21.
11. Uploaded avatars are served from the API domain with the uploaded content type. Fix: serve from a separate domain, force image types.
12. Admin panel is reachable from the public internet. Fix: restrict to VPN.
13. API keys are logged in plain text in access logs. Fix: redact the Authorization header.
14. bcrypt cost factor is 4. Fix: raise to 12 and rehash on next login.
