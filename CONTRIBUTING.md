# Contributing Guide

Thank you for helping us improve our work. This guide applies to every Makerindo Prima Solusi repository that does not have its own.

## Before you start

- Search the existing issues to see whether someone has already raised the topic.
- Open an issue before you begin a large change, so we can agree on the approach first.
- Report vulnerabilities privately, as described in the [security policy](https://github.com/makerindo-repository/.github/blob/main/SECURITY.md).

## Workflow

1. Create a branch from the default branch.
2. Make one focused change per branch.
3. Test the change locally.
4. Open a pull request and complete the template.
5. Respond to the review, then wait for a maintainer to merge.

Name branches after the type of change:

| Branch | Purpose |
|:--|:--|
| `feat/<name>` | New functionality |
| `fix/<name>` | Bug fix |
| `refactor/<name>` | Code change that does not alter behavior |
| `docs/<name>` | Documentation |

## Commit messages

We follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). Write the summary in the imperative mood and keep it short.

```text
feat(iot): validate the checksum of gateway payloads
fix(auth): prevent a race condition in the token store
docs(readme): correct the installation steps
```

Please [sign your commits](https://docs.github.com/en/authentication/managing-commit-signature-verification) so that others can verify the author.

## Code quality

- Follow the style and structure already used in the repository.
- Choose clear names, and add a comment only when the code cannot explain itself.
- Run the linter and the tests before you open a pull request.
- Update the documentation when behavior changes.
- Never commit passwords, API keys, client data, or `.env` files.

## Organization profile

The profile page is generated from data in the [`.github`](https://github.com/makerindo-repository/.github) repository. To change it, edit `source/data/company.json` and run `./update.sh`. The script requires Python 3, ImageMagick, and an authenticated GitHub CLI. Do not edit `README.md` or `assets/` by hand, because the script overwrites both.

Client logos in that repository belong to their respective owners and are not covered by its MIT License.

## Conduct

Everyone who takes part is expected to follow our [Code of Conduct](https://github.com/makerindo-repository/.github/blob/main/CODE_OF_CONDUCT.md).
