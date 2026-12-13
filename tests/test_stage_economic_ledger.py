import unittest
from scripts.stage_economic_ledger import evaluate,HOSTS,ARMS

def fixture():
    return [dict(host=h,arm=a,task="fixture",repeat=0,solved=True,evidence="live_verified",protocol_id="fixture-only",billing_reconciled=True,calls=[dict(id=h+a+"1",billed_usd="2"),dict(id=h+a+"2",billed_usd="1")]) for h in HOSTS for a in ARMS]

class LedgerTests(unittest.TestCase):
    def test_complete(self):
        r=evaluate(fixture())
        self.assertEqual(r["pi"]["stage"]["cpa_usd"],"3")
        self.assertEqual(r["pi"]["cpa_saving"],"0")
    def test_reject_incomplete(self):
        with self.assertRaises(ValueError): evaluate(fixture()[:-1])
    def test_unknown_billing(self):
        r=fixture();r[0]["calls"][0]["billed_usd"]=None
        with self.assertRaises(ValueError): evaluate(r)
    def test_duplicate(self):
        r=fixture();r[0]["calls"][1]["id"]=r[0]["calls"][0]["id"]
        with self.assertRaises(ValueError): evaluate(r)
    def test_simulation(self):
        r=fixture();r[0]["evidence"]="simulation"
        with self.assertRaises(ValueError): evaluate(r)
    def test_unmatched(self):
        r=fixture();r[0]["task"]="other"
        with self.assertRaises(ValueError): evaluate(r)
    def test_zero_solved(self):
        r=fixture();r[0]["solved"]=False
        self.assertIsNone(evaluate(r)["pi"]["cheap"]["cpa_usd"])
    def test_protocol(self):
        r=fixture();r[0]["protocol_id"]="other"
        with self.assertRaises(ValueError): evaluate(r)

    def test_cross_arm_duplicate(self):
        r=fixture();r[1]["calls"][0]["id"]=r[0]["calls"][0]["id"]
        with self.assertRaises(ValueError): evaluate(r)
    def test_single_cluster_inconclusive(self):
        self.assertEqual(evaluate(fixture())["pi"]["quality_gate"],"INCONCLUSIVE")
    def test_paired_gap(self):
        r=fixture();extra=fixture()
        for row in extra:
            row["task"]="second"
            for call in row["calls"]: call["id"]+="second"
        r+=extra
        for row in r:
            if row["arm"]=="stage": row["solved"]=False
        self.assertEqual(evaluate(r)["pi"]["quality_gate"],"GAP")

    def test_all_tied_two_clusters_not_pass(self):
        r=fixture();extra=fixture()
        for row in extra:
            row["task"]="second"
            for call in row["calls"]: call["id"]+="second"
        result=evaluate(r+extra)["pi"]
        self.assertEqual(result["interval_gate"],"PASS")
        self.assertEqual(result["quality_gate"],"INCONCLUSIVE")
