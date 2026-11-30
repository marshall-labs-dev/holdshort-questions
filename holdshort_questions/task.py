"""HoldShort: SFO Tower, the public tower questions, as an Inspect task.

    inspect eval holdshort_questions/task.py --model <provider/model>
    inspect eval holdshort_questions/task.py --model <provider/model> -T kind=legality
"""
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import Sample, json_dataset
from inspect_ai.scorer import choice
from inspect_ai.solver import multiple_choice

DATA = Path(__file__).parent / "questions.jsonl"
KINDS = ("caller", "legality", "readback")
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def record_to_sample(record):
    """One question. The options keep the order they have in the file;
    the target is the letter of the right one."""
    ids = [o["id"] for o in record["options"]]
    return Sample(
        id=record["id"],
        input="Facts:\n" + record["facts"] + "\n\nQuestion: " + record["question"],
        choices=[o["text"] for o in record["options"]],
        target=LETTERS[ids.index(record["answer"])],
        metadata={"kind": record["kind"]},
    )


@task
def holdshort_questions(kind=None):
    """The public HoldShort tower questions. `kind` keeps one kind:
    caller, legality or readback."""
    if kind is not None and kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}, not {kind!r}")
    dataset = json_dataset(str(DATA), record_to_sample)
    if kind is not None:
        dataset = dataset.filter(lambda sample: sample.metadata["kind"] == kind)
    return Task(dataset=dataset, solver=multiple_choice(), scorer=choice())
