# ch03_claim_schema.py  -  exercise for chapter 3 of Measured
# Run from the measured-data-kit folder.

import json
from pathlib import Path
from typing import Literal, Optional
from pydantic import BaseModel, model_validator

class Evidence(BaseModel):
    chunkId: str
    sourceId: str
    quote: str
    publishedAt: Optional[str] = None

class Claim(BaseModel):
    id: str
    factType: str
    statement: str
    label: Literal["fact", "inference", "open_question"]
    evidence: list[Evidence] = []
    confidence: Literal["high", "medium", "low"]
    reasoning: Optional[str] = None
    resolvesWith: Optional[str] = None

    @model_validator(mode="after")
    def invariants(self):
        if self.label != "open_question" and not self.evidence:
            raise ValueError("a fact or inference needs evidence")
        if self.label == "inference" and not self.reasoning:
            raise ValueError("an inference needs reasoning")
        if self.label == "open_question" and self.evidence:
            raise ValueError("an open question must not cite evidence")
        return self

trace = json.load(open(Path("measured-data/traces/mdd-0005.json")))
broken = [dict(id="x1", factType="scale", statement="Has 400 staff.", label="fact", confidence="high"),
          dict(id="x2", factType="strategy", statement="Will cut prices.", label="inference", confidence="medium",
               evidence=[dict(chunkId="s1_c1", sourceId="s1", quote="...")]),
          dict(id="x3", factType="role", statement="Who owns pricing?", label="open_question", confidence="low",
               evidence=[dict(chunkId="s1_c1", sourceId="s1", quote="...")])]
for raw in trace["section"]["claims"] + broken:
    try:
        Claim(**raw); print("ok  ", raw["id"])
    except Exception as e:
        print("FAIL", raw["id"], e.errors()[0]["msg"])
