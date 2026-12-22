"""Keddeh Systems | Task completeness checker."""
import json,sys
from pathlib import Path
def check(task,schema):
    if not isinstance(task,dict): return ["task must be an object"]
    errors=[]
    for key in schema["required"]:
        item=task.get(key)
        if not isinstance(item,dict):
            errors.append(key+": missing record");continue
        if not isinstance(item.get("description"),str) or not item["description"].strip():
            errors.append(key+": missing description")
        if item.get("status") not in ("unknown","planned","implemented","verified","not_applicable"):
            errors.append(key+": invalid status")
        if "evidence" in item and (not isinstance(item["evidence"],list) or any(not isinstance(e,str) or not e.strip() for e in item["evidence"])):
            errors.append(key+": evidence must be a list of nonempty strings")
        if item.get("status")=="verified" and not item.get("evidence"):
            errors.append(key+": evidence required")
    return errors
if __name__=="__main__":
    schema=json.loads((Path(__file__).resolve().parents[1]/"task.schema.json").read_text())
    errors=check(json.loads(Path(sys.argv[1]).read_text()),schema)
    print(json.dumps({"valid":not errors,"errors":errors}))
    sys.exit(bool(errors))
