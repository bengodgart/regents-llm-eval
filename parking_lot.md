# Parking lot — regents-llm-eval

Ideas that surfaced during the v1 build. NOT in v1 scope.

- **Grow the set** - more items per subject, more subjects (Chemistry, Global History, ELA). Keep every item original and correct.
- **Model-graded scorer** - an optional LLM judge for short-answer paraphrases the keyword rubric marks wrong. Off by default, uses the user's key.
- **A live runner** - call a model on each question and produce the answers file automatically (cross-links to brief 01/03 runner patterns).
- **Rolling / dated versions** - a "current" set that stays fresh, the rolling-benchmark idea from the research.
- **Regression pairing** - wire it to the prompt-regression Action (brief 03) so the dataset gates a model or prompt in CI.
- **Publish to Hugging Face Datasets** - a second distribution surface beyond GitHub (Ben step; see publish guide).

Product-creep tripwire (doctrine T11): a hosted leaderboard with submissions and accounts is an app. Stop and park.
