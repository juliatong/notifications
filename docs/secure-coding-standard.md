# Secure coding standard

Applies to every service in the payments estate. Changes that don't meet it are sent back at review.

## Input
- Treat every request parameter, header, body and uploaded file as untrusted.
- Database access uses bound parameters. Never build a query string from request data.
- Parsers for structured formats (XML, YAML, JSON, archives) run with their safe configuration. Turn off features the service doesn't need.

## Dependencies and runtimes
- Every dependency is pinned to an exact version.
- Known security issues in a dependency are fixed within the agreed window: critical 7 days, high 30 days, medium 90 days.
- Services run on a supported language runtime and base image. Runtimes past end of life are upgraded before their next release.
- A dependency that is only used in tests must be scoped to tests.

## Changes
- Every security fix comes with a test that fails before the fix and passes after it.
- Keep each change to one concern, so it can be reviewed and rolled back on its own.
- Every change carries a change record: what changed, why, the evidence it works, and how to roll it back.
