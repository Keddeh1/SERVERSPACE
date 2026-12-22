import unittest,time,json
from population import Population
from kex_v4_software_loadout import SINGULARITY_GRID
class TestPopulation(unittest.TestCase):
    def test_continuation(self):
        m=[1,2,3,4,5]
        text="KEX BRAINK IL-LLM α\n"*10000
        p=Population(m)
        p.populate(text)
        self.assertEqual(p.text(),text)
        for i in range(1,len(p.addresses)+1):
            self.assertEqual(p.crossing(i),m[i%len(m)]*SINGULARITY_GRID[i%9])
        q=Population.rehydrate(p.seed())
        q.populate("continuation")
        p.populate("continuation")
        self.assertEqual(q.seed(),p.seed())
    def test_bounds(self):
        p=Population([1])
        p.populate("word")
        for i in (0,2,-1):
            with self.assertRaises(IndexError):p.resolve(i)
def benchmark():
    p=Population([1,2,3,4,5])
    text="KEX BRAINK IL-LLM α\n"*100000
    t=time.perf_counter();p.populate(text);elapsed=time.perf_counter()-t
    t=time.perf_counter();seed=p.seed();pack=time.perf_counter()-t
    t=time.perf_counter();q=Population.rehydrate(seed);restore=time.perf_counter()-t
    assert q.text()==text
    print(json.dumps({"tokens":len(p.addresses),"population_seconds":elapsed,"seed_bytes":len(seed),"source_bytes":len(text.encode()),"pack_seconds":pack,"restore_seconds":restore}))
if __name__=="__main__":
    result=unittest.main(exit=False)
    if not result.result.wasSuccessful():raise SystemExit(1)
    benchmark()
