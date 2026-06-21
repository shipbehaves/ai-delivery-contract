# AI system register (template)

The register is the single source of truth for the governance spine (see
[`../docs/governance-spine.md`](../docs/governance-spine.md)). One row per AI system, created the moment the
system is proposed and kept current through its life. If it is not in the register, it does not exist.

| System ID | Name | Purpose | Risk tier | Accountable owner | Data sources | Provider/Deployer role | Deployment status | Last review | Evidence links |
|---|---|---|---|---|---|---|---|---|---|
| AIS-001 | Internal knowledge assistant | Answer staff policy questions with cited sources | Limited | Head of Operations | Policy wiki, HR handbook | Deployer | Production (canary) | 2026-05-01 | risk register, eval report, DPIA |
| AIS-002 | Demand-forecasting model | Forecast weekly demand per region | Limited | Supply-chain lead | Sales history, calendar | Provider | Production | 2026-04-15 | model card, monitoring dashboard |

## How to use

- **One row per system**, entered at the first gate (Discover & Scope) with a provisional risk tier, and kept
  current. Decommissioning is a status change, not a row deletion: the history stays.
- **Risk tier** drives the review cadence: higher-risk systems are reviewed more often, all at least annually.
- **Accountable owner** is a single named role, never a team. Two names means no owner.
- **Evidence links** point to the produceable artifacts that satisfy each control (risk register, eval report,
  model card, privacy assessment, monitoring dashboard). An empty cell is an explicit gap, not a blank.

## Columns

| Column | What goes in it |
|---|---|
| System ID | A stable identifier (e.g. AIS-001) |
| Name | A short human name for the system |
| Purpose | One line: what it does and for whom |
| Risk tier | low / limited / high, per the jurisdiction slot's classification |
| Accountable owner | The single role answerable for outcomes |
| Data sources | The data the system uses, each with its own owner |
| Provider/Deployer role | Your regulatory role; note if a modification makes a deployer a provider |
| Deployment status | proposed / build / shadow / canary / production / decommissioned |
| Last review | Date of the most recent governance review |
| Evidence links | Pointers to the evidence behind each control |
