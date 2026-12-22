<p align="center">
  <img src="assets/atlas/plate-00-hero.png" alt="Justin Mafie — technical founder, software & AI systems architect. I build the evidence layer for AI agents." width="100%"/>
</p>

<p align="center">
  <img src="assets/atlas/plate-01-wedge.png" alt="Keelway — every agent run leaves one signed, verifiable bundle" width="100%"/>
</p>

## the wedge — [`keelway-verify`](https://github.com/creova-gif/keelway/tree/feat/keelway-verify/pkgs/keelway-evidence)

Every agent run leaves one file: a signed bundle proving each tool call, each policy decision, what was approved — and what passed.

```bash
# install from the branch (PyPI publish pending)
pip install "git+https://github.com/creova-gif/keelway.git@feat/keelway-verify#subdirectory=pkgs/keelway-evidence"

keelway-verify keygen -o org.pem
keelway-verify record --from claude session.jsonl --key org.pem -o run.kev.json
keelway-verify check run.kev.json --key org.pem.pub
```

Or gate a pull request:

```yaml
- uses: creova-gif/keelway@feat/keelway-verify
```

**Status:** v0.1.0 · 55 tests green · the evidence gate [runs on its own PR](https://github.com/creova-gif/keelway/pull/459/checks) · Apache-2.0

## one thesis, two instruments

<p align="center">
  <img src="assets/atlas/plate-02-thesis.png" alt="One thesis, two instruments — every claim cited to a file, every run signed to a proof" width="100%"/>
</p>

| instrument | proves | status |
|:---|:---|:---|
| [`keelway-verify`](https://github.com/creova-gif/keelway/tree/feat/keelway-verify/pkgs/keelway-evidence) | what the agent ran — signed evidence of every tool call | `v0.1.0` · gate live on own PRs |
| [`attestline`](https://github.com/creova-gif/attestline) | what the spec claims — every assertion resolves to `file:line` or is flagged fabricated | `v0.7.0` · CLI + MCP + GitHub Action |

## field surveys, not a product line

<p align="center">
  <img src="assets/atlas/plate-03-surveys.png" alt="Field surveys — each repo a dated observation in one question: how do you prove software did what it claims?" width="100%"/>
</p>

65 repositories on record. A sample of the survey log:

| survey | domain | observation |
|:---|:---|:---|
| [`schemabridge`](https://github.com/creova-gif/schemabridge) | CI gate | schema diffs classified SAFE / WARNING / BREAKING before merge |
| [`redteam-ai`](https://github.com/creova-gif/redteam-ai) | adversarial | planted canaries test whether agents breach — verifiably |
| [`veritas-id`](https://github.com/creova-gif/veritas-id) | provenance | C2PA content identity and deepfake detection |
| [`edgegate`](https://github.com/creova-gif/edgegate) | rust | a zero-secret L7 boundary for agent tools and sandboxes |
| [`flashstore`](https://github.com/creova-gif/flashstore) | rust | crash-safe embedded LSM storage engine |
| [`chronos-sched`](https://github.com/creova-gif/chronos-sched) | go | deterministic distributed scheduler with a flight recorder |
| [`daktari-agent`](https://github.com/creova-gif/daktari-agent) | field | WHO IMCI triage rules delivered over 2G USSD/SMS |
| [`swahili-code`](https://github.com/creova-gif/swahili-code) | language | a Kiswahili-first programming language and toolchain |
| [`littleminds`](https://github.com/creova-gif/littleminds) | studio | creative coding and spatial learning, ages 5–19 |

## how to read this atlas

<p align="center">
  <img src="assets/atlas/plate-04-legend.png" alt="Legend — instrument, survey, verified, planned" width="100%"/>
</p>

| mark | means |
|:---|:---|
| `INSTRUMENT` | a shipping wedge — maintained, gated on its own pull requests |
| `SURVEY` | a field observation — dated and labeled; exploratory, not a claim to market |
| `VERIFIED` | reproducible — the command and its output are on the tin |
| `PLANNED` | a scaffold — spec in progress; no claim made |

> The house rule: nothing on this profile claims what can't be checked.
> Simulations are labeled simulations. Planned means planned.

<p align="center">
  <img src="assets/atlas/plate-05-postmark.png" alt="Postmark — check the work, then decide" width="100%"/>
</p>

<p align="center"><sub>
PRs that arrive with evidence attached get read first.
</sub></p>
