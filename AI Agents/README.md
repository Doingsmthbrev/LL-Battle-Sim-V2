# AI Agent Training Data

Each AI agent owns its own **Training Sessions** folder in its saved profile. The browser app stores runtime data in that agent's profile (`trainingSessions`, `trainingLog`, and `trainingFolder` metadata); profile backups carry this data with the agent.

## Per-agent structure

```text
AI Agents/
  <agent-id>/
    profile
    Training Sessions/
      <session-id>/
        session metadata
        agent-policy.json       # actions demonstrated for the agent's selected side
        opponent-model.json     # opposing actions demonstrated by the trainer
        paired-turns.json       # both actions and their shared battle context
```

The repository documents the logical structure. Since LL Battle Sim is a static browser app, live sessions are saved to the user's agent profile in browser storage and exported through the existing backup workflow; the app does not silently commit private training data to this source repository.

## Paired turn record

Each completed turn records:
- The agent's selected side, active Loomian, HP context and chosen action.
- The opponent side's active Loomian, HP context and demonstrated action.
- Session ID, turn number and timestamp, joining both actions as one training example.

Undo removes the paired record from both the agent policy history and opponent behaviour history.
