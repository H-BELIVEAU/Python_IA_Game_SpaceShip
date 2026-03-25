import math


def circle_circle_collision(p1, r1, p2, r2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2) <= r1 + r2


def segment_circle_collision(A, B, C, r):
    """
    A, B, C = (x, y)
    r = rayon du cercle
    Retourne :
      - None si pas de collision
      - distance depuis A jusqu'au premier point de collision sinon
    """

    (x1, y1) = A
    (x2, y2) = B
    (cx, cy) = C

    # Direction du segment
    dx = x2 - x1
    dy = y2 - y1

    # Coefficients de l'équation quadratique
    fx = x1 - cx
    fy = y1 - cy

    a = dx*dx + dy*dy
    b = 2 * (fx*dx + fy*dy)
    c = fx*fx + fy*fy - r*r

    # Discriminant
    discriminant = b*b - 4*a*c

    if discriminant < 0:
        return None  # pas de collision

    discriminant = math.sqrt(discriminant)

    if a == 0:
        return None

    # Deux solutions possibles
    t1 = (-b - discriminant) / (2*a)
    t2 = (-b + discriminant) / (2*a)

    # On cherche la première collision dans [0,1]
    t_candidates = [t for t in (t1, t2) if 0 <= t <= 1]

    if not t_candidates:
        return None

    t = min(t_candidates)

    # Distance depuis A
    segment_length = math.sqrt(a)
    distance = t * segment_length

    return distance
