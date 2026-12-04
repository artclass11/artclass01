# Security policy

Report vulnerabilities through
[GitHub's private vulnerability reporting](https://github.com/artclass11/artclass01/security/advisories/new)
when available. Do not disclose exploit details or personal data in public
issues. If private reporting is unavailable, contact the owner through GitHub
without including sensitive exploit payloads.

## Rules

- No credentials in source control.
- Minimum permissions for every integration.
- Regularly reviewed dependencies and workflow changes.
- Signed or immutable releases for production.
- Dependency and secret scanning before production use.
- A kill switch and bounded retries for every external action.

This prototype has no external writes, authentication, or persistent server
storage. It is not a production security certification.
