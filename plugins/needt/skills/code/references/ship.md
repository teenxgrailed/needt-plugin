# Ship — merge, deploy, "is it live?" (mode of code)

"Merged", "deployed" and "live" are three claims, each with its own proof.

## Before the merge

- Checks are green **on the head commit** of the PR, not on an earlier one. Pending is not green.
- The branch is current enough: conflicts resolved, tests run on the result.
- Say the danger in one line: **can it be undone?** and **who feels it?** A dropped column, a sent
  email or a public API is one-way. One-way → the user's yes first.
- L: the rollback is written down before the merge, as a command or a click.
- Who merges is the repo's or the user's rule. No rule known → open the PR and ask once.

## The PR

Title: the change in product words. Body: why, what changed, the proof (failing check then
passing, or before/after screenshots), danger, rollback, what was not checked. Short.

## After the deploy

1. Read the merge commit's sha.
2. Read the version the live system reports: a health or version endpoint, an image tag, the
   host's deploy record. Compare the two.
3. They match → open the changed screen or call the changed endpoint once, and look at the error
   log for a few minutes.
4. They do not match yet → `merged, not live yet`, and check again later.
5. No way to read the live version → `merged; live version unverified`. Offer to add a version
   endpoint once. A page that opens proves only that some version is up.

Broken after the deploy → say so at once and propose the rollback by name ("back to `abc123`");
run it when the user has allowed production actions. First check that nothing one-way shipped with
it: old code on a migrated schema can break more, and then a forward fix is the safer way
([fix](fix.md)).
An error from the merge or deploy command → read the server's state before a second try; it may
have gone through.
