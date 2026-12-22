# fuzzy_functions.py
import math

def fuzzy_442(x, y):
    val = (x + y) - 1
    return max(0, val)
def fuzzy_441(x, y):
    val = (x + y) - 1
    val = max(0, val)
    return math.sqrt(val)
def fuzzy_440(x, y):
    val = 2 * ((x + y) - 1)
    val = max(0, min(1, val))
    return val
def fuzzy_432(x, y):
    # Val = x * y
    Val = x * y
    return Val

def fuzzy_431(x, y):
    # Val = sqrt(x*y) - ((1-x)*(1-y))
    # Si Val < 0 alors Val = 0
    import math
    Val = math.sqrt(x * y) - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_430(x, y):
    # Sigma = (x*y) / (1 - x - y + 2*x*y) sauf si x=0 ou y=0 alors Sigma=0
    # Val = Sigma - ((1-x)*(1-y))
    # Si Val < 0 alors Val=0
    if x == 0 or y == 0:
        Sigma = 0
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_422(x, y):
    # Val = min(x, y)
    Val = x if x <= y else y
    return Val


def fuzzy_421(x, y):
    # Val = sqrt(x * y)
    Val = math.sqrt(x * y)
    return Val

def fuzzy_420(x, y):
    # Sigma = (x*y) / (1 - x - y + 2*x*y) sauf si x=0 ou y=0 alors Sigma=0
    if x == 0 or y == 0:
        Sigma = 0
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma
    return Val

def fuzzy_411(x, y):
    # Hypothèse : x et y >= 0
    sqrt_x = math.sqrt(x)
    sqrt_y = math.sqrt(y)
    return min(sqrt_x, sqrt_y)


def fuzzy_410(x, y):
    # Val = sqrt(2 * x * y)
    # Si Val > 1 alors Val = 1
    Val = math.sqrt(2 * x * y)
    if Val > 1:
        Val = 1
    return Val
def fuzzy_400(x, y):
    V = abs(x - y)
    Val = x + y - V
    if Val > 1:
        Val = 1
    return Val

def fuzzy_342(x, y):
    V = x + y - 1
    if V < 0.25:
        V = 0.25
    Val = V - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_341(x, y):
    V = x + y - 0.75
    if V > 1:
        V = 1
    Val = V - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_340(x, y):
    if x == 0 or y == 0:
        Sigma = 0.25
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma - (2 * ((1 - x) * (1 - y)))
    if Val < 0:
        Val = 0
    return Val
def fuzzy_332(x, y):
    Val = x + y - 1
    if Val < 0.25:
        Val = 0.25
    return Val

def fuzzy_331(x, y):
    Val = x + y - 0.75
    if Val > 1:
        Val = 1
    if Val < 0:
        Val = 0
    return Val

def fuzzy_330(x, y):
    if x == 0 or y == 0:
        Sigma = 0.25
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_322(x, y):
    if x >= y and x >= 0.25:
        if y >= 0.25:
            Val = y
        else:
            Val = 0.25
    else:
        if y >= x and y >= 0.25:
            if x >= 0.25:
                Val = x
            else:
                Val = 0.25
        else:
            if x >= y:
                Val = x
            else:
                Val = y
    return Val


def fuzzy_321(x, y):
    x2 = x ** 2
    y2 = y ** 2
    if x2 >= y2 and x2 >= 0.25:
        if y2 >= 0.25:
            Val = y2
        else:
            Val = 0.25
    else:
        if y2 >= x2 and y2 >= 0.25:
            if x2 >= 0.25:
                Val = x2
            else:
                Val = 0.25
        else:
            if x2 >= y2:
                Val = x2
            else:
                Val = y2
    Val = Val - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_320(x, y):
    if x == 0 or y == 0:
        Sigma = 0.25
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma
    return Val

def fuzzy_311(x, y):
    x2 = x ** 2
    y2 = y ** 2
    if x2 >= y2 and x2 >= 0.25:
        if y2 >= 0.25:
            Val = y2
        else:
            Val = 0.25
    else:
        if y2 >= x2 and y2 >= 0.25:
            if x2 >= 0.25:
                Val = x2
            else:
                Val = 0.25
        else:
            if x2 >= y2:
                Val = x2
            else:
                Val = y2
    return Val
def fuzzy_310(x, y):
    if x == 0 or y == 0:
        Sigma = 0.25
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma + ((1 - x) * (1 - y))
    return Val

def fuzzy_300(x, y):
    if x == 0 or y == 0:
        Sigma = 0.25
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma + 2 * ((1 - x) * (1 - y))
    if Val > 1:
        Val = 1
    return Val

def fuzzy_242(x, y):
    if x >= y and x >= 0.5:
        if y >= 0.5:
            Val = y
        else:
            Val = 0.5
    else:
        if y >= x and y >= 0.5:
            if x >= 0.5:
                Val = x
            else:
                Val = 0.5
        else:
            if x >= y:
                Val = x
            else:
                Val = y
    Val = Val - 2 * ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_241(x, y):
    Val = (x * y) + (abs(x - y) / 2)
    Val = Val - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val
def fuzzy_240(x, y):
    if x == 0 or y == 0:
        Sigma = 0.25
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma - 2 * ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_232(x, y):
    if x >= y and x >= 0.5:
        if y >= 0.5:
            Val = y
        else:
            Val = 0.5
    else:
        if y >= x and y >= 0.5:
            if x >= 0.5:
                Val = x
            else:
                Val = 0.5
        else:
            if x >= y:
                Val = x
            else:
                Val = y
    Val = Val - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_231(x, y):
    Val = (x * y) + (abs(x - y) / 2)
    return Val

def fuzzy_230(x, y):
    if x == 0 or y == 0:
        Sigma = 0.5
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val
def fuzzy_222(x, y):
    if x >= y and x >= 0.5:
        if y >= 0.5:
            Val = y
        else:
            Val = 0.5
    else:
        if y >= x and y >= 0.5:
            if x >= 0.5:
                Val = x
            else:
                Val = 0.5
        else:
            if x >= y:
                Val = x
            else:
                Val = y
    # La ligne commentée en VBA est ignorée car non active
    # Val = Val - 2 * ((1 - x) * (1 - y))
    return Val

def fuzzy_221(x, y):
    Val = (x + y) / 2
    return Val

def fuzzy_220(x, y):
    if x == 0 or y == 0:
        Sigma = 0.5
    else:
        denominator = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denominator if denominator != 0 else 0
    Val = Sigma
    return Val

def fuzzy_211(x, y):
    x2 = x**2
    y2 = y**2
    if x2 >= y2 and x2 >= 0.5:
        if y2 >= 0.5:
            Val = y2
        else:
            Val = 0.5
    else:
        if y2 >= x2 and y2 >= 0.5:
            if x2 >= 0.5:
                Val = x2
            else:
                Val = 0.5
        else:
            if x2 >= y2:
                Val = x2
            else:
                Val = y2
    return Val

def fuzzy_210_new(x, y):
    """Version expérimentale continue, monotone et symétrique de fuzzy_210.

    Cette fonction conserve les trois points de référence de la fonction 210 :
    (0, 1) -> 0.5 ; (0.5, 0.5) -> 0.75 ; (0.5, 1) -> 1.
    Elle est définie sur le carré unité [0, 1]².
    La fonction historique fuzzy_210 n'est pas modifiée.
    """
    x = float(x)
    y = float(y)
    if not (math.isfinite(x) and math.isfinite(y)):
        raise ValueError("Les entrées doivent être des nombres finis.")
    if not (0.0 <= x <= 1.0 and 0.0 <= y <= 1.0):
        raise ValueError("Les entrées doivent appartenir à l'intervalle [0, 1].")

    val = (5.0 / 6.0) * (x + y) + (1.0 / 3.0) * x * y \
          - (1.0 / 3.0) * (x ** 2 + y ** 2)
    return max(0.0, min(1.0, val))

def fuzzy_210(x, y):
    if x == 0 or y == 0:
        Sigma = 0.5
    else:
        denom = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denom if denom != 0 else 0
    Val = Sigma + ((1 - x) * (1 - y))
    if Val > 1:
        Val = 1
    return Val

def fuzzy_200(x, y):
    if x == 0 or y == 0:
        Sigma = 0.5
    else:
        denom = 1 - x - y + 2 * x * y
        Sigma = (x * y) / denom if denom != 0 else 0
    Val = Sigma + 2 * ((1 - x) * (1 - y))
    if Val > 1:
        Val = 1
    return Val

def fuzzy_141(x, y):
    V = (x + y) / 2
    Val = V - 3 * ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    else:
        Val = math.sqrt(Val)
    return Val

def fuzzy_140(x, y):
    Val = x + y - 0.5
    if Val > 1:
        Val = 1
    if Val < 0:
        Val = 0
    Val = math.sqrt(Val) - 3 * ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_131(x, y):
    if x >= y and x >= 0.75:
        if y >= 0.75:
            Val = y
        else:
            Val = 0.75
    else:
        if y >= x and y >= 0.75:
            if x >= 0.75:
                Val = x
            else:
                Val = 0.75
        else:
            if x >= y:
                Val = x
            else:
                Val = y
    Val = Val - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val


def fuzzy_130(x, y):
    Val = x + y - 0.5
    if Val > 1:
        Val = 1
    if Val < 0:
        Val = 0
    Val = math.sqrt(Val) - 2 * ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_121(x, y):
    return sorted([x, y, 0.75])[1]


def fuzzy_120(x, y):
    Val = x + y - 0.5
    if Val > 1:
        Val = 1
    if Val < 0:
        Val = 0
    Val = math.sqrt(Val) - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_111(x, y):
    Val = math.sqrt((x + y) / 2)
    return Val

def fuzzy_110(x, y):
    Val = x + y - 0.5
    if Val > 1:
        Val = 1
    if Val < 0:
        Val = 0
    Val = math.sqrt(Val)
    return Val

def fuzzy_100(x, y):
    Val = x + y - 0.5
    if Val > 1:
        Val = 1
    if Val < 0:
        Val = 0
    Val = math.sqrt(Val) + ((1 - x) * (1 - y))
    return Val

def fuzzy_040(x, y):
    Val = (x * y) + abs(x - y) - ((1 - x) * (1 - y))
    if Val < 0:
        Val = 0
    return Val

def fuzzy_030(x, y):
    Val = (x * y) + abs(x - y)
    return Val

def fuzzy_020(x, y):
    if x >= y:
        Val = x
    else:
        Val = y
    return Val

def fuzzy_010(x, y):
    Val = x + y - (x * y)
    return Val

def fuzzy_000(x, y):
    Val = x + y
    if Val > 1:
        Val = 1
    return Val




agg_functions = {
        "442": fuzzy_442,
        "441": fuzzy_441,
        "440": fuzzy_440,
        "130": fuzzy_130,
        "121": fuzzy_121,
        "120": fuzzy_120,
        "111": fuzzy_111,
        "110": fuzzy_110,
        "100": fuzzy_100,
        "040": fuzzy_040,
        "030": fuzzy_030,
        "020": fuzzy_020,
        "010": fuzzy_010,
        "000": fuzzy_000,
        "131": fuzzy_131,
        "140": fuzzy_140,
        "141": fuzzy_141,
        "200": fuzzy_200,
        "210": fuzzy_210,
        "210_new": fuzzy_210_new,
        "211": fuzzy_211,
        "220": fuzzy_220,
        "221": fuzzy_221,
        "222": fuzzy_222,
        "230": fuzzy_230,
        "231": fuzzy_231,
        "232": fuzzy_232,
        "240": fuzzy_240,
        "241": fuzzy_241,
        "242": fuzzy_242,
        "300": fuzzy_300,
        "310": fuzzy_310,
        "311": fuzzy_311,
        "320": fuzzy_320,
        "321": fuzzy_321,
        "322": fuzzy_322,
        "330": fuzzy_330,
        "331": fuzzy_331,
        "332": fuzzy_332,
        "340": fuzzy_340,
        "341": fuzzy_341,
        "342": fuzzy_342,
        "400": fuzzy_400,
        "410": fuzzy_410,
        "411": fuzzy_411,
        "420": fuzzy_420,
        "421": fuzzy_421,
        "422": fuzzy_422,
        "430": fuzzy_430,
        "431": fuzzy_431,
        "432": fuzzy_432
    }

# --- Générateurs dynamiques ---
def generate_fuzzy_function(code):
    vals = {"0": 1.0, "1": 0.75, "2": 0.5, "3": 0.25, "4": 0.0}

    v1 = vals[code[0]]
    v2 = vals[code[1]]
    v3 = vals[code[2]]

    def fuzzy_func(x, y):
        if (x == 1 and y == 0) or (x == 0 and y == 1):
            return v1
        elif x == 0.5 and y == 0.5:
            return v2
        elif (x == 0.5 and y == 1) or (x == 1 and y == 0.5):
            return v3
        val = v2 * x * y + v3 * abs(x - y)
        return max(0, min(1, val))

    return fuzzy_func, {
        "type": "symétrique générée",
        "code": code,
        "points_clés": {"(1,0)/(0,1)": v1, "(0.5,0.5)": v2, "(0.5,1)/(1,0.5)": v3},
        "approximation": "v2 * x * y + v3 * |x - y|",
    }

def _delaunay_bowyer_watson(points):
    """Construit une triangulation de Delaunay 2D (Bowyer-Watson)."""

    pts = list(points)

    if len(pts) < 3 or len(set(pts)) != len(pts):
        raise ValueError(
            "La triangulation exige au moins trois points distincts."
        )

    min_x = min(p[0] for p in pts)
    max_x = max(p[0] for p in pts)
    min_y = min(p[1] for p in pts)
    max_y = max(p[1] for p in pts)

    span = max(max_x - min_x, max_y - min_y)

    if span <= 0:
        raise ValueError("Les points sont dégénérés.")

    cx = (min_x + max_x) / 2.0
    cy = (min_y + max_y) / 2.0

    all_points = pts + [
        (cx - 20.0 * span, cy - 10.0 * span),
        (cx, cy + 20.0 * span),
        (cx + 20.0 * span, cy - 10.0 * span),
    ]

    n = len(pts)

    def orient(a, b, c):
        return (
            (b[0] - a[0]) * (c[1] - a[1])
            - (b[1] - a[1]) * (c[0] - a[0])
        )

    def incircle(a, b, c, p):
        ax, ay = a[0] - p[0], a[1] - p[1]
        bx, by = b[0] - p[0], b[1] - p[1]
        cx_, cy_ = c[0] - p[0], c[1] - p[1]

        det = (
            (ax * ax + ay * ay) * (bx * cy_ - by * cx_)
            - (bx * bx + by * by) * (ax * cy_ - ay * cx_)
            + (cx_ * cx_ + cy_ * cy_) * (ax * by - ay * bx)
        )

        return det if orient(a, b, c) > 0 else -det

    triangles = [(n, n + 1, n + 2)]
    eps = 1e-12 * (span ** 4)

    for point_index in range(n):
        point = all_points[point_index]

        bad = [
            tri for tri in triangles
            if incircle(
                *(all_points[k] for k in tri), point
            ) >= -eps
        ]

        edge_counts = {}

        for tri in bad:
            for edge in (
                (tri[0], tri[1]),
                (tri[1], tri[2]),
                (tri[2], tri[0])
            ):
                key = tuple(sorted(edge))
                edge_counts[key] = edge_counts.get(key, 0) + 1

        bad_set = set(bad)
        triangles = [
            tri for tri in triangles if tri not in bad_set
        ]

        for (u, v), count in edge_counts.items():
            if count == 1:
                tri = (u, v, point_index)
                area2 = orient(
                    *(all_points[k] for k in tri)
                )

                if abs(area2) > 1e-14 * span * span:
                    triangles.append(
                        tri if area2 > 0 else (v, u, point_index)
                    )

    result = [
        tri for tri in triangles
        if all(index < n for index in tri)
    ]

    if not result:
        raise ValueError(
            "Échec de construction de la triangulation de Delaunay."
        )

    return result




def generate_asymmetric_function(code):
    """
    Génère une fonction asymétrique.

    Code à 4 chiffres : formule historique conservée.
    Code à 5 chiffres : interpolation triangulée Delaunay
    avec validation analytique de monotonie.

    Ordre des cinq chiffres :
        c1 = F(0,1)
        c2 = F(0.5,0.5)
        c3 = F(0.5,1)
        c4 = F(1,0)
        c5 = F(1,0.5)
    """

    import math

    vals = {
        "0": 1.0,
        "1": 0.75,
        "2": 0.5,
        "3": 0.25,
        "4": 0.0
    }

    # --------------------------------------------------
    # VALIDATION DU CODE
    # --------------------------------------------------

    if not isinstance(code, str) or any(c not in vals for c in code):
        raise ValueError(
            "Le code doit contenir uniquement les chiffres 0 à 4."
        )

    if len(code) not in (4, 5):
        raise ValueError(
            "Le code doit contenir 4 ou 5 chiffres."
        )

    # --------------------------------------------------
    # FORMAT HISTORIQUE : 4 CHIFFRES
    # --------------------------------------------------

    if len(code) == 4:

        vA1B0 = vals[code[0]]
        vA05B05 = vals[code[1]]
        vA05B1 = vals[code[2]]
        vA0B1 = vals[code[3]]

        def legacy_fuzzy_func(x, y):

            if x == 1 and y == 0:
                return vA1B0

            elif x == 0.5 and y == 0.5:
                return vA05B05

            elif x == 0.5 and y == 1:
                return vA05B1

            elif x == 0 and y == 1:
                return vA0B1

            value = (
                vA05B05 * x * y
                + vA05B1 * x * abs(x - y)
                + vA0B1 * (1 - x) * y
            )

            return max(0.0, min(1.0, value))

        return legacy_fuzzy_func, {
            "type": "asymétrique historique (code à 4 chiffres)",
            "code": code,
            "triangles": None,
            "points_clés": {
                "(1,0)": vA1B0,
                "(0.5,0.5)": vA05B05,
                "(0.5,1)": vA05B1,
                "(0,1)": vA0B1
            },
            "compatibilite": "Formule historique conservée."
        }

    # --------------------------------------------------
    # NOUVEAU FORMAT : 5 CHIFFRES
    # --------------------------------------------------

    v1, v2, v3, v4, v5 = (
        vals[char] for char in code
    )

    points = [
        (0.0, 0.0),
        (0.0, 1.0),
        (0.5, 0.5),
        (0.5, 1.0),
        (1.0, 0.0),
        (1.0, 0.5),
        (1.0, 1.0)
    ]

    values = {
        (0.0, 0.0): 0.0,
        (0.0, 1.0): v1,
        (0.5, 0.5): v2,
        (0.5, 1.0): v3,
        (1.0, 0.0): v4,
        (1.0, 0.5): v5,
        (1.0, 1.0): 1.0
    }

    # --------------------------------------------------
    # TRIANGULATION DELAUNAY
    # --------------------------------------------------

    index_triangles = _delaunay_bowyer_watson(points)

    triangles = [
        tuple(points[index] for index in triangle)
        for triangle in index_triangles
    ]

    # --------------------------------------------------
    # VALIDATION ANALYTIQUE DE LA MONOTONIE
    # --------------------------------------------------

    violations = []
    tolerance_mono = 1e-10

    for i, (a, b, c) in enumerate(triangles):

        ax, ay = a
        bx, by = b
        cx, cy = c

        fa = values[a]
        fb = values[b]
        fc = values[c]

        det = (
            (bx - ax) * (cy - ay)
            - (cx - ax) * (by - ay)
        )

        if abs(det) < 1e-15:
            raise ValueError(
                f"Triangle {i + 1} dégénéré."
            )

        dF_dA = (
            (fb - fa) * (cy - ay)
            - (fc - fa) * (by - ay)
        ) / det

        dF_dB = (
            (bx - ax) * (fc - fa)
            - (cx - ax) * (fb - fa)
        ) / det

        if dF_dA < -tolerance_mono:
            violations.append(
                f"Triangle {i + 1}: dF/dA = {dF_dA:.6f}"
            )

        if dF_dB < -tolerance_mono:
            violations.append(
                f"Triangle {i + 1}: dF/dB = {dF_dB:.6f}"
            )

    if violations:
        raise ValueError(
            "Fonction non monotone.\n\n"
            + "\n".join(violations)
        )

    # --------------------------------------------------
    # VALIDATION ANALYTIQUE DE MONOTONIE
    # --------------------------------------------------

    tolerance = 1e-10
    violations = []
    derivatives = []

    for i, (a, b, c) in enumerate(triangles, start=1):

        ax, ay = a
        bx, by = b
        cx, cy = c

        va = values[a]
        vb = values[b]
        vc = values[c]

        determinant = (
            (bx - ax) * (cy - ay)
            - (cx - ax) * (by - ay)
        )

        if abs(determinant) <= 1e-15:
            raise ValueError(
                f"Triangle {i} dégénéré dans le code {code}."
            )

        # Dérivée partielle selon A (x)

        df_da = (
            (vb - va) * (cy - ay)
            - (vc - va) * (by - ay)
        ) / determinant

        # Dérivée partielle selon B (y)

        df_db = (
            (bx - ax) * (vc - va)
            - (cx - ax) * (vb - va)
        ) / determinant

        derivatives.append({
            "triangle": i,
            "dF_dA": df_da,
            "dF_dB": df_db
        })

        if df_da < -tolerance:
            violations.append(
                f"Triangle {i}: dF/dA = {df_da:.8f}"
            )

        if df_db < -tolerance:
            violations.append(
                f"Triangle {i}: dF/dB = {df_db:.8f}"
            )

    # --------------------------------------------------
    # REFUS DES FONCTIONS NON MONOTONES
    # --------------------------------------------------

    if violations:

        details = "\n".join(violations)

        raise ValueError(
            f"Code asymétrique refusé : {code}\n"
            f"La fonction générée n'est pas monotone.\n"
            f"Violations détectées :\n{details}"
        )

    # --------------------------------------------------
    # FONCTION D'INTERPOLATION
    # --------------------------------------------------

    def fuzzy_func(x, y):

        x = float(x)
        y = float(y)

        if not (math.isfinite(x) and math.isfinite(y)):
            raise ValueError(
                "Les coordonnées doivent être finies."
            )

        tol = 1e-12

        if (
            x < -tol or x > 1.0 + tol
            or y < -tol or y > 1.0 + tol
        ):
            raise ValueError(
                "Le point doit appartenir au carré unité [0,1]²."
            )

        x = min(1.0, max(0.0, x))
        y = min(1.0, max(0.0, y))

        # Respect exact des ancres

        for point, value in values.items():

            if (
                abs(x - point[0]) <= tol
                and abs(y - point[1]) <= tol
            ):
                return value

        # Recherche du triangle contenant le point

        for a, b, c in triangles:

            ax, ay = a
            bx, by = b
            cx, cy = c

            determinant = (
                (by - cy) * (ax - cx)
                + (cx - bx) * (ay - cy)
            )

            if abs(determinant) <= 1e-15:
                continue

            wa = (
                (by - cy) * (x - cx)
                + (cx - bx) * (y - cy)
            ) / determinant

            wb = (
                (cy - ay) * (x - cx)
                + (ax - cx) * (y - cy)
            ) / determinant

            wc = 1.0 - wa - wb

            if min(wa, wb, wc) >= -tol:

                result = (
                    wa * values[a]
                    + wb * values[b]
                    + wc * values[c]
                )

                return max(0.0, min(1.0, result))

        raise ValueError(
            "Aucun triangle ne couvre le point demandé."
        )

    # --------------------------------------------------
    # INFORMATIONS DE LA FONCTION
    # --------------------------------------------------

    return fuzzy_func, {
        "type": "asymétrique triangulée (code à 5 chiffres)",
        "code": code,
        "domaine": "[0,1]²",
        "algorithme": "Interpolation barycentrique linéaire sur Delaunay",
        "triangles": len(triangles),
        "points_clés": {
            "(0,1)": v1,
            "(0.5,0.5)": v2,
            "(0.5,1)": v3,
            "(1,0)": v4,
            "(1,0.5)": v5,
            "(0,0)": 0.0,
            "(1,1)": 1.0
        },
        "continuite": "Continue sur le carré unité",
        "monotonie": True,
        "derivatives": derivatives,
        "bornes": "[0,1] garanties par interpolation convexe"
    }

# --- Sélecteur des fonctions d'agrégation ---
def is_symmetric_aggregation_code(code):
    """Détermine la symétrie selon le format du code.

    - 3 chiffres : code symétrique historique.
    - 4 chiffres : ancien format asymétrique/symétrique.
    - 5 chiffres : comparaison des deux paires de points inversés
      (Q1 == Q4 et Q3 == Q5), conformément au dialogue actuel.
    """
    if not isinstance(code, str) or not code.isdigit():
        raise ValueError("Le code d'agrégation doit être une chaîne numérique.")
    if any(char not in "01234" for char in code):
        raise ValueError("Les chiffres autorisés dans un code sont 0 à 4.")
    if len(code) == 3:
        return True
    if len(code) == 4:
        return code[0] == code[3]
    if len(code) == 5:
        return code[0] == code[3] and code[2] == code[4]
    raise ValueError("Le code doit comporter 3, 4 ou 5 chiffres.")


def get_aggregation_function(code, method="historical"):
    """Construit l'opérateur correspondant au code et à la famille choisie.

    method='historical' reproduit le comportement historique.
    method='improved' utilise les six fonctions _new lorsqu'elles existent,
    et la triangulation Delaunay pour les autres codes symétriques.
    Les codes asymétriques à 5 chiffres utilisent le générateur Delaunay,
    comme dans le traitement vectoriel actuel.

    Le retour reste une fonction scalaire : le moteur raster l'applique
    ensuite pixel par pixel à ses tableaux NumPy.
    """
    if method not in ("historical", "improved"):
        raise ValueError("Famille d'opérateurs inconnue : %s" % method)

    is_symmetric = is_symmetric_aggregation_code(code)
    code3 = code[:3]

    if not is_symmetric:
        # Le raster réutilise exactement le générateur employé par le vectoriel.
        from .fuzzyaggregate_dialog import generate_asymmetric_function as vector_generate_asymmetric_function
        func, _params = vector_generate_asymmetric_function(code)
        return func

    if code3 not in agg_functions:
        raise ValueError("Code d'opérateur symétrique inconnu : %s" % code3)

    if method == "historical":
        return agg_functions[code3]

    # Même règle que dans FuzzyAggregateDialog : les six codes concernés
    # utilisent leur fonction améliorée ; les autres sont triangulés.
    from .fuzzy_new_functions import NEW_SYMMETRIC_FUNCTIONS
    if code3 in NEW_SYMMETRIC_FUNCTIONS:
        return NEW_SYMMETRIC_FUNCTIONS[code3]

    # Réutiliser exactement le générateur triangulé employé par le vectoriel.
    # Import local pour éviter toute dépendance circulaire au chargement du plugin.
    from .fuzzyaggregate_dialog import generate_triangular_from_code
    func, _params = generate_triangular_from_code(
        code3, symmetric=True, base_function=agg_functions[code3]
    )
    return func

