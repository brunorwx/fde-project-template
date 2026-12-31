# Runbook

**Owner:** [team] · **Contact:** [channel or phone] · **Hours:** [cover]

## Is it healthy?

- `GET /health` returns `{"status": "ok"}`. It shows the service is up, not that the model works.
- Each run writes one JSON log line with `"logger": "runs"`. Its `outcome` is `ok`, `cancelled` or the name of the error.

## Alerts

| Alert | Threshold | First step |
| --- | --- | --- |
| Failed runs | [x% over y minutes] | Group log lines by `outcome` |
| Slow runs | [p95 above x s] | Compare `latency_ms` with the tool calls' latency |
| Cost | [USD per day] | Check `input_tokens` and the number of runs |

## Common problems

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| `TimeoutError` | Slow model or tool | Check the provider's status, then `RUN_TIMEOUT_S` |
| `StepLimitReached` | The agent is looping | Read the run's `tool_calls` for repeated failures |
| The service won't start | Missing key, or an MCP server is down or rejects its token | Read the last log lines; remove the server from `MCP_SERVERS` to start without it |
| Approved action is `failed` | The target system refused or timed out | Check that system first: the change may have been made |

## Roll back

- **Prompt:** set `PROMPT_VERSION` to the previous version and restart.
- **Model:** set `MODEL` to the previous model and restart.
- **Code:** [redeploy the previous image].

Restarting loses pending approvals while `ActionQueue` is in memory. List them first with `GET /v1/actions`.
