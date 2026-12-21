"""Fonctions améliorées pour les six agrégateurs symétriques problématiques.

Les grilles 030, 100, 200, 300 et 310 sont issues du prototype LP :
- ancres définies par les trois chiffres du code ;
- valeurs comprises dans [0, 1] ; monotonie sur les deux axes ; symétrie ;
- lissage L1 des secondes différences ; interpolation bilinéaire à l’exécution.
La fonction 210_new reste la fonction polynomiale déjà validée dans le plugin.
Ce module ne dépend que de la bibliothèque standard.
"""
import base64
import math
import struct
import zlib

_N = 41
_GRIDS_B64 = {
    '030': (
        'eNrNl89vFGUYx0cJ/lgxJDISDbhFIc2uKBg2IGLnnQKhW7BCW8GmMkAJsq3l15ZSWnah5bJX98Bp99rKxWQvHlwOXuhBTbbxYrKJ'
        '4cAe9OASL9geiAe/n9fZ/2Am8fAG+kJmPvP9Pt/neeo4jrPSGOhZaTR6qpU3Pf3dc5y7XrVS8TKZ7/Rzw8vl/tCdY1YaG4z+j8nl'
        'uk0mkzGO06u7Ad2N6i6nu2nd3dWf9/Tzfd0/0L83dPdYd0911vl6hp/LbfYdZ5tfraR9PUd3Pbrr092g7kZ1d0F3l3V3U3d3ffjc'
        '2o89rYLr1ZNHvPLDGbHd87pK33qJ5rK3lnrktQp/i/MFE5RfM8P1pOlvvWu8xId652GTDk6YrtJp49bGTaIZF2PD8gXlQ15zMe+l'
        'g7J47ntL+R/E9qtY214t+5zV8MnQG+LYLq7d4jwgjj5Tag+ZpfwZs7w6YVqFG7Ew4i/6wVd0v5Z2i/L5gVh/0f3vXn/rmfdk6CU9'
        'f5MpukmxpMSZkZ5GDEfFdVLM58yUN2nqyZm4vLb+oh98T4bqtgZr2ZbuV8W5XgwbbR2iYdHdJT33y/dDtha9xIipZc/L70tGz4mF'
        'kXxQf/iLfvDpmbp7qrPOeqxn6j3b9M60zYqeaX3WM21e9EzdXdbdzZi8rth8UH/4i37wBeXnpc0r8tJVvb1ls0wdomEte1DeHtM7'
        'PzNrqUAeX5S+V6XpbCyM9BfySz6oP/xFP/gSzU1i2CrOHXrXe2LZK15Pnh4R03FxfK66PCu2cfFfU7Zn48q17S/kl3xQf/iLfvBR'
        'g12lndZjskwdoiF5xmdqkUwrc9J4LhZG+jP9j/5CfskH9Ye/6AdfUN6j930kjl5plZV2x6XlKb0/0DdcEPukmKfEOhdTZhxDf0Y7'
        '+gv5JR/UH/6iH3zMFHJClqlDNHScMTtfyAszplq5FZPXG+z8oD/T//CW/JIP6g9/0Q++tdSA9ditjdi+TZ7xebh+1fbvKa8QVw+3'
        '8w02+jP9D+3IL/mg/vAX/eCjH5Jl6hAN6YvUIr2xv1WIqR677fxFN+YHbPQ/+gv5JR/UH/6iH3zNxTHbb6qVr2zPCcrXbd/pKhVj'
        '6j0Zux/gKfMN3fAVNvoL2pEP6g9/0Q8+PKYO0RCfyfRa6nZMmem1+wtczF88ZX6gG/0PNvJLPqg//EU/+Bwnb7PCfCEvK43bcc1r'
        'u1+hF/sB9QYXntKf0Y3+AhvaUX/4i37wUYdoSC0u5e/ElJlRu//hI/sLTOiFn8wPuOh/6EZ+YaP+8Bf94CPP+Fx052PKTM7up7Cw'
        'X6ETPGjFfIOJ/oxmcKEb+YANf9EPPjQcrs/HlJlpuz/zfvY/GNAHDuYvLMwPeNALJvILF/UHG/rBlw4W4trNTNQneh3vmajPUv4b'
        'efC9auRn6f1IvH/JD8dfyr/sa6b5bm2LGHb4pfb7vvqev5bq9WvZo2Ia9pUNv7n4pV9+eMXvb3Xq8b6J+sC3vPqTauM31UVbWv6j'
        '2nlRbBt9zVx/efU/Dae8PeI4IK7D4hwQ90l9xxm/6OZ85dNPB7Nhrh+YqA/6wReU/1T9PtPdeunyqnR7Xe9Piq1b2uySpvvEYsTZ'
        'Jz1PyNMRcZ0T87i+55qfaM529kcT9cFf9INP+6itQe2j0mqr3rtdDDttHaKh5pqYj4l/yNaiep90npDfeWk+F2bmsYn6UH/4i37w'
        'OY4rpi3S7h3r8UrjA93t151vs1KtfGp9dpzA5iWXm9TdlO7mwsw8NVEf8kH94S/6wVdqvy1tUvJyt/zeZ7NMHaLh8uqgvB0R21lf'
        's0NaX5K+16XprZBxXeSH/JIP6g9/0Q++/tYuMewV58fS6aBYsuI9Lk9PiukLcY/p28bFdkX80/rGW50dN/JDfyG/5IP6w1/0g48a'
        '1M5sPSbL1CEakmd8phbJtGaKNC6EvWdz5If+R38hv+SD+sNf9IOv1D4ink/EMSitTkm70/qmMX3LRX3DpNjzYp4RayHMzLbID/0Z'
        '7egv5Jd8UH/4i37wMVPICVmmDtHQcSbsfCEvzJhMphj2x3Tkh/lBf6b/4S35JR/UH/6iH3z15Kj1uPzwvO3b5BmfvcS07d9urdjZ'
        'wyM/zDfY6M/0P7Qjv+SD+sNf9IOPfkiWqUM0pC9Si/RG7S1hZnoiP8xfdGN+wEb/o7+QX/JB/eEv+sHXKkzYfpPJXLM9p9SesX2n'
        'uXg7zExf5If9AE+Zb+iGr7DRX9COfFB/+It+8OExdYiG+Eym68k7YWYGIz/sL3Axf/GU+YFu9D/YyC/5oP7wF/3gc5wbNivMF/JS'
        'rdzp/K4Q+WG/Qi/2A+oNLjylP6Mb/QU2tKP+8Bf94KMO0ZBa1O4cZuZC5If9Dx/ZX2BCL/xkfsBF/0M38gsb9Ye/6AcfecbnoDwf'
        'ZuZy5If9FBb2K3SCB62YbzDRn9EMLnQjH7DhL/rBh4ZeYiHMzM3ID/sz72f/gwF94GD+wsL8gAe9YCK/cFF/sKEffF2lhc7vM//7'
        '8y+xhIdz'
    ),
    '100': (
        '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'
    ),
    '200': (
        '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'
    ),
    '300': (
        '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'
    ),
    '310': (
        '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'
        'FudDzl/MLXF+EPNzzCmrmrli6//9+R9yeE+f'
    ),
}

def _decode_grid(code):
    encoded = "".join(_GRIDS_B64[code])
    raw = zlib.decompress(base64.b64decode(encoded))
    values = struct.unpack("<" + "f" * (_N * _N), raw)
    return values

def _interpolator(code):
    values = _decode_grid(code)
    def evaluate(a, b):
        a = float(a); b = float(b)
        if not (math.isfinite(a) and math.isfinite(b)):
            raise ValueError("A et B doivent être des nombres finis.")
        tol = 1e-12
        if a < -tol or a > 1.0 + tol or b < -tol or b > 1.0 + tol:
            raise ValueError("A et B doivent appartenir à [0, 1].")
        a = min(1.0, max(0.0, a)); b = min(1.0, max(0.0, b))
        u = a * (_N - 1); v = b * (_N - 1)
        i = min(int(u), _N - 2); j = min(int(v), _N - 2)
        dx = u - i; dy = v - j
        def at(ii, jj): return values[ii * _N + jj]
        z00 = at(i, j); z10 = at(i + 1, j)
        z01 = at(i, j + 1); z11 = at(i + 1, j + 1)
        result = ((1-dx)*(1-dy)*z00 + dx*(1-dy)*z10 +
                  (1-dx)*dy*z01 + dx*dy*z11)
        return min(1.0, max(0.0, result))
    return evaluate


_FUNCTIONS = {code: _interpolator(code) for code in _GRIDS_B64}


def fuzzy_030_new(a, b):
    """Version améliorée du code 030, grille monotone et symétrique."""
    return _FUNCTIONS['030'](a, b)

def fuzzy_100_new(a, b):
    """Version améliorée du code 100, grille monotone et symétrique."""
    return _FUNCTIONS['100'](a, b)

def fuzzy_200_new(a, b):
    """Version améliorée du code 200, grille monotone et symétrique."""
    return _FUNCTIONS['200'](a, b)

def fuzzy_300_new(a, b):
    """Version améliorée du code 300, grille monotone et symétrique."""
    return _FUNCTIONS['300'](a, b)

def fuzzy_310_new(a, b):
    """Version améliorée du code 310, grille monotone et symétrique."""
    return _FUNCTIONS['310'](a, b)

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

NEW_SYMMETRIC_FUNCTIONS = {
    '030': fuzzy_030_new,
    '100': fuzzy_100_new,
    '200': fuzzy_200_new,
    '300': fuzzy_300_new,
    '310': fuzzy_310_new,
    '210': fuzzy_210_new,
}
