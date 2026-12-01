# Security review, api.example.com (4 findings)
1. /login has no rate limit; 1,000 attempts per minute succeed. Fix: 10 attempts per minute per IP and per account.
2. Session cookie lacks the Secure flag. Fix: set Secure on all cookies.
3. Password reset tokens never expire. Fix: expire after 30 minutes.
4. Stack traces are returned in 500 responses. Fix: generic error body, log the trace.
