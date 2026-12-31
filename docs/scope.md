# [Project name]: scope

Date: [date] · Author: [name] · Status: [draft / agreed] · Type: [AI agent / ML / both]

Replace the text in [brackets] and delete the *guidance in italics*. Aim for three pages; technical detail belongs in [technical-design.md](technical-design.md).

This template covers three types of project. Pick one with the customer, and delete the lines marked for the others.

| Type | Choose it when | Example |
| --- | --- | --- |
| **AI agent** | The work is reading, writing or acting across systems, and the steps vary | Answer order questions and request cancellations |
| **ML** | The output is a number, label or ranking learned from past data | Predict which orders will arrive late |
| **Both** | An agent needs a prediction to decide or explain what to do | Warn customers whose orders are likely to be late |

## 1. Summary

*Write this last. A sponsor should be able to decide from this section alone.*

- **Problem:** [who is affected, and by what]
- **Impact:** [what it costs today in time, money or errors]
- **Proposal:** [what we will build, in one sentence]
- **Decision needed:** [what, from whom, by when]

## 2. Current workflow

*Describe what happens today, step by step, from watching or interviewing the people who do it.*

1. [Step, who does it, how long it takes]
2. [Step]
3. [Step]

**Baseline:** [volume per month, median time, error rate, and where each number came from]

## 3. People and scope

- **Sponsor:** [name], owns the outcome and signs off go/no-go
- **Users:** [team], use it day to day
- **Delivery lead:** [name], owns the build
- **Data and system owners:** [names], grant access
- **Owner after handover:** [team]

**In scope:** [workflow, users, systems]

**Out of scope:** [what people might assume is included but isn't]

**Assumptions:** [what must be true for this plan to hold]

## 4. Data and security

| System | Read or write | Owner | Access status |
| --- | --- | --- | --- |
| [System] | [Read] | [Name] | [Requested, date] |
| [System] | [Write] | [Name] | [Not started] |

**Training data (ML):** [what one row represents, the outcome to predict, how many past examples have a known outcome, period covered, who confirms the labels are right]

**Constraints:** [personal data, permission to train on it, residency, retention, security review date]

## 5. Approach

*Explain it without naming tools where you can. Tool choices go in the technical design.*

- **How it works:** [input, what the system does, output]
- **Why AI:** [why rules, search or ordinary software aren't enough]
- **What the agent does (AI agent):** [questions it answers, actions it can request]
- **What the model predicts (ML):** [the prediction, when it is made, and what someone does differently because of it]
- **How they work together (both):** [for example, the agent calls the model as a read-only tool]
- **Where a person decides:** [which actions need approval, and whose]
- **Main trade-off:** [option chosen, option rejected, why]

## 6. Success metrics

*Pick one primary metric and no more than four others. Agree targets before the build starts.*

| Metric | Baseline | Target | Measured by |
| --- | --- | --- | --- |
| [Primary: business outcome] | [x] | [y] | [Source] |
| [Quality, AI agent: tasks completed correctly] | [x] | [y] | [Test set of n real cases] |
| [Quality, ML: precision, recall or forecast error] | [Current rule or human] | [y] | [Past data the model never saw] |
| [Safety] | [x] | [y] | [Audit] |
| [Cost per task or prediction] | [x] | [Ceiling] | [Tracing] |

## 7. Risks and open questions

| Risk or question | Mitigation or next step | Owner | Due |
| --- | --- | --- | --- |
| [Risk] | [Action] | [Name] | [Date] |
| [Question] | [How we'll answer it] | [Name] | [Date] |

## 8. Pilot and handover

1. **Offline:** test on past cases, with no live access. For ML, use a later period than the training data. [Dates]
2. **Shadow:** run beside the current process without acting. [Dates]
3. **Live pilot:** [n users, n weeks], with approval on risky actions. [Dates]

**Go if:** [targets met, sponsor signs off]

**Stop if:** [safety limit broken, no clear gain over the baseline]

**Handover:** [owning team, runbook, training, support contact, and for ML who approves retraining]
