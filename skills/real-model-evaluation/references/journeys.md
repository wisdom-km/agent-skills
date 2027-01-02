# Multi-turn and agentic evaluation

- Define for each journey the start state, user turns, expected end state, forbidden changes, and turn or cost limit.
- Grade the end state and side effects, not an exact action sequence, unless the sequence matters.
- Vary irrelevant details such as order, names, and phrasing to see whether behavior follows the meaning.
- Simulated users need fixed personas and goals; review a sample of their transcripts.
- If the harness confirms actions on the user's behalf, it may confirm only when action, target, and values match the expectation. Log the mismatch otherwise.
- When an early step fails, mark dependent steps blocked and test them separately from a prepared state.
- Record per turn: action taken, resulting state change, latency, and the stage where it failed.
