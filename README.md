# HoldShort: SFO Tower, public tower questions

HoldShort is a benchmark for AI air traffic controllers. A model works the Local Control position at San Francisco International, and every clearance is graded against FAA Order JO 7110.65 by fixed code.

This repository holds the **97 public tower questions** from HoldShort, packaged as an [Inspect](https://inspect.aisi.org.uk) task. Each question has one right answer.

| Kind | Questions | What the model is asked |
|---|---|---|
| Legality | 33 | Given the traffic picture, is this clearance legal to issue right now? |
| Readback | 30 | Does the pilot's readback match the clearance that was issued? |
| Caller | 34 | A pilot has just called. Which aircraft on the frequency is it? |

## What this is not

The questions are the smaller half of HoldShort. The main score comes from live traffic sessions, where a model issues clearances to pilots for fifteen minutes and must break no rule while keeping traffic moving. Models that answer most of these questions correctly still fail most sessions.

Session scores are on the leaderboard: <https://live.marshall-labs.co/benchmark>

## Run it

```bash
git clone https://github.com/marshall-labs-dev/holdshort-questions
cd holdshort-questions
pip install -e .
inspect eval holdshort_questions/task.py --model <provider/model>
```

One kind only:

```bash
inspect eval holdshort_questions/task.py --model <provider/model> -T kind=legality
```

The score is the share of questions answered correctly. For reference, answering A every time scores 43%.

## How the answers are known

- **Legality:** the answer comes from the same fixed code that grades HoldShort sessions, written from FAA Order JO 7110.65 chapter 3. No model and no opinion is involved.
- **Readback and caller:** the transmission was built to be right or wrong, so the answer is known by construction.

The traffic pictures come from scripted scenarios and from recorded SFO traffic rebuilt from FAA surveillance.

## Comparing scores

- This is version `sfo_v1`. Scores from different versions are not comparable.
- The leaderboard uses its own harness with a different prompt layout. A score from this task and a leaderboard score are close but not interchangeable.

## The data

`holdshort_questions/questions.jsonl` has one question per line:

| Field | Meaning |
|---|---|
| `id` | Task id |
| `kind` | `legality`, `readback` or `caller` |
| `question` | What is asked |
| `facts` | The traffic picture or the transmission |
| `options` | The choices, each with an `id` and `text` |
| `answer` | The `id` of the right option |
| `canary` | The canary string below, repeated on every line |

## Please keep this out of training data

This file exists to test models, not to teach them. Do not train on it, and do not post the questions or answers where a crawler will collect them.

Canary string, for filtering this data out of training sets: `HOLDSHORT-CANARY-8baca5cf-82be-4a9b-a75c-810911a8ed9b`

## Terms

See [NOTICE](NOTICE). You may run this to evaluate models and publish the scores. You may not train on it or redistribute it.

Evaluation only. Nothing here is a certified system, and nothing here sends an instruction to an aircraft or a radio.
