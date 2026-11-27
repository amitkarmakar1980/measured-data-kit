# ch06_viewer.py  -  exercise for chapter 6 of Measured
# Run from the measured-data-kit folder.

# viewer.py  -  run with:  streamlit run viewer.py
import json, datetime
from pathlib import Path
import streamlit as st

D = Path("measured-data")
cases = [json.loads(l) for l in open(D / "cases.jsonl")]
cases = [c for c in cases if c.get("unit") == "section"]
i = st.session_state.setdefault("i", 0)
case = cases[i]
t = json.load(open(D / case["trace_ref"]))
st.caption(f"{i + 1} of {len(cases)}  |  {t['companyName']}  |  {t['sectionId']}  |  "
           f"coverage {t['section']['coverage']['sufficiency']}")
src = {s["id"]: s for s in t["sources"]}
for c in t["section"]["claims"]:
    left, right = st.columns(2)
    left.markdown(f"**{c['label']} / {c['confidence']}**  \n{c['statement']}")
    for e in c["evidence"]:
        s = src[e["sourceId"]]
        chunk = t["chunks"][e["chunkId"]].replace(e["quote"], f"**{e['quote']}**")
        right.markdown(f"{chunk}  \n_{s['publishedAt'] or 'undated'} | "
                       f"{'primary' if s['primary'] else 'third party'}_")
note = st.text_area("What is wrong here, in your own words?")
a, b = st.columns(2)
def save(verdict):
    with open("annotations.jsonl", "a") as f:
        f.write(json.dumps(dict(case_id=case["id"], verdict=verdict, note=note,
                                at=datetime.datetime.now().isoformat(),
                                rubric_version="open-coding-v1")) + "\n")
    st.session_state.i = min(i + 1, len(cases) - 1)
a.button("Pass", on_click=save, args=("pass",))
b.button("Fail", on_click=save, args=("fail",))
