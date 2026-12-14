---
title: Sponsors command
---

Query users and their sponsorship benefits:

```bash
# List all users with Insiders access.
insiders sponsors list --insiders

# List all users with voting power.
insiders sponsors list --voters

# List all users affected by a GitHub sponsorship.
insiders sponsors list --sponsor some-github-account

# List all users affected by a Polar sponsorship.
insiders sponsors list --sponsor some-polar-account@polar

# Show a user's benefits, linked sponsorships, and fellow beneficiaries.
insiders sponsors show some-github-user
```

The commands use the tokens and beneficiary mappings from the `[sponsors]` configuration section.
They also accept the corresponding command options.
Use `--public` to query only public sponsorships.

Voting power equals the total amount of all sponsorships linked to a user.
Insiders access requires an access grant and a total amount that meets `sponsors.minimum-amount`.
Users in `sponsors.include-users` always get access, unless they also appear in `sponsors.exclude-users`.
Access overrides do not change voting power.

Combine `--insiders`, `--voters`, and `--sponsor` to narrow the results.
A sponsorship filter preserves each user's full voting power and access from other sponsorships.
Add `--sponsorships` to display matching sponsorships and all their beneficiaries.

```python exec="1"
--8<-- "scripts/gen_cli_ref.py"

print(render_cli("sponsors"))
```
