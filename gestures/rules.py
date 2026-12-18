from math import hypot

TIPS = [4, 8, 12, 16, 20]
PIPS = [3, 6, 10, 14, 18]

def finger_states(lm, hand_label):
    states = []
    if hand_label == "Right":
        states.append(lm[4].x < lm[3].x)
    else:
        states.append(lm[4].x > lm[3].x)
    for tip, pip in zip(TIPS[1:], PIPS[1:]):
        states.append(lm[tip].y < lm[pip].y)
    return states

def dist(a, b):
    return hypot(a.x - b.x, a.y - b.y)

# ─── Gesture recognition ──────────────────────────────────────────────────────
def recognize_gesture(lm, hand_label):
    s = finger_states(lm, hand_label)
    th, idx, mid, rng, pnk = s

    if all(s):                                              return "HELLO"
    if not any(s):                                          return "NO"
    if not th and idx and mid and not rng and not pnk:      return "YES"
    if th and not idx and not mid and not rng and not pnk:  return "GOOD"
    if not th and not idx and not mid and not rng and pnk:  return "HELP"
    if not th and idx and not mid and not rng and not pnk:  return "I NEED"
    if not th and idx and not mid and not rng and pnk:      return "EMERGENCY"
    if not th and idx and mid and rng and pnk:              return "STOP"
    if th and not idx and not mid and not rng and pnk:      return "PLEASE"
    if not th and not idx and mid and rng and pnk:          return "WATER"
    if dist(lm[4], lm[8]) < 0.05 and mid and rng and pnk:  return "OK"

    if hand_label == "Right":
        thumb_down = lm[4].x > lm[3].x and lm[4].y > lm[0].y
    else:
        thumb_down = lm[4].x < lm[3].x and lm[4].y > lm[0].y
    if not idx and not mid and not rng and not pnk and thumb_down:
        return "BAD"

    return None
