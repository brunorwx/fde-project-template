# [Project name]: scope

Date: [date] · Author: [name] · Status: [draft / agreed]

Replace the text in [brackets] and delete the *guidance in italics*. Aim for three pages; technical detail belongs in [technical-design.md](technical-design.md).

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

**Constraints:** [personal data, residency, retention, security review date]

## 5. Approach

*Explain it without naming tools where you can. Tool choices go in the technical design.*

- **How it works:** [input, what the system does, output]
- **Why AI:** [why rules, search or ordinary software aren't enough]
- **Where a person decides:** [which actions need approval, and whose]
- **Main trade-off:** [option chosen, option rejected, why]

## 6. Success metrics

*Pick one primary metric and no more than four others. Agree targets before the build starts.*

| Metric | Baseline | Target | Measured by |
| --- | --- | --- | --- |
| [Primary: business outcome] | [x] | [y] | [Source] |
| [Quality] | [x] | [y] | [Test set of n real cases] |
| [Safety] | [x] | [y] | [Audit] |
| [Cost per task] | [x] | [Ceiling] | [Tracing] |

## 7. Risks and open questions

| Risk or question | Mitigation or next step | Owner | Due |
| --- | --- | --- | --- |
| [Risk] | [Action] | [Name] | [Date] |
| [Question] | [How we'll answer it] | [Name] | [Date] |

## 8. Pilot and handover

1. **Offline:** test on past cases, with no live access. [Dates]
2. **Shadow:** run beside the current process without acting. [Dates]
3. **Live pilot:** [n users, n weeks], with approval on risky actions. [Dates]

**Go if:** [targets met, sponsor signs off]

**Stop if:** [safety limit broken, no clear gain over the baseline]

**Handover:** [owning team, runbook, training, support contact]
