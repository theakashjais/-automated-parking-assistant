"""Reverse bay parking in metres and radians, with a rear-axle reference."""
from dataclasses import dataclass
from math import atan, cos, sin, tan, pi, degrees, ceil

WHEELBASE = 2.7
FRONT, REAR, HALF_WIDTH = 3.6, 0.9, 0.9
RADIUS = 4.5
STEP = 0.05
BUFFER = 0.25
TARGET = -4.0
SCENES = {"Open bay": 2.8, "Obstacle appears": 2.8, "Narrow bay": 2.2}


@dataclass(frozen=True)
class Pose:
    x: float
    y: float
    yaw: float


def advance(p, distance, steer):
    """Integrate the bicycle model exactly over a constant-steering segment."""
    k = tan(steer) / WHEELBASE
    if abs(k) < 1e-10:
        return Pose(p.x + distance*cos(p.yaw), p.y + distance*sin(p.yaw), p.yaw)
    yaw = p.yaw + distance*k
    return Pose(p.x + (sin(yaw)-sin(p.yaw))/k,
                p.y + (cos(p.yaw)-cos(yaw))/k, yaw)


def overlaps(p, box, margin=0):
    """Separating axis test for the car and an axis-aligned rectangle."""
    x, y, width, height = box
    u = cos(p.yaw), sin(p.yaw)
    v = -u[1], u[0]
    offset = (FRONT-REAR)/2
    dx = p.x + offset*u[0] - x
    dy = p.y + offset*u[1] - y
    for a, b in (u, v, (1, 0), (0, 1)):
        car = ((FRONT+REAR)/2+margin)*abs(a*u[0]+b*u[1])
        car += (HALF_WIDTH+margin)*abs(a*v[0]+b*v[1])
        other = (width*abs(a)+height*abs(b))/2
        if abs(a*dx+b*dy) > car+other:
            return False
    return True


def plan():
    for length, angle in [(RADIUS*pi/2, -atan(WHEELBASE/RADIUS)), (-TARGET, 0)]:
        count = ceil(length/STEP)
        for _ in range(count):
            yield -length/count, angle


def simulate(name):
    width = SCENES[name]
    sides = [(sign*(width/2+0.9), -2.65, 1.8, 4.5) for sign in (-1, 1)]
    block = (0, -3.8, 0.6, 0.6)
    p = Pose(RADIUS, RADIUS, 0)
    frames = []
    distance = 0
    visible = False

    def record(state, steer):
        frames.append(dict(x=p.x, y=p.y, yaw=degrees(p.yaw), steer=degrees(steer),
                           distance=distance, state=state, obstacle=visible))

    if width < 2*(HALF_WIDTH+BUFFER):
        record("Rejected", 0)
    else:
        for ds, angle in plan():
            visible = name == "Obstacle appears" and p.y <= -1
            boxes = sides + ([block] if visible else [])
            candidate = advance(p, ds, angle)
            if any(overlaps(candidate, box, BUFFER) for box in boxes):
                record("Stopped", 0)
                break
            record("Turning" if angle else "Reversing", angle)
            p = candidate
            distance += abs(ds)
        else:
            aligned = abs(p.x)<0.05 and abs(p.y-TARGET)<0.05 and abs(p.yaw-pi/2)<0.01
            record("Parked" if aligned else "Off target", 0)
    return dict(width=width, sides=sides, block=block, frames=frames)
