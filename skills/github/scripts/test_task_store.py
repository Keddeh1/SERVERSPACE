import tempfile, unittest
from pathlib import Path
from task_store import TaskStore
class StoreTests(unittest.TestCase):
    def test_continuity(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"tasks.db"
            schema={"required":["purpose"]}
            task={"purpose":{"description":"first","status":"planned"}}
            store=TaskStore(p,schema)
            self.assertEqual(store.put("A",task)["revision"],1)
            with self.assertRaises(ValueError): store.put("A",task)
            task["purpose"]["description"]="second"
            self.assertEqual(store.put("A",task,1)["revision"],2)
            restored=TaskStore(p,schema)
            self.assertEqual(restored.get("A",1)["task"]["purpose"]["description"],"first")
            self.assertEqual(restored.get("A")["task"],task)
            self.assertIsNone(restored.get("B"))
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            s=TaskStore(Path(d)/"tasks.db",{"required":["purpose"]})
            with self.assertRaises(ValueError): s.put("A",{})
            self.assertIsNone(s.get("A"))
