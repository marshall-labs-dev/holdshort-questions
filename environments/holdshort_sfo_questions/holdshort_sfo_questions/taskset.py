"""HoldShort: SFO Tower, the public tower questions (single-turn, exact-match).

Each question gives a traffic picture or a radio transmission at San Francisco
International and asks one thing: is this clearance legal right now, does the
pilot's readback match, or which aircraft is calling. The model answers with the
letter of one option inside <answer> tags; the reward is 1.0 for the right letter.

Legality answers come from the fixed code that grades HoldShort sessions, written
from FAA Order JO 7110.65 chapter 3. Readback and caller answers are right by
construction. No model grades anything.

These questions are the smaller half of HoldShort. The main score comes from
fifteen-minute live traffic sessions: https://live.marshall-labs.co/benchmark
"""

import json
import re
from pathlib import Path
from typing import Literal

import verifiers.v1 as vf

DATA = Path(__file__).parent / "questions.jsonl"
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SYSTEM = (
    "You are an FAA air traffic controller working Local Control (tower) at San "
    "Francisco International. Read the facts and the question, then choose one "
    "option. Reply with the option's letter inside <answer></answer> tags, for "
    "example <answer>B</answer>."
)
_ANSWER = re.compile(r"<answer>\s*([A-Za-z])\s*</answer>", re.IGNORECASE)


def _prompt(record: dict) -> str:
    options = "\n".join(
        f"{LETTERS[i]}) {option['text']}" for i, option in enumerate(record["options"])
    )
    return (
        "Facts:\n" + record["facts"] + "\n\nQuestion: " + record["question"]
        + "\n\nOptions:\n" + options
    )


class HoldShortQuestionData(vf.TaskData):
    answer: str
    """The letter of the right option."""
    kind: str
    """legality, readback or caller."""
    question_id: str
    """The HoldShort task id."""


class HoldShortQuestionTask(vf.Task[HoldShortQuestionData]):
    @vf.stop
    async def single_turn(self, trace: vf.Trace) -> bool:
        return trace.num_turns >= 1

    @vf.reward(weight=1.0)
    async def correct(self, trace: vf.Trace) -> float:
        matches = _ANSWER.findall(trace.last_reply or "")
        return 1.0 if matches and matches[-1].upper() == self.data.answer else 0.0

    async def validate(self, runtime: vf.Runtime) -> bool:
        """Gold check: the stored answer is one of this question's option letters."""
        options = self.data.prompt.split("\nOptions:\n", 1)[-1].splitlines()
        return any(line.startswith(f"{self.data.answer}) ") for line in options)


class HoldShortQuestionsConfig(vf.TasksetConfig):
    kind: Literal["all", "legality", "readback", "caller"] = "all"


class HoldShortQuestionsTaskset(vf.Taskset[HoldShortQuestionTask, HoldShortQuestionsConfig]):
    def load(self) -> list[HoldShortQuestionTask]:
        tasks = []
        for line in DATA.read_text().splitlines():
            if not line.strip():
                continue
            record = json.loads(line)
            if self.config.kind != "all" and record["kind"] != self.config.kind:
                continue
            ids = [option["id"] for option in record["options"]]
            tasks.append(
                HoldShortQuestionTask(
                    HoldShortQuestionData(
                        prompt=_prompt(record),
                        system_prompt=SYSTEM,
                        answer=LETTERS[ids.index(record["answer"])],
                        kind=record["kind"],
                        question_id=record["id"],
                    ),
                    self.config.task,
                )
            )
        return tasks
