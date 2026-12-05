# HoldShort: SFO Tower, public tower questions

HoldShort is a benchmark for AI air traffic controllers. A model works the Local Control position at San Francisco International, and fixed code grades every clearance against FAA Order JO 7110.65. No model grades anything.

This environment holds the **97 public tower questions**, packaged for [verifiers](https://github.com/PrimeIntellect-ai/verifiers). It is for **evaluation only**: see Terms.

| Kind | Questions | What the model is asked |
|---|---|---|
| Legality | 33 | Given the traffic picture, is this clearance legal to issue right now? |
| Readback | 30 | Does the pilot's readback match the clearance that was issued? |
| Caller | 34 | A pilot has just called. Which aircraft on the frequency is it? |

## Task

Single turn. The model sees the facts, the question and lettered options, and answers with one letter inside `<answer></answer>` tags.

## Reward

`correct`: 1.0 if the last `<answer>` letter is the right option, else 0.0. Answering A every time scores 43%.

## Arguments

| Argument | Default | Meaning |
|---|---|---|
| `kind` | `all` | `all`, `legality`, `readback` or `caller` |

## How the answers are known

- **Legality:** from the same fixed code that grades HoldShort sessions, written from FAA Order JO 7110.65 chapter 3.
- **Readback and caller:** each transmission was built to be right or wrong, so the answer is known by construction.

## The bigger half

These questions are the smaller half of HoldShort. Frontier models answer most of them correctly, yet pass only 8 to 16% of the fifteen-minute live traffic sessions, where they must break no rule while keeping traffic moving. Session scores: <https://live.marshall-labs.co/benchmark>. Public sessions on Kaggle: <https://www.kaggle.com/benchmarks/marshalllabs/holdshort-sfo-tower>.

Training environments (live tower sessions graded the same way) are available from Marshall Labs by licence: <https://live.marshall-labs.co/benchmark>.

## Terms

See [NOTICE](NOTICE). You may run this to evaluate models and publish the scores. You may not train or tune a model on these questions or answers, and you may not redistribute them. Canary string: `HOLDSHORT-CANARY-8baca5cf-82be-4a9b-a75c-810911a8ed9b`.

Evaluation only. Nothing here is a certified system, and nothing here sends an instruction to an aircraft or a radio.
