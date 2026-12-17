import unittest
from math import pi, radians
from parking import Pose, advance, overlaps, simulate, SCENES, BUFFER


class ParkingTests(unittest.TestCase):
    def test_reverse_straight(self):
        self.assertEqual(advance(Pose(1, 0, 0), -2, 0), Pose(-1, 0, 0))

    def test_reverse_steering_sign(self):
        self.assertGreater(advance(Pose(0, 0, 0), -1, -0.5).yaw, 0)

    def test_rotated_car(self):
        p = Pose(0, 0, pi/2)
        self.assertTrue(overlaps(p, (0, 3, .2, .2)))
        self.assertFalse(overlaps(p, (3, 0, .2, .2)))

    def test_buffer(self):
        p = Pose(0, 0, 0)
        box = (-1.2, 0, .2, .2)
        self.assertFalse(overlaps(p, box))
        self.assertTrue(overlaps(p, box, BUFFER))

    def test_park(self):
        final = simulate("Open bay")["frames"][-1]
        self.assertEqual(final["state"], "Parked")
        self.assertAlmostEqual(final["x"], 0)
        self.assertAlmostEqual(final["y"], -4)
        self.assertAlmostEqual(final["yaw"], 90)

    def test_stop_clearance(self):
        run = simulate("Obstacle appears")
        final = run["frames"][-1]
        self.assertEqual(final["state"], "Stopped")
        self.assertTrue(final["obstacle"])
        gap = final["y"] - .9 - (-3.5)
        self.assertGreaterEqual(gap, .25-1e-9)
        self.assertLessEqual(gap, .30)

    def test_reject_before_motion(self):
        frames = simulate("Narrow bay")["frames"]
        self.assertEqual(len(frames), 1)
        self.assertEqual(frames[0]["state"], "Rejected")
        self.assertEqual(frames[0]["distance"], 0)

    def test_all_sampled_footprints_clear(self):
        for name in SCENES:
            run = simulate(name)
            for f in run["frames"]:
                p = Pose(f["x"], f["y"], radians(f["yaw"]))
                boxes = run["sides"] + ([run["block"]] if f["obstacle"] else [])
                self.assertFalse(any(overlaps(p, b) for b in boxes))
