# Stack: infrastructure

Load this file when the work is containers, clusters, cloud accounts, pipelines or deploy. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `docker` when images or Compose files are in scope.
- `kubernetes` when cluster manifests are in scope.
- `github-actions` when continuous integration (CI) or continuous delivery (CD) workflows are in scope.
- `aws-cloud`, `gcp-cloud` or `azure-cloud` for the cloud provider named in `env.md`. Load every provider the project uses.
- `cloud-security` for least privilege, secrets, network isolation, encryption and logging.

## Checks this stack requires

- **Infrastructure-as-code dry-run or plan verification.** Run the project's plan command. Record the real output. Do not apply to production from a plan.
- **Least-privilege identity and access management (IAM).** Each role can do only the actions the change needs.
- **Network and secret isolation.** Secrets stay in the project's secret store. They do not appear in files, logs or the ledger.
- **Repeatable CI/CD pipelines.** The workflow runs from a clean checkout with pinned actions and recorded commands.
- **Health checks.** The deployed artifact reports ready only when it can serve.
- **Zero-downtime deploy.** Use the project's rolling or equivalent strategy when the specification requires it.
- **Tested rollback procedures.** Write the exact undo steps and run them in a non-production environment when that environment exists.

Never deploy to production without the owner's explicit approval.

## Legend

- **CD:** continuous delivery, automated steps that take a verified change toward an environment.
- **CI:** continuous integration, automated checks that run when code changes.
- **IAM:** identity and access management, the rules for who can do what in a cloud account.
