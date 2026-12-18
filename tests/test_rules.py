import unittest
from types import SimpleNamespace

from gestures.rules import recognize_gesture


class GestureTests(unittest.TestCase):
    def test_open_palm_and_fist(self):
        for hand, thumb_x in [("Right", 0.1), ("Left", 0.9)]:
            points = [SimpleNamespace(x=0.5, y=0.5) for _ in range(21)]
            self.assertEqual(recognize_gesture(points, hand), "NO")
            points[4].x = thumb_x
            for tip in (8, 12, 16, 20):
                points[tip].y = 0.1
            self.assertEqual(recognize_gesture(points, hand), "HELLO")
