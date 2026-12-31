# Runbook

**Owner:** [team] · **Contact:** [channel or phone] · **Hours:** [cover]

Replace the text in [brackets] as you build the service, and delete the sections marked for a project type you don't use. The template's service only has a health route, so everything else here is a starting point to confirm against what you build.

## Is it healthy?

- **Service:** `GET /health` returns `{"status": "ok"}`. This shows the service is up, not that its answers are good.
- **AI agent:** [where to see each run's outcome, latency, tool calls and cost]
- **ML:** [where to see the model version in use, the last prediction or batch, and the latest accuracy]

## Alerts

| Alert | Type | Threshold | First step |
| --- | --- | --- | --- |
| Failed requests | Any | [x% over y minutes] | Group the logs by error |
| Slow requests | Any | [p95 above x s] | Find the slow part: model, tool or data source |
| Cost | AI agent | [USD per day] | Check tokens per run and the number of runs |
| Input drift | ML | [measure and limit] | Check for a change in the source data before blaming the model |
| Accuracy drop | ML | [metric below x] | Compare with the baseline, then consider rolling back |
| Late or missing batch | ML | [x hours late] | Check the job's logs and its input data |

## Common problems

| Symptom | Type | Likely cause | What to do |
| --- | --- | --- | --- |
| The service won't start | Any | Missing or invalid setting | Read the last log lines, and compare the settings with `.env.example` |
| `MODEL is required` at startup | AI agent | `AGENT_FRAMEWORK` is set without `MODEL` | Set `MODEL` |
| Runs time out | AI agent | Slow LLM or tool | Check the provider's status, then the timeout settings |
| Runs reach the step limit | AI agent | The agent is looping | Look for repeated tool failures in the trace |
| An approved action failed | AI agent | The target system refused or timed out | Check that system first: the change may have been made |
| Predictions are all similar or clearly wrong | ML | Missing or changed input data | Compare recent inputs with the training data |
| Good in testing, poor in production | ML | Leakage, or features computed differently | Compare the features for the same case in training and serving |
| The model won't load | ML | Missing file, or different library versions | Check the model's location and the versions it was trained with |

## Roll back

- **Code:** [redeploy the previous image]
- **Prompt (AI agent):** [set `PROMPT_VERSION` to the previous version and restart]
- **LLM (AI agent):** [set `MODEL` to the previous model and restart]
- **ML model:** [how to switch to the previous version, and whether its predictions must be recomputed]

**Before restarting:** [what is lost, such as pending approvals held in memory, and how to save it]

## Retrain (ML)

1. **When:** [schedule, or the alert that triggers it]
2. **Run:** [command, dataset version, how long it takes]
3. **Check:** the new model must beat the current one on the same held-out data. [metric and minimum]
4. **Approve and release:** [who approves, how it is deployed]
5. **Record:** model version, code version, dataset version and results
