"""Small figure helpers for this course: a mirrored dancer, and the score strip used in session 5."""
from pagelib import *
HIP = "https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/courses/"
def F(name, x, y, s=1.0, alt=False, **k):
    """the same dancer flipped left to right, in the same 120 x 160 place"""
    return f'<g transform="translate({2*x+120*s:g} 0) scale(-1 1)">{D(name, x, y, s, alt, **k)}</g>'
def panel(i, y, h, n=4, gap=12, w=None):
    """x and width of panel i out of n across the page, with its box"""
    w = w or (812 - gap*(n-1)) / n; x = 34 + (w+gap)*i
    return x, w, box(x, y, w, h, (TINT, CLAYT)[i % 2], (PRI, CLAY)[i % 2])
