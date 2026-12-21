# Data policy templates

Use these templates when `playbooks/data-governance/data-governance.md` writes Policy as Code, time-bound waivers, or a policy runner result. Copy the blank template, then fill it from the owner's real contracts, `env.md`, and the catalog. Every filled-in block below is **example data**. It is not a real project, a real person, a real email address, or a measured result.

Policy files live in Git. The default paths are `policies/data-governance.yaml` and `policies/waivers.yaml`. Record the actual paths and the policy engine in `env.md`. Do not hardcode them in the runner. If the department already uses Open Policy Agent (OPA, a standard policy engine), keep the same fields in Rego and record that choice in `env.md`.

## 1. Policy file (`policies/data-governance.yaml`)

Each rule carries `policy_id`, title, scope, severity (`hard-block` or `warn`), a machine-checkable condition, remediation guidance, and an owner or steward role.

### Blank template

```yaml
policy_set: data-governance
version: <policy file version>
rules:
  - policy_id: GOV-XXX
    title: <short title>
    scope:
      environments: [<dev | test | staging | production>]
      data_classifications: [<Public | Internal | Confidential | Restricted>]
    severity: <hard-block | warn>
    condition: <machine-checkable condition>
    remediation: <what the steward or engineer must do>
    owner_role: <data steward | policy owner | engineering owner>
```

### Filled-in example (example data only)

This example uses the four baseline starter rules. It is example data only.

```yaml
policy_set: data-governance
version: "1.0"
rules:
  - policy_id: GOV-001
    title: Mandatory contract and catalog tags
    scope:
      environments: [dev, test, staging, production]
      data_classifications: [Public, Internal, Confidential, Restricted]
    severity: hard-block
    condition: asset.tags contains data_classification, data_steward_name, data_steward_email, sla, and contract_version
    remediation: Add the missing tags on the contract and catalog record, then rerun the policy runner.
    owner_role: data steward
  - policy_id: GOV-002
    title: Masking and masked fixtures for Confidential and Restricted data
    scope:
      environments: [dev, test, staging, production]
      data_classifications: [Confidential, Restricted]
    severity: hard-block
    condition: asset.masking_or_encryption is enabled and asset.test_fixtures are masked
    remediation: Enable masking or encryption, replace raw test rows with masked fixtures, and rerun the policy runner.
    owner_role: engineering owner
  - policy_id: GOV-003
    title: Maker-Checker separation before certified status
    scope:
      environments: [staging, production]
      data_classifications: [Public, Internal, Confidential, Restricted]
    severity: hard-block
    condition: asset.certification_status != certified or asset.maker != asset.checker
    remediation: Name an independent Checker, complete the Maker-Checker gate, and only then set certified.
    owner_role: policy owner
  - policy_id: GOV-004
    title: Declared retention period for personal data
    scope:
      environments: [dev, test, staging, production]
      data_classifications: [Internal, Confidential, Restricted]
    severity: hard-block
    condition: asset.contains_personal_data is false or asset.retention_period is declared
    remediation: Declare the retention period on the contract, then rerun the policy runner.
    owner_role: data steward
```

## 2. Waiver file (`policies/waivers.yaml`)

Never disable or suppress a policy rule. Record a temporary exception here. The Checker approver is never the Maker. `expires_at` is mandatory. After that date, the runner fails automatically again if the rule is still violated.

### Blank template

```yaml
waivers:
  - waiver_id: WVR-XXX
    policy_id: GOV-XXX
    asset: <catalog asset name>
    reason: <why the exception is needed>
    accepted_risk: <risk the owner accepts until expires_at>
    checker_approver_role: <independent Checker or data steward>
    maker_role: <Maker who requested the waiver>
    expires_at: YYYY-MM-DD
```

### Filled-in example (example data only)

This example is a time-bound exception for one asset. The names and dates are example data only.

```yaml
waivers:
  - waiver_id: WVR-001
    policy_id: GOV-001
    asset: examplecorp.sales.orders_daily
    reason: The catalog migration has not yet copied the sla tag for this one asset.
    accepted_risk: Freshness alerts for this asset stay manual until the tag is copied.
    checker_approver_role: independent data steward
    maker_role: pipeline author
    expires_at: 2027-01-15
```

## 3. Policy runner JSON output contract

The runner emits human-readable text and this JavaScript Object Notation (JSON) shape. Command-line tools, Large Language Model (LLM) agents, continuous integration (CI), the governance dashboard, and the User Interface (UI) all read the same contract. Counts in the examples are example data only. A real run must copy counts from the runner output and must not invent them.

### Blank template: normal run

```json
{
  "mode": "operate",
  "dry_run": false,
  "policy_file": "policies/data-governance.yaml",
  "waiver_file": "policies/waivers.yaml",
  "exit_code": 0,
  "summary": {
    "assets_scanned": 0,
    "passed": 0,
    "hard_block": 0,
    "warn": 0,
    "waived": 0
  },
  "findings": [
    {
      "policy_id": "GOV-XXX",
      "severity": "hard-block",
      "asset": "<catalog asset name>",
      "status": "fail",
      "message": "<what failed>",
      "remediation": "<what to do>",
      "waiver_id": null
    }
  ]
}
```

### Filled-in example: normal run (example data only)

```json
{
  "mode": "operate",
  "dry_run": false,
  "policy_file": "policies/data-governance.yaml",
  "waiver_file": "policies/waivers.yaml",
  "exit_code": 1,
  "summary": {
    "assets_scanned": 3,
    "passed": 1,
    "hard_block": 1,
    "warn": 0,
    "waived": 1
  },
  "findings": [
    {
      "policy_id": "GOV-001",
      "severity": "hard-block",
      "asset": "examplecorp.sales.orders_daily",
      "status": "waived",
      "message": "Missing sla tag. Waiver WVR-001 is still in date.",
      "remediation": "Copy the sla tag before 2027-01-15.",
      "waiver_id": "WVR-001"
    },
    {
      "policy_id": "GOV-002",
      "severity": "hard-block",
      "asset": "examplecorp.hr.employees",
      "status": "fail",
      "message": "Restricted asset is missing masked test fixtures.",
      "remediation": "Replace raw test rows with masked fixtures, then rerun.",
      "waiver_id": null
    }
  ]
}
```

A `hard-block` finding with no unexpired waiver sets `exit_code` to a non-zero value. A `warn` finding is listed and does not by itself change a passing exit code.

### Blank template: `--dry-run` impact preview

The UI, a steward, or a policy owner uses this preview before a rule or waiver is published. `--dry-run` does not change catalog status and does not certify an asset.

```json
{
  "mode": "operate",
  "dry_run": true,
  "policy_file": "policies/data-governance.yaml",
  "waiver_file": "policies/waivers.yaml",
  "exit_code": 0,
  "impact_preview": {
    "passes_on_assets": 0,
    "flags_assets_today": 0,
    "plain_english": "passes on X assets, flags Y assets today"
  },
  "findings": []
}
```

### Filled-in example: `--dry-run` impact preview (example data only)

```json
{
  "mode": "operate",
  "dry_run": true,
  "policy_file": "policies/data-governance.yaml",
  "waiver_file": "policies/waivers.yaml",
  "exit_code": 0,
  "impact_preview": {
    "passes_on_assets": 12,
    "flags_assets_today": 2,
    "plain_english": "passes on 12 assets, flags 2 assets today"
  },
  "findings": [
    {
      "policy_id": "GOV-004",
      "severity": "hard-block",
      "asset": "examplecorp.crm.contacts",
      "status": "would_fail",
      "message": "Personal data has no declared retention period.",
      "remediation": "Declare the retention period on the contract.",
      "waiver_id": null
    }
  ]
}
```

The dry-run exit code stays `0` so a preview can show impact without failing a pull request. Publishing still requires the normal run, the Maker-Checker gate, and a non-zero exit code on a remaining `hard-block` violation.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same runner a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **OPA:** Open Policy Agent, a standard policy engine.
- **Rego:** the policy language used by Open Policy Agent.
- **UI:** User Interface, the screens a person uses to author or approve a policy.
- **YAML:** a human-readable text format for configuration files.
