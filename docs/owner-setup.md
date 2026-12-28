# Owner setup

These five steps need a person, once. Afterwards the project runs by itself. `make launch-check` says which steps
remain, and it only reads.

The GitHub commands follow GitHub's documentation, but have not been run against a real repository yet. You need the
`gh` command, signed in as an administrator of the repository.

## 1. Permission

Ubiquiti's [terms of service](https://www.ui.com/legal/termsofservice/) restrict redistributing or adapting its
"Content" without written permission. It is unclear whether that covers the API contracts and code generated from
them. This is a legal question that this project cannot answer. Ask Ubiquiti, and consider asking a lawyer.

Questions to send:

1. May we store unmodified copies of the OpenAPI documents from `developer.ui.com` in a public repository?
2. May we publish client libraries, generated from those documents, on GitHub, PyPI, npm, crates.io and the Go module
   proxy? They contain operation paths, type and field names, and version numbers.
3. May those libraries be under the MIT license? If not, which terms apply to the generated parts?
4. May the libraries include your descriptions and examples? They currently do not.
5. May we use "UniFi" in package names and descriptions, together with a statement that the project is independent?
6. May an automated job read the API index and the contracts twice a day? Is there a preferred address or limit?

Until you have an answer:

- `config/release.toml` says `redistribution = "undecided"`, and every public release is refused.
- `.gitignore` keeps contracts and generated code out of commits. The lock files hold only hashes and addresses.
- `patches/`, the documentation and the tests name some individual endpoints. Decide if that is acceptable
  before you make the repository public.

When you may publish:

1. Set `redistribution = "granted"`, and write down who allowed it, when and where in `docs/decisions/`.
2. Remove the block about official contracts from `.gitignore`.
3. Run `make bootstrap`, then commit `specs/` and `sdks/`.
4. Correct the license section in `README.md`.

## 2. Names

The repository and all packages are called `unifi-unofficial-sdk`. The name was free on PyPI, npm and crates.io on
27 December 2026. Only an upload reserves it, so run `make launch-check` again before the first release.

Ubiquiti's [terms of service](https://www.ui.com/legal/termsofservice/) do not allow using its trademarks without written
consent, and "unofficial" does not change that. Question 5 above asks for it. After the first release, a new name means a
new package for every user.

To change the name, edit `config/packages.toml` and the install commands in `README.md`. `make test-tools` fails if they
differ. The Go name is the repository address without `https://`, followed by `/sdks/go`. The names that users import are
in the sources.

## 3. Accounts and GitHub settings

**Registries.** Create accounts on PyPI, npm and crates.io, with two-factor authentication.

**Repository.** Create it with `main` as the default branch, and push. It has to be public: the jobs without credentials
read it anonymously, and npm records the build origin only for public repositories.

```sh
export REPO=guidoiaquinti/unifi-unofficial-sdk
gh repo edit "$REPO" --enable-auto-merge --delete-branch-on-merge
```

**Environments.** Both are limited to `main`. Do not add reviewers, because every run would wait for them.

```sh
for name in automation release; do
  echo '{"deployment_branch_policy": {"protected_branches": false, "custom_branch_policies": true}}' |
    gh api --method PUT "repos/$REPO/environments/$name" --input -
  gh api --method POST "repos/$REPO/environments/$name/deployment-branch-policies" -f name=main -f type=branch
done
```

**GitHub App.** When a workflow opens a pull request with GitHub's own token, a person has to
[approve its CI run](https://docs.github.com/en/actions/concepts/security/github_token). A merge with that token does
not start the Release workflow either. With an app, both happen without a person. The app only handles the update pull
requests and their issues, and has no part in publishing.

1. Create a [GitHub App](https://github.com/settings/apps/new). Turn the webhook off. Give it read and write access to
   Contents, Issues and Pull requests, and nothing else.
2. Install it on this repository only.
3. Generate a private key, and store both values:

```sh
gh variable set AUTOMATION_APP_CLIENT_ID --repo "$REPO" --body <client ID>
gh secret set AUTOMATION_APP_PRIVATE_KEY --repo "$REPO" --env automation < <key file>.pem
```

Then delete the key file.

**Rules.** These require the check `required` on `main`, and stop release tags from being changed or deleted.

```sh
for file in .github/rulesets/*.json; do gh api --method POST "repos/$REPO/rulesets" --input "$file"; done
```

Open Settings > Rules afterwards, and check that each rule matches the branch or tags that it names.

**Outside monitor (recommended).** GitHub cannot tell you that it stopped all schedules. Create a check at any service
that alerts when a request stays away for two days, and save its address:
`gh variable set HEARTBEAT_URL --repo "$REPO" --body <address>`.

Run `make launch-check` again. Step 3 should be complete.

## 4. First release

The workflow publishes only with OIDC, so GitHub never holds a registry token. npm and crates.io accept that only for a
package that exists. You therefore upload an empty version `0.0.0` to both once, from your own computer. It stays
publicly visible, and every real release comes from the workflow.

Do this step in one sitting, because an npm trusted publisher expires if it does not publish within 2 days.

1. **Placeholders.** `make placeholders` writes both packages. Look at them, then upload them:

   ```sh
   make placeholders
   (cd build/placeholders/typescript && npm login && npm publish --access public)
   (cd build/placeholders/rust && cargo login && cargo publish)
   cargo logout
   ```

   `cargo login` asks for a token. Create it on crates.io with only the `publish-new` scope and the shortest lifetime,
   limited to the crate name. Revoke it there after the upload.
2. **Trusted publishers.** Each one names this repository, the workflow `release.yml` and the environment `release`.

   - **npm:** `npm trust github <npm package> --file release.yml --repo "$REPO" --env release --allow-publish`
   - **crates.io:** open the crate's Settings > Trusted Publishing.
   - **PyPI:** under your account's Publishing page, add a pending publisher with the package name. PyPI needs no
     placeholder.
3. **Publish.** This works while the publishing switch is off, because you start it yourself.

   ```sh
   gh workflow run release.yml --repo "$REPO" -f first_release=true
   ```

   If a registry fails, fix the cause and run the same command again. It uploads only what is missing.
4. **Refuse tokens.** When the release is complete, choose "Require two-factor authentication and disallow tokens" in the
   npm package settings, and turn on trusted-publishing-only mode in the crate's settings.

## 5. Turn it on

```sh
gh variable set AUTO_MERGE --repo "$REPO" --body on
```

Wait until one update was merged. While publishing is off, the Release workflow still builds and tests everything, and
shows its plan in the run summary. When a plan looks right to you:

```sh
gh variable set PUBLISH --repo "$REPO" --body on
```

From now on, an issue with the label `automation` is the only thing that needs you. See the [runbook](runbook.md).
