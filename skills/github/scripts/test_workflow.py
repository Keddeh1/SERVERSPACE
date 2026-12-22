import os,tempfile,unittest,json
from pathlib import Path
from unittest.mock import patch
from server import ROOT,populate_engineering_task,read_engineering_task,validate_engineering_task
class WorkflowTests(unittest.TestCase):
    def test_complete_workflow(self):
        schema=json.loads((ROOT/"task.schema.json").read_text())
        task={k:{"description":"Engineering fixture "+k,"status":"planned"} for k in schema["required"]}
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,{"KEDDEH_TASK_DB":str(Path(d)/"state.db")}):
            self.assertTrue(validate_engineering_task(task)["valid"])
            self.assertEqual(populate_engineering_task("fixture",task)["revision"],1)
            task["objective_and_user_purpose"]["description"]="Revised objective"
            self.assertEqual(populate_engineering_task("fixture",task,1)["revision"],2)
            self.assertEqual(read_engineering_task("fixture")["record"]["task"],task)
            self.assertNotEqual(read_engineering_task("fixture",1)["record"]["task"],task)
            with self.assertRaises(ValueError): populate_engineering_task("fixture",task,1)
            with self.assertRaises(ValueError): populate_engineering_task("invalid",{})
            self.assertIsNone(read_engineering_task("invalid")["record"])
