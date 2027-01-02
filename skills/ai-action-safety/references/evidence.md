# Grounding targets and values

Give the model short-lived references to candidates the caller may access, rather than letting it invent identifiers.

| Situation | Response |
| --- | --- |
| One candidate clearly matches | Proceed to the normal checks |
| Several plausible matches, or a vague reference | Ask the user to choose |
| The model's target contradicts what the user said | Reject. Do not offer it for confirmation |
| The user names a current value that is out of date | Show the actual value and ask |
| Hypothetical, negated, or quoted request | No side effect |
| Missing or unusual unit, out-of-range value | Ask or reject; do not guess |

Resolve relative dates against the request time in the user's or business's time zone. Selecting a candidate is not approval to change it. For multi-object actions freeze the resolved set, so that "all matching" cannot grow between preview and execution.
