import unittest
from rank import rank


def row(arm, specimen="1", block="a", mode="original", **edits):
    return dict(experiment="structure-a", mode=mode, block=block, arm=arm, specimen=specimen,
                delivery=1, camera=2, single_scene=1, fidelity=2, route=2,
                novelty=2, coherence=2, technical=1) | edits


class RankTests(unittest.TestCase):
    def test_yield_before_style(self):
        data = [row("control", camera=1), row("good", coherence=0), row("pretty", camera=1)]
        results = rank(data)["structure-a"]["comparisons"]
        self.assertEqual([r["arm"] for r in results], ["good", "pretty"])
        self.assertEqual(results[0]["paired_usable_delta"], 1)
        self.assertEqual(results[0]["block_wins"], 1)

    def test_count_good_and_failed_siblings(self):
        failed = {k: 0 for k in ("delivery", "camera", "single_scene", "fidelity", "route",
                                   "novelty", "coherence", "technical")}
        data = [row("control"), row("control", "2"), row("new"), row("new", "2", **failed)]
        r = rank(data)["structure-a"]["comparisons"][0]
        self.assertEqual(r["delivered"], 0.5)
        self.assertEqual(r["paired_usable_delta"], -0.5)

    def test_match_all_planned_outputs(self):
        with self.assertRaisesRegex(ValueError, "match control"):
            rank([row("control"), row("control", "2"), row("new")])

    def test_reject_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            rank([row("control"), row("new"), row("new")])

    def test_unfaithful_refinement_is_not_a_success(self):
        data = [row("control", mode="refinement"), row("new", mode="refinement", fidelity=1)]
        self.assertEqual(rank(data)["structure-a"]["comparisons"][0]["usable"], 0)

    def test_no_mixed_paint_and_refinement(self):
        with self.assertRaisesRegex(ValueError, "share an experiment"):
            rank([row("control"), row("new", mode="refinement")])


if __name__ == "__main__":
    unittest.main()
