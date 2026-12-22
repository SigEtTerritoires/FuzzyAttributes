# -*- coding: utf-8 -*-
"""Dialogue du Laboratoire des agrégateurs de FuzzyAttributes."""

import os
import math

from qgis.PyQt import uic
from qgis.PyQt.QtCore import Qt, QPointF
from qgis.PyQt.QtGui import QColor, QPainter, QPen, QPolygonF
from qgis.PyQt.QtWidgets import QDialog, QTableWidgetItem, QWidget, QVBoxLayout, QTabWidget, QHBoxLayout, QLabel, QComboBox, QScrollArea, QSizePolicy, QPushButton, QInputDialog
from qgis.PyQt.QtGui import QGuiApplication

from . import fuzzy_functions




# Expressions mathématiques des 50 opérateurs historiques.
# Catalogue documentaire : il ne modifie jamais les fonctions de calcul.
HISTORICAL_OPERATOR_FORMULAS = {
    "000": ('F(A,B) = min(1, A + B)', ''),
    "010": ('F(A,B) = A + B − AB', ''),
    "020": ('F(A,B) = max(A, B)', ''),
    "030": ('F(A,B) = AB + |A − B|', ''),
    "040": ('F(A,B) = max(0, AB + |A − B| − q)', 'avec q = (1 − A)(1 − B).'),
    "100": ('F(A,B) = √c + q', 'avec c = min(1, max(0, A + B − 0,5)) et q = (1 − A)(1 − B).'),
    "110": ('F(A,B) = √c', 'avec c = min(1, max(0, A + B − 0,5)).'),
    "111": ('F(A,B) = √((A + B) / 2)', ''),
    "120": ('F(A,B) = max(0, √c − q)', 'avec c = min(1, max(0, A + B − 0,5)) et q = (1 − A)(1 − B).'),
    "121": ('F(A,B) = médiane(A, B, 0,75)', ''),
    "130": ('F(A,B) = max(0, √c − 2q)', 'avec c = min(1, max(0, A + B − 0,5)) et q = (1 − A)(1 − B).'),
    "131": ('F(A,B) = max(0, médiane(A, B, 0,75) − q)', 'avec q = (1 − A)(1 − B).'),
    "140": ('F(A,B) = max(0, √c − 3q)', 'avec c = min(1, max(0, A + B − 0,5)) et q = (1 − A)(1 − B).'),
    "141": ('F(A,B) = √(max(0, (A + B)/2 − 3q))', 'avec q = (1 − A)(1 − B).'),
    "200": ('F(A,B) = min(1, σ₀,₅ + 2q)', 'avec q = (1 − A)(1 − B) et σ₀,₅ défini ci-dessous.'),
    "210": ('F(A,B) = min(1, σ₀,₅ + q)', 'avec q = (1 − A)(1 − B) et σ₀,₅ défini ci-dessous.'),
    "211": ('F(A,B) = médiane(A², B², 0,5)', ''),
    "220": ('F(A,B) = σ₀,₅', 'σ₀,₅ = 0,5 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul.'),
    "221": ('F(A,B) = (A + B) / 2', ''),
    "222": ('F(A,B) = médiane(A, B, 0,5)', ''),
    "230": ('F(A,B) = max(0, σ₀,₅ − q)', "avec q = (1 − A)(1 − B) et σ₀,₅ défini comme pour l'opérateur 220."),
    "231": ('F(A,B) = AB + |A − B| / 2', ''),
    "232": ('F(A,B) = max(0, médiane(A, B, 0,5) − q)', 'avec q = (1 − A)(1 − B).'),
    "240": ('F(A,B) = max(0, σ₀,₂₅ − 2q)', 'avec q = (1 − A)(1 − B) et σ₀,₂₅ défini ci-dessous.'),
    "241": ('F(A,B) = max(0, AB + |A − B|/2 − q)', 'avec q = (1 − A)(1 − B).'),
    "242": ('F(A,B) = max(0, médiane(A, B, 0,5) − 2q)', 'avec q = (1 − A)(1 − B).'),
    "300": ('F(A,B) = min(1, σ₀,₂₅ + 2q)', "avec q = (1 − A)(1 − B) et σ₀,₂₅ défini comme pour l'opérateur 320."),
    "310": ('F(A,B) = σ₀,₂₅ + q', "avec q = (1 − A)(1 − B) et σ₀,₂₅ défini comme pour l'opérateur 320."),
    "311": ('F(A,B) = médiane(A², B², 0,25)', ''),
    "320": ('F(A,B) = σ₀,₂₅', 'σ₀,₂₅ = 0,25 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul.'),
    "321": ('F(A,B) = max(0, médiane(A², B², 0,25) − q)', 'avec q = (1 − A)(1 − B).'),
    "322": ('F(A,B) = médiane(A, B, 0,25)', ''),
    "330": ('F(A,B) = max(0, σ₀,₂₅ − q)', "avec q = (1 − A)(1 − B) et σ₀,₂₅ défini comme pour l'opérateur 320."),
    "331": ('F(A,B) = min(1, max(0, A + B − 0,75))', ''),
    "332": ('F(A,B) = max(0,25, A + B − 1)', ''),
    "340": ('F(A,B) = max(0, σ₀,₂₅ − 2q)', "avec q = (1 − A)(1 − B) et σ₀,₂₅ défini comme pour l'opérateur 320."),
    "341": ('F(A,B) = max(0, min(1, A + B − 0,75) − q)', 'avec q = (1 − A)(1 − B).'),
    "342": ('F(A,B) = max(0, max(0,25, A + B − 1) − q)', 'avec q = (1 − A)(1 − B).'),
    "400": ('F(A,B) = min(1, A + B − |A − B|)', ''),
    "410": ('F(A,B) = min(1, √(2AB))', ''),
    "411": ('F(A,B) = min(√A, √B)', ''),
    "420": ('F(A,B) = σ₀', 'σ₀ = 0 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul.'),
    "421": ('F(A,B) = √(AB)', ''),
    "422": ('F(A,B) = min(A, B)', ''),
    "430": ('F(A,B) = max(0, σ₀ − q)', "avec q = (1 − A)(1 − B) et σ₀ défini comme pour l'opérateur 420."),
    "431": ('F(A,B) = max(0, √(AB) − q)', 'avec q = (1 − A)(1 − B).'),
    "432": ('F(A,B) = AB', ''),
    "440": ('F(A,B) = min(1, max(0, 2(A + B − 1)))', ''),
    "441": ('F(A,B) = √(max(0, A + B − 1))', ''),
    "442": ('F(A,B) = max(0, A + B − 1)', ''),
}

def _value_color(value):
    """Palette continue bleu-cyan-vert-jaune-rouge pour une valeur entre 0 et 1."""
    stops = [
        (0.00, (36, 82, 190)),
        (0.25, (25, 170, 205)),
        (0.50, (45, 165, 85)),
        (0.75, (238, 215, 45)),
        (1.00, (198, 42, 48)),
    ]
    value = max(0.0, min(1.0, float(value)))
    for idx in range(len(stops) - 1):
        p0, c0 = stops[idx]
        p1, c1 = stops[idx + 1]
        if p0 <= value <= p1:
            t = (value - p0) / (p1 - p0)
            return QColor(*[int(c0[k] + (c1[k] - c0[k]) * t) for k in range(3)])
    return QColor(*stops[-1][1])


class Surface3DWidget(QWidget):
    """Surface 3D QPainter avec axes gradués et rotation à la souris."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(300, 220)
        self.setMaximumHeight(420)
        self.setMouseTracking(True)
        self.azimuth = -48.0
        self.elevation = 32.0
        self._last_pos = None
        self._function = fuzzy_functions.fuzzy_210_new
        self.setToolTip(self.tr("Cliquer-glisser pour tourner la surface."))

    def setFunction(self, func):
        self._function = func
        self.update()

    def mousePressEvent(self, event):
        self._last_pos = event.pos()

    def mouseMoveEvent(self, event):
        if self._last_pos is not None:
            delta = event.pos() - self._last_pos
            self.azimuth += float(delta.x()) * 0.65
            self.elevation = max(12.0, min(78.0, self.elevation + float(delta.y()) * 0.45))
            self._last_pos = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        self._last_pos = None

    def _project(self, x, y, z, cx, cy, scale):
        import math
        az = math.radians(self.azimuth)
        el = math.radians(self.elevation)
        xx = (x - 0.5) * math.cos(az) - (y - 0.5) * math.sin(az)
        yy = (x - 0.5) * math.sin(az) + (y - 0.5) * math.cos(az)
        zz = z - 0.5
        vertical = yy * math.sin(el) + zz * math.cos(el)
        depth = yy * math.cos(el) + zz * math.sin(el)
        return QPointF(cx + xx * scale, cy - vertical * scale), depth

    def paintEvent(self, event):
        painter = QPainter(self)
        antialias = QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing
        painter.setRenderHint(antialias)
        painter.fillRect(self.rect(), QColor("#ffffff"))

        w, h = self.width(), self.height()

        # Ajustement automatique du cadrage : on calcule l'emprise projetée
        # du cube unité (qui contient toute la surface et les trois axes),
        # puis on adapte l'échelle et le centre à la zone réellement disponible.
        # Une marge supplémentaire laisse respirer les graduations et les labels.
        corners = [
            self._project(x, y, z, 0.0, 0.0, 1.0)[0]
            for x in (0.0, 1.0)
            for y in (0.0, 1.0)
            for z in (0.0, 1.0)
        ]
        min_x = min(point.x() for point in corners)
        max_x = max(point.x() for point in corners)
        min_y = min(point.y() for point in corners)
        max_y = max(point.y() for point in corners)
        margin_x, margin_top, margin_bottom = 58.0, 48.0, 58.0
        available_w = max(1.0, w - 2.0 * margin_x)
        available_h = max(1.0, h - margin_top - margin_bottom)
        extent_w = max(1.0, max_x - min_x)
        extent_h = max(1.0, max_y - min_y)
        scale = min(available_w / extent_w, available_h / extent_h)
        cx = (w - (min_x + max_x) * scale) / 2.0
        cy = margin_top + (available_h - extent_h * scale) / 2.0 - min_y * scale
        n = 20
        values = {}
        vertices = {}

        for i in range(n + 1):
            x = i / n
            for j in range(n + 1):
                y = j / n
                try:
                    z = max(0.0, min(1.0, float(self._function(x, y))))
                except Exception:
                    z = 0.0
                values[(i, j)] = z
                vertices[(i, j)] = self._project(x, y, z, cx, cy, scale)

        faces = []
        for i in range(n):
            for j in range(n):
                for tri in (((i, j), (i + 1, j), (i + 1, j + 1)),
                            ((i, j), (i + 1, j + 1), (i, j + 1))):
                    pts = [vertices[k][0] for k in tri]
                    depth = sum(vertices[k][1] for k in tri) / 3.0
                    zmean = sum(values[k] for k in tri) / 3.0
                    faces.append((depth, zmean, pts))
        faces.sort(key=lambda item: item[0])

        for depth, zmean, pts in faces:
            painter.setPen(QPen(QColor(35, 55, 75, 90), 0.45))
            painter.setBrush(_value_color(zmean))
            painter.drawPolygon(QPolygonF(pts))

        # Repère 3D : axes A, B et Z, chacun gradué de 0 à 1.
        origin = self._project(0, 0, 0, cx, cy, scale)[0]
        end_a = self._project(1, 0, 0, cx, cy, scale)[0]
        end_b = self._project(0, 1, 0, cx, cy, scale)[0]
        end_z = self._project(0, 0, 1, cx, cy, scale)[0]
        axis_pen = QPen(QColor("#263238"), 1.4)
        painter.setPen(axis_pen)
        painter.drawLine(origin, end_a)
        painter.drawLine(origin, end_b)
        painter.drawLine(origin, end_z)

        for k in range(6):
            t = k / 5.0
            pa = self._project(t, 0, 0, cx, cy, scale)[0]
            pb = self._project(0, t, 0, cx, cy, scale)[0]
            pz = self._project(0, 0, t, cx, cy, scale)[0]
            painter.drawLine(int(pa.x()) - 2, int(pa.y()) - 2, int(pa.x()) + 2, int(pa.y()) + 2)
            painter.drawLine(int(pb.x()) - 2, int(pb.y()) - 2, int(pb.x()) + 2, int(pb.y()) + 2)
            painter.drawLine(int(pz.x()) - 3, int(pz.y()), int(pz.x()) + 3, int(pz.y()))
            painter.drawText(int(pa.x()) - 8, int(pa.y()) + 17, f"{t:.1f}")
            painter.drawText(int(pb.x()) + 4, int(pb.y()) + 13, f"{t:.1f}")
            painter.drawText(int(pz.x()) - 28, int(pz.y()) + 4, f"{t:.1f}")

        painter.drawText(int(end_a.x()) - 4, int(end_a.y()) + 34, self.tr("A"))
        painter.drawText(int(end_b.x()) + 18, int(end_b.y()) + 17, self.tr("B"))
        painter.drawText(int(end_z.x()) - 18, int(end_z.y()) - 10, self.tr("Résultat"))
        painter.drawText(12, 22, self.tr("Surface d'agrégation 3D"))
        painter.drawText(max(12, w - 165), 22, self.tr("Cliquer-glisser pour tourner"))
        painter.end()


class Surface2DWidget(QWidget):
    """Carte 2D de la fonction : A et B en axes, couleur = résultat."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(300, 220)
        self.setMaximumHeight(420)
        self._function = fuzzy_functions.fuzzy_210_new

    def setFunction(self, func):
        self._function = func
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        antialias = QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing
        painter.setRenderHint(antialias)
        painter.fillRect(self.rect(), QColor("#ffffff"))

        w, h = self.width(), self.height()
        left, top, right, bottom = 58, 34, w - 24, h - 52
        plot_w, plot_h = max(1, right - left), max(1, bottom - top)
        n = 50
        cell_w, cell_h = plot_w / n, plot_h / n

        # B augmente vers le haut ; A augmente vers la droite.
        for i in range(n):
            a = (i + 0.5) / n
            for j in range(n):
                b = 1.0 - (j + 0.5) / n
                try:
                    value = float(self._function(a, b))
                except Exception:
                    value = 0.0
                rect_x = left + i * cell_w
                rect_y = top + j * cell_h
                painter.fillRect(
                    int(rect_x), int(rect_y),
                    max(1, int(cell_w + 1)), max(1, int(cell_h + 1)),
                    _value_color(value)
                )

        painter.setPen(QPen(QColor("#263238"), 1.2))
        painter.drawRect(left, top, plot_w, plot_h)
        for k in range(6):
            t = k / 5.0
            x = left + t * plot_w
            y = bottom - t * plot_h
            painter.drawLine(int(x), bottom, int(x), bottom + 5)
            painter.drawLine(left - 5, int(y), left, int(y))
            painter.drawText(int(x) - 10, bottom + 21, f"{t:.1f}")
            painter.drawText(18, int(y) + 5, f"{t:.1f}")

        painter.drawText(int(left + plot_w / 2 - 5), int(h - 8), self.tr("A"))
        painter.drawText(18, 20, self.tr("B"))
        painter.drawText(int(left), 20, self.tr("Carte 2D : couleur = résultat (0–1)"))

        # Barre de légende de 0 à 1.
        legend_x, legend_y, legend_w, legend_h = max(left + 8, right - 190), top + 8, 170, 12
        for i in range(legend_w):
            painter.fillRect(legend_x + i, legend_y, 1, legend_h, _value_color(i / max(1, legend_w - 1)))
        painter.setPen(QPen(QColor("#263238")))
        painter.drawRect(legend_x, legend_y, legend_w, legend_h)
        painter.drawText(int(legend_x), int(legend_y + 28), "0")
        painter.drawText(int(legend_x + legend_w - 8), int(legend_y + 28), "1")
        painter.end()


class Difference2DWidget(QWidget):
    """Carte des écarts absolus entre deux fonctions d'agrégation."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(300, 220)
        self.setMaximumHeight(320)
        self.func_a = fuzzy_functions.fuzzy_210_new
        self.func_b = fuzzy_functions.fuzzy_210

    def setFunctions(self, func_a, func_b):
        self.func_a = func_a
        self.func_b = func_b
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        antialias = QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing
        painter.setRenderHint(antialias)
        painter.fillRect(self.rect(), QColor("#ffffff"))

        w, h = self.width(), self.height()
        left, top, right, bottom = 58, 36, w - 24, h - 54
        plot_w, plot_h = max(1, right-left), max(1, bottom-top)
        n = 50
        cw, ch = plot_w/n, plot_h/n

        for i in range(n):
            a=(i+0.5)/n
            for j in range(n):
                b=1.0-(j+0.5)/n
                try:
                    va=float(self.func_a(a,b))
                    vb=float(self.func_b(a,b))
                    d=min(1.0, abs(va-vb))
                except Exception:
                    d=1.0
                # Écart nul = blanc/bleu très clair ; écart élevé = rouge.
                color=QColor(int(245-35*d), int(248-205*d), int(255-215*d))
                painter.fillRect(int(left+i*cw), int(top+j*ch),
                                 max(1,int(cw+1)), max(1,int(ch+1)), color)

        painter.setPen(QPen(QColor("#263238"),1.2))
        painter.drawRect(left,top,plot_w,plot_h)
        for k in range(6):
            t=k/5.0
            x=left+t*plot_w
            y=bottom-t*plot_h
            painter.drawLine(int(x),bottom,int(x),bottom+5)
            painter.drawLine(left-5,int(y),left,int(y))
            painter.drawText(int(x)-10,bottom+21,f"{t:.1f}")
            painter.drawText(18,int(y)+5,f"{t:.1f}")
        painter.drawText(int(left+plot_w/2-5),int(h-8),self.tr("A"))
        painter.drawText(18,20,self.tr("B"))
        painter.drawText(int(left),20,self.tr("Carte des écarts absolus (0–1)"))
        painter.end()


FORM_CLASS, _ = uic.loadUiType(
    os.path.join(os.path.dirname(__file__), "fuzzy_lab_dialog.ui")
)


class FuzzyLabDialog(QDialog, FORM_CLASS):
    """Environnement indépendant de test des opérateurs d'agrégation."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        # Texte d'aide d'origine pour les opérateurs à trois chiffres.
        self._operator_help_default = self.labelOperatorHelp.text()

        # Ajout ciblé du sélecteur d'opérateurs asymétriques : le fichier UI
        # reste compatible avec les versions précédentes du dialogue.
        self.buttonAddAsymmetric = QPushButton(self.tr("Tester un code asymétrique à 5 chiffres"), self.groupParameters)
        self.formLayout.addRow(self.buttonAddAsymmetric)
        self.buttonAddAsymmetric.clicked.connect(self._prompt_asymmetric_code)
        self.asymmetric_functions = {}

        # V5.3 : la zone centrale défile si son contenu dépasse la hauteur
        # disponible. Le pied de fenêtre et le bouton Fermer restent visibles.
        # La taille minimale est adaptée à l'écran (y compris les petits écrans).
        self.setSizeGripEnabled(True)
        screen = self.screen() if hasattr(self, "screen") else None
        if screen is None:
            screen = QGuiApplication.primaryScreen()
        available = screen.availableGeometry() if screen is not None else None

        min_width = min(760, available.width()) if available is not None else 760
        min_height = min(450, available.height()) if available is not None else 450
        self.setMinimumSize(min_width, min_height)

        if available is not None:
            initial_width = min(1300, max(min_width, int(available.width() * 0.90)))
            initial_height = min(900, max(min_height, int(available.height() * 0.88)))
            initial_width = min(initial_width, available.width())
            initial_height = min(initial_height, available.height())
            self.resize(initial_width, initial_height)
            frame = self.frameGeometry()
            frame.moveCenter(available.center())
            self.move(frame.topLeft())
        else:
            self.resize(1000, 700)

        # Le cadre principal reste fixe dans le dialogue : seuls les résultats
        # défilent. Les paramètres à gauche, le pied de fenêtre et Fermer
        # restent donc toujours accessibles, même sur un écran peu haut.
        self.mainFrame.setMinimumSize(0, 0)
        self.mainFrame.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )
        self.groupParameters.setMinimumWidth(240)

        # Retirer groupResults du layout AVANT de le transférer à QScrollArea.
        # setWidget() change son parent et Qt le retire automatiquement de son
        # ancien layout : l'index doit donc être mémorisé avant cet appel.
        main_horizontal = self.horizontalLayout
        results_index = main_horizontal.indexOf(self.groupResults)
        if results_index < 0:
            raise RuntimeError(
                "Impossible de retrouver groupResults dans le layout principal."
            )
        main_horizontal.takeAt(results_index)

        results_scroll = QScrollArea(self.mainFrame)
        results_scroll.setObjectName("resultsScrollArea")
        results_scroll.setWidgetResizable(True)
        results_scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        results_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        results_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.groupResults.setMinimumSize(0, 0)
        self.groupResults.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
        )
        results_scroll.setWidget(self.groupResults)
        main_horizontal.insertWidget(results_index, results_scroll, 1)

        # Le cadre principal occupe l'espace restant entre l'en-tête et le pied.
        self.verticalLayout.setStretch(2, 1)

        self.surfaceTabs = QTabWidget(self)
        self.surface3D = Surface3DWidget(self)
        self.surface2D = Surface2DWidget(self)
        self.surfaceTabs.addTab(self.surface3D, self.tr("Surface 3D"))
        self.surfaceTabs.addTab(self.surface2D, self.tr("Carte 2D"))

        self.comparePage = QWidget()
        self.compareLayout = QVBoxLayout(self.comparePage)
        self.compareSelectorsLayout = QHBoxLayout()
        self.comboCompareA = QComboBox(self.comparePage)
        self.comboCompareB = QComboBox(self.comparePage)
        self.compareSelectorsLayout.addWidget(QLabel(self.tr("Agrégateur A :"), self.comparePage))
        self.compareSelectorsLayout.addWidget(self.comboCompareA)
        self.compareSelectorsLayout.addWidget(QLabel(self.tr("Agrégateur B :"), self.comparePage))
        self.compareSelectorsLayout.addWidget(self.comboCompareB)
        self.compareLayout.addLayout(self.compareSelectorsLayout)

        # Deux surfaces QPainter indépendantes : même point de vue initial,
        # mais chaque surface conserve sa propre rotation à la souris.
        self.compareSurfacesLayout = QHBoxLayout()
        self.compareSurfacePanelA = QWidget(self.comparePage)
        self.compareSurfacePanelB = QWidget(self.comparePage)
        self.compareSurfaceLayoutA = QVBoxLayout(self.compareSurfacePanelA)
        self.compareSurfaceLayoutB = QVBoxLayout(self.compareSurfacePanelB)
        self.labelSurfaceA = QLabel(self.tr("Agrégateur A — 210_new"), self.compareSurfacePanelA)
        self.labelSurfaceB = QLabel(self.tr("Agrégateur B — 210"), self.compareSurfacePanelB)
        self.labelSurfaceA.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        self.labelSurfaceB.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        self.compareSurfaceA = Surface3DWidget(self.compareSurfacePanelA)
        self.compareSurfaceB = Surface3DWidget(self.compareSurfacePanelB)
        # Les deux surfaces 3D disposent d'une hauteur suffisante pour rester
        # lisibles côte à côte. Le panneau de résultats reste défilant sur
        # les écrans moins hauts.
        for surface in (self.compareSurfaceA, self.compareSurfaceB):
            # Une hauteur plafonnée évite que les graphiques occupent toute
            # la fenêtre ; la largeur reste adaptable pour comparer côte à côte.
            surface.setMinimumSize(300, 220)
            surface.setMaximumHeight(250)
            surface.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        self.compareSurfaceLayoutA.setContentsMargins(6, 4, 6, 4)
        self.compareSurfaceLayoutB.setContentsMargins(6, 4, 6, 4)
        self.compareSurfaceLayoutA.setSpacing(4)
        self.compareSurfaceLayoutB.setSpacing(4)
        self.compareSurfaceLayoutA.addWidget(self.labelSurfaceA)
        self.compareSurfaceLayoutA.addWidget(self.compareSurfaceA, 1)
        self.compareSurfaceLayoutB.addWidget(self.labelSurfaceB)
        self.compareSurfaceLayoutB.addWidget(self.compareSurfaceB, 1)
        self.compareSurfacesLayout.setSpacing(10)
        self.compareSurfacesLayout.addWidget(self.compareSurfacePanelA, 1)
        self.compareSurfacesLayout.addWidget(self.compareSurfacePanelB, 1)
        self.compareLayout.addLayout(self.compareSurfacesLayout, 3)

        # Trois indicateurs séparés : lecture immédiate des écarts entre opérateurs.
        self.compareMetricsLayout = QHBoxLayout()
        self.compareMetricsLayout.setSpacing(8)
        self.metricMax = QLabel(self.comparePage)
        self.metricMean = QLabel(self.comparePage)
        self.metricRmse = QLabel(self.comparePage)
        self.metricLabels = (self.metricMax, self.metricMean, self.metricRmse)
        for metric in self.metricLabels:
            metric.setAlignment(
                Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter
            )
            metric.setMinimumHeight(66)
            metric.setTextFormat(
                Qt.TextFormat.RichText if hasattr(Qt, "TextFormat") else Qt.RichText
            )
            metric.setStyleSheet(
                "QLabel { background: palette(alternate-base); "
                "border: 1px solid palette(mid); border-radius: 5px; "
                "padding: 6px; }"
            )
            self.compareMetricsLayout.addWidget(metric, 1)
        self.compareLayout.addLayout(self.compareMetricsLayout)

        self.labelCompareMetrics = QLabel(self.tr("Écarts calculés sur une grille 41 × 41."), self.comparePage)
        self.labelCompareMetrics.setWordWrap(True)
        self.compareLayout.addWidget(self.labelCompareMetrics)

        self.differenceMap = Difference2DWidget(self.comparePage)
        self.differenceMap.setMinimumSize(300, 220)
        self.differenceMap.setMaximumHeight(300)
        self.differenceMap.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        self.compareLayout.addWidget(self.differenceMap, 2)

        # La page Comparaison est intégrée directement aux onglets ;
        # le défilement vertical est assuré par resultsScrollArea.
        self.surfaceTabs.addTab(self.comparePage, self.tr("Comparaison"))

        self.surfacePlaceholderLayout.setContentsMargins(2, 2, 2, 2)
        self.surfacePlaceholderLayout.addWidget(self.surfaceTabs)
        self.setWindowTitle(self.tr("Laboratoire des agrégateurs — FuzzyAttributes"))

        # Catalogue commun aux deux parties du laboratoire :
        # calcul individuel (Paramètres -> Opérateur) et comparaison.
        # Chaque entrée possède un identifiant distinct, même lorsque le code
        # de base est identique (ex. historical_210 et new_210).
        self.comparison_functions, self.comparison_labels = self._build_comparison_catalog()

        self.operator_functions = dict(self.comparison_functions)
        self.operator_labels = dict(self.comparison_labels)
        self.comboOperator.clear()

        self.comboOperator.addItem(self.tr("— Fonctions historiques —"), None)
        for code in sorted(self.historical_comparison_functions):
            key = f"historical_{code}"
            self.comboOperator.addItem(self.operator_labels[key], key)

        self.comboOperator.insertSeparator(self.comboOperator.count())
        self.comboOperator.addItem(self.tr("— Fonctions améliorées (_new) —"), None)
        for code in sorted(self.new_comparison_functions):
            key = f"new_{code}"
            self.comboOperator.addItem(self.operator_labels[key], key)

        self.comboOperator.insertSeparator(self.comboOperator.count())
        self.comboOperator.addItem(self.tr("— Fonctions triangulées —"), None)
        for code in sorted(self.triangulated_comparison_functions):
            key = f"triangulated_{code}"
            self.comboOperator.addItem(self.operator_labels[key], key)

        self.comboOperator.insertSeparator(self.comboOperator.count())
        self.comboOperator.addItem(self.tr("— Fonctions asymétriques —"), None)

        # Par défaut, le laboratoire démarre sur la fonction améliorée 210_new.
        default_operator_index = self.comboOperator.findData("new_210")
        if default_operator_index >= 0:
            self.comboOperator.setCurrentIndex(default_operator_index)

        # Chaque liste reçoit ses propres éléments et conserve sa sélection
        # indépendamment de l'autre liste.
        for combo in (self.comboCompareA, self.comboCompareB):
            combo.clear()
            combo.addItem(self.tr("— Fonctions historiques —"), None)
            for code in sorted(self.historical_comparison_functions):
                key = f"historical_{code}"
                combo.addItem(self.comparison_labels[key], key)

            combo.insertSeparator(combo.count())
            combo.addItem(self.tr("— Fonctions améliorées (_new) —"), None)
            for code in sorted(self.new_comparison_functions):
                key = f"new_{code}"
                combo.addItem(self.comparison_labels[key], key)

            combo.insertSeparator(combo.count())
            combo.addItem(self.tr("— Fonctions triangulées —"), None)
            for code in sorted(self.triangulated_comparison_functions):
                key = f"triangulated_{code}"
                combo.addItem(self.comparison_labels[key], key)

            combo.insertSeparator(combo.count())
            combo.addItem(self.tr("— Fonctions asymétriques —"), None)

        self.comboCompareA.setCurrentIndex(
            max(0, self.comboCompareA.findData("new_210"))
        )
        self.comboCompareB.setCurrentIndex(
            max(0, self.comboCompareB.findData("historical_210"))
        )
        self.comboCompareA.currentIndexChanged.connect(self.update_comparison)
        self.comboCompareB.currentIndexChanged.connect(self.update_comparison)

        self.buttonCalculate.clicked.connect(self.calculate)
        self.buttonReset.clicked.connect(self.reset_values)
        self.comboOperator.currentIndexChanged.connect(self._on_operator_changed)
        self._update_operator_help()
        self._update_formula_label()
        self.labelResult.setText("—")
        self.labelStatus.setText(self.tr("Saisir A et B, puis cliquer sur Calculer."))
        self.buttonBox.rejected.connect(self.reject)
        self.calculate()

        # Les tailles des widgets sont désormais connues : on applique ici
        # les limites écran pour éviter qu'un sizeHint ne fasse déborder le dialogue.
        if available is not None:
            self.setMaximumSize(available.width(), available.height())
            final_width = min(max(self.minimumWidth(), initial_width), available.width())
            final_height = min(max(self.minimumHeight(), initial_height), available.height())
            self.resize(final_width, final_height)
            final_frame = self.frameGeometry()
            final_frame.moveCenter(available.center())
            self.move(final_frame.topLeft())

    def _build_comparison_catalog(self):
        """Construit le catalogue des 3 familles sans toucher aux fonctions historiques."""
        from .fuzzy_new_functions import NEW_SYMMETRIC_FUNCTIONS

        # Famille 1 : références historiques, utilisées telles quelles.
        # Certaines installations ont conservé 210_new dans agg_functions
        # depuis les premiers tests. Cette entrée n'est pas historique :
        # elle appartient exclusivement à la famille des fonctions améliorées.
        raw_catalog = dict(fuzzy_functions.agg_functions)
        historical = {
            code: function
            for code, function in raw_catalog.items()
            if not (isinstance(code, str) and code.endswith("_new"))
        }

        # Famille 2 : les six fonctions améliorées sont centralisées dans
        # fuzzy_new_functions, y compris 210_new.
        improved = dict(NEW_SYMMETRIC_FUNCTIONS)
        expected_new_codes = {"030", "100", "200", "210", "300", "310"}
        if set(improved) != expected_new_codes:
            raise RuntimeError(
                self.tr("Le catalogue des fonctions _new doit contenir exactement : ")
                + ", ".join(sorted(expected_new_codes))
            )

        # Famille 3 : toutes les fonctions historiques restantes sont proposées
        # en interpolation triangulée. Le nombre dépend du catalogue réellement
        # chargé par l'installation (il peut évoluer sans modifier le laboratoire).
        # On réutilise le générateur Delaunay du moteur, sans le modifier.
        from .fuzzyaggregate_dialog import generate_triangular_from_code

        triangulated = {}
        excluded = expected_new_codes
        historical_codes = set(historical)
        missing = expected_new_codes - historical_codes
        if missing:
            raise RuntimeError(
                self.tr("Codes _new absents du catalogue historique : ")
                + ", ".join(sorted(missing))
            )

        for code in sorted(historical_codes - excluded):
            base_function = historical[code]
            function, _params = generate_triangular_from_code(
                code, symmetric=True, base_function=base_function
            )
            if not callable(function):
                raise RuntimeError(self.tr("La triangulation du code {0} a échoué.").format(code))
            triangulated[code] = function

        expected_triangulated_count = len(historical_codes - excluded)
        if len(triangulated) != expected_triangulated_count:
            raise RuntimeError(
                self.tr("Catalogue de comparaison incomplet : {0} fonctions historiques, "
                        "{1} fonctions améliorées et {2} triangulées ({3} attendues).").format(
                    len(historical),
                    len(improved),
                    len(triangulated),
                    expected_triangulated_count,
                )
            )

        functions = {}
        labels = {}
        for code, function in historical.items():
            key = f"historical_{code}"
            functions[key] = function
            labels[key] = self.tr("{0} — Fonction historique").format(code)
        for code, function in improved.items():
            key = f"new_{code}"
            functions[key] = function
            labels[key] = self.tr("{0}_new — Fonction améliorée").format(code)
        for code, function in triangulated.items():
            key = f"triangulated_{code}"
            functions[key] = function
            labels[key] = self.tr("{0}_tri — Interpolation triangulée").format(code)

        self.historical_comparison_functions = historical
        self.new_comparison_functions = improved
        self.triangulated_comparison_functions = triangulated
        return functions, labels

    def _update_formula_label(self, *_args):
        """Affiche l'expression mathématique de l'opérateur sélectionné."""
        key = self.comboOperator.currentData()

        self.labelFormula.setWordWrap(True)
        self.labelFormula.setTextFormat(
            Qt.TextFormat.RichText if hasattr(Qt, "TextFormat") else Qt.RichText
        )

        if not key:
            self.labelFormula.setText("<i>" + self.tr("Sélectionner un opérateur.") + "</i>")
            return

        if key.startswith("historical_"):
            code = key[len("historical_"):]
            expression, note = HISTORICAL_OPERATOR_FORMULAS.get(
                code, (self.tr("Expression non documentée."), "")
            )
            note_translations = {
                "avec q = (1 − A)(1 − B).": self.tr("avec q = (1 − A)(1 − B)."),
                "avec c = min(1, max(0, A + B − 0,5)) et q = (1 − A)(1 − B).": self.tr("avec c = min(1, max(0, A + B − 0,5)) et q = (1 − A)(1 − B)."),
                "avec c = min(1, max(0, A + B − 0,5)).": self.tr("avec c = min(1, max(0, A + B − 0,5))."),
                "σ₀,₅ = 0,5 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul.": self.tr("σ₀,₅ = 0,5 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul."),
                "avec q = (1 − A)(1 − B) et σ₀,₅ défini ci-dessous.": self.tr("avec q = (1 − A)(1 − B) et σ₀,₅ défini ci-dessous."),
                "avec q = (1 − A)(1 − B) et σ₀,₅ défini comme pour l'opérateur 220.": self.tr("avec q = (1 − A)(1 − B) et σ₀,₅ défini comme pour l'opérateur 220."),
                "avec q = (1 − A)(1 − B) et σ₀,₂₅ défini ci-dessous.": self.tr("avec q = (1 − A)(1 − B) et σ₀,₂₅ défini ci-dessous."),
                "avec q = (1 − A)(1 − B) et σ₀,₂₅ défini comme pour l'opérateur 320.": self.tr("avec q = (1 − A)(1 − B) et σ₀,₂₅ défini comme pour l'opérateur 320."),
                "σ₀,₂₅ = 0,25 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul.": self.tr("σ₀,₂₅ = 0,25 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul."),
                "σ₀ = 0 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul.": self.tr("σ₀ = 0 si A = 0 ou B = 0 ; sinon AB / (1 − A − B + 2AB), avec 0 si le dénominateur est nul."),
                "avec q = (1 − A)(1 − B) et σ₀ défini comme pour l'opérateur 420.": self.tr("avec q = (1 − A)(1 − B) et σ₀ défini comme pour l'opérateur 420."),
            }
            note = note_translations.get(note, note)
            html = (
                f"<div><b>{self.tr('Opérateur historique')} {code}</b></div>"
                f"<div style='font-size:12pt; margin-top:4px'>{expression}</div>"
            )
            if note:
                html += (
                    "<div style='font-size:9pt; color:#555; margin-top:3px'>"
                    + note
                    + "</div>"
                )
        elif key.startswith("new_"):
            code = key[len("new_"):]
            if code == "210":
                expression = (
                    "F(A,B) = max(0, min(1, "
                    "5/6(A+B) + 1/3 AB − 1/3(A<sup>2</sup>+B<sup>2</sup>)))"
                )
                detail = (
                    self.tr("Fonction polynomiale symétrique, avec limitation du résultat à l'intervalle [0,1].")
                )
            else:
                expression = (
                    "F(A,B) = (1−α)(1−β)z<sub>00</sub> "
                    "+ α(1−β)z<sub>10</sub> "
                    "+ (1−α)βz<sub>01</sub> "
                    "+ αβz<sub>11</sub>"
                )
                detail = (
                    self.tr("Interpolation bilinéaire sur la grille 41 × 41. α et β sont les positions relatives de (A,B) dans la cellule ; z00, z10, z01 et z11 sont les valeurs aux quatre sommets de cette cellule. Le résultat est limité à [0,1].")
                )
            html = (
                f"<div><b>{self.tr('Opérateur amélioré')} {code}_new</b></div>"
                f"<div style='font-size:12pt; margin-top:4px'>{expression}</div>"
                f"<div style='font-size:9pt; color:#555; margin-top:3px'>{detail}</div>"
            )
        elif key.startswith("triangulated_"):
            code = key[len("triangulated_"):]
            expression = (
                "F(A,B) = λ<sub>1</sub> f(P<sub>1</sub>) "
                "+ λ<sub>2</sub> f(P<sub>2</sub>) "
                "+ λ<sub>3</sub> f(P<sub>3</sub>)"
            )
            detail = (
                "<div style='font-size:9pt; color:#555; margin-top:5px'>"
                + self.tr("Dans le triangle de Delaunay contenant le point (A,B), les trois sommets sont P<sub>k</sub> = (a<sub>k</sub>, b<sub>k</sub>). Les coefficients barycentriques vérifient λ<sub>1</sub> + λ<sub>2</sub> + λ<sub>3</sub> = 1.")
                + "</div>"
                + "<div style='font-size:9pt; margin-top:5px'>"
                "<b>" + self.tr("Calcul des coefficients :") + "</b><br/>"
                "λ<sub>1</sub> = "
                "[(b<sub>2</sub>−b<sub>3</sub>)(A−a<sub>3</sub>) "
                "+ (a<sub>3</sub>−a<sub>2</sub>)(B−b<sub>3</sub>)] / D<br/>"
                "λ<sub>2</sub> = "
                "[(b<sub>3</sub>−b<sub>1</sub>)(A−a<sub>3</sub>) "
                "+ (a<sub>1</sub>−a<sub>3</sub>)(B−b<sub>3</sub>)] / D<br/>"
                "λ<sub>3</sub> = 1 − λ<sub>1</sub> − λ<sub>2</sub>"
                "</div>"
                "<div style='font-size:9pt; color:#555; margin-top:4px'>"
                "D = (b<sub>2</sub>−b<sub>3</sub>)(a<sub>1</sub>−a<sub>3</sub>) "
                "+ (a<sub>3</sub>−a<sub>2</sub>)(b<sub>1</sub>−b<sub>3</sub>). "
                + self.tr("Le résultat est limité à [0,1].")
                + "</div>"
            )
            html = (
                f"<div><b>{self.tr('Opérateur triangulé')} {code}</b></div>"
                f"<div style='font-size:12pt; margin-top:4px'>{expression}</div>"
                f"{detail}"
            )
        elif key.startswith("asymmetric_"):
            code = key[len("asymmetric_"):]
            expression = (
                "F(A,B) = λ<sub>1</sub>f(P<sub>1</sub>) + "
                "λ<sub>2</sub>f(P<sub>2</sub>) + λ<sub>3</sub>f(P<sub>3</sub>)"
            )
            digit_values = {"0": "1.00", "1": "0.75", "2": "0.50", "3": "0.25", "4": "0.00"}
            anchors = [
                self.tr("F(0,1) = {0}").format(digit_values[code[0]]),
                self.tr("F(0.5,0.5) = {0}").format(digit_values[code[1]]),
                self.tr("F(0.5,1) = {0}").format(digit_values[code[2]]),
                self.tr("F(1,0) = {0}").format(digit_values[code[3]]),
                self.tr("F(1,0.5) = {0}").format(digit_values[code[4]]),
            ]
            detail = (
                self.tr("Interpolation barycentrique sur une triangulation de Delaunay.")
                + "<br/>" + " ; ".join(anchors)
            )
            html = (
                f"<div><b>{self.tr('Opérateur asymétrique')} {code}</b></div>"
                f"<div style='font-size:12pt; margin-top:4px'>{expression}</div>"
                f"<div style='font-size:9pt; color:#555; margin-top:4px'>{detail}</div>"
            )
        else:
            html = "<i>" + self.tr("Opérateur non identifié.") + "</i>"

        self.labelFormula.setText(html)

    def _prompt_asymmetric_code(self):
        """Affiche d'abord l'aide à cinq chiffres, puis demande le code."""
        # L'utilisateur doit connaître la signification du code avant de le saisir.
        # Le sélecteur principal contient encore un opérateur à trois chiffres :
        # on force donc temporairement l'aide asymétrique avant d'ouvrir la boîte.
        self._update_operator_help(force_asymmetric=True)
        self.labelOperatorHelp.repaint()

        code, accepted = QInputDialog.getText(
            self, self.tr("Ajouter un opérateur asymétrique"),
            self.tr("Code asymétrique à cinq chiffres (0 à 4) :")
        )
        if not accepted:
            # En cas d'annulation, rétablir l'aide correspondant à l'opérateur
            # qui reste sélectionné dans le laboratoire.
            self._update_operator_help()
            return
        code = str(code).strip()
        if len(code) != 5 or not code.isdigit() or any(c not in "01234" for c in code):
            self.labelStatus.setText(self.tr("Code invalide : saisir exactement cinq chiffres compris entre 0 et 4."))
            return
        try:
            # Le format à cinq chiffres décrit toujours les cinq ancres.
            # Certains codes peuvent être symétriques ; on les accepte aussi,
            # car le laboratoire doit permettre de tester le code exact saisi.
            func, params = fuzzy_functions.generate_asymmetric_function(code)
            if not callable(func):
                raise ValueError(self.tr("Le générateur n'a pas retourné de fonction valide."))
            # Test ponctuel : s'assurer que la fonction répond dans le domaine.
            test_value = float(func(0.25, 0.75))
            if not math.isfinite(test_value) or not (-1e-10 <= test_value <= 1.0 + 1e-10):
                raise ValueError(self.tr("La fonction retourne une valeur hors des bornes [0,1]."))
        except Exception as exc:
            self.labelStatus.setText(self.tr("Code asymétrique refusé : {0}").format(exc))
            return

        key = f"asymmetric_{code}"
        label = self.tr("{0} — Fonction triangulée à cinq chiffres").format(code)
        self.asymmetric_functions[key] = func
        self.comparison_functions[key] = func
        self.comparison_labels[key] = label
        self.operator_functions[key] = func
        self.operator_labels[key] = label

        for combo in (self.comboOperator, self.comboCompareA, self.comboCompareB):
            if combo.findData(key) < 0:
                combo.addItem(label, key)

        self.comboOperator.setCurrentIndex(self.comboOperator.findData(key))
        self.labelStatus.setText(
            self.tr("Opérateur asymétrique {0} ajouté. {1} triangle(s) ; monotonie validée.").format(
                code, params.get("triangles", "?")
            )
        )
        self.calculate()
        self.update_comparison()

    def _update_operator_help(self, force_asymmetric=False):
        """Adapte le panneau d'aide au format du code sélectionné."""
        key = str(self.comboOperator.currentData() or "")
        if force_asymmetric or key.startswith("asymmetric_"):
            self.labelOperatorHelp.setText(
                "<b>Valeur représentée par chaque chiffre :</b><br/>"
                "0 = 1,00&nbsp;&nbsp; 1 = 0,75&nbsp;&nbsp; 2 = 0,50&nbsp;&nbsp; "
                "3 = 0,25&nbsp;&nbsp; 4 = 0,00"
                "<br/><br/>"
                "<b>Les cinq positions du code correspondent aux points de référence :</b><br/>"
                "1er chiffre : F(0, 1).<br/>"
                "2e chiffre : F(0,5, 0,5).<br/>"
                "3e chiffre : F(0,5, 1).<br/>"
                "4e chiffre : F(1, 0).<br/>"
                "5e chiffre : F(1, 0,5)."
                "<br/><br/>"
                "<b>Attention :</b> ces points ne sont pas tous associés à leur point "
                "symétrique. Le résultat peut donc dépendre de l'ordre des entrées : "
                "F(A,B) peut être différent de F(B,A). La symétrie est mesurée par "
                "le diagnostic, mais elle n'est pas exigée."
                "<br/><br/>"
                "<b>Construction :</b> la fonction est obtenue par interpolation "
                "barycentrique sur une triangulation de Delaunay. Les contrôles "
                "numériques vérifient notamment les bornes [0,1] et la monotonie."
                "<br/><br/>"
                "Les codes sont des identifiants techniques, pas un classement "
                "des opérateurs."
            )
        else:
            self.labelOperatorHelp.setText(self._operator_help_default)

    def _on_operator_changed(self, *_args):
        """
        Actualise l'aide, la formule et les diagnostics lorsque l'utilisateur
        change d'opérateur, sans recalculer le résultat A/B.
        """
        self._update_operator_help()
        self._update_formula_label()

        code = self.comboOperator.currentData()
        func = self.operator_functions.get(code)
        if func is None:
            # Les entrées de séparation / en-têtes ne représentent pas
            # un opérateur calculable.
            return

        try:
            self._update_properties(func)
        except Exception as exc:
            self.tableProperties.setRowCount(0)
            self.labelStatus.setText(
                self.tr("Diagnostic impossible pour {0} : {1}").format(self.comboOperator.currentText(), exc)
            )

    def _operator(self):
        code = self.comboOperator.currentData()
        func = self.operator_functions.get(code)
        if func is None:
            raise ValueError(self.tr("Opérateur inconnu : {0}").format(code))
        return func

    def calculate(self):
        self._update_formula_label()
        try:
            a = float(self.spinA.value())
            b = float(self.spinB.value())
            result = float(self._operator()(a, b))
            self.surface3D.setFunction(self._operator())
            self.surface2D.setFunction(self._operator())
            self.update_comparison()
            self.labelResult.setText(f"{result:.8f}".rstrip("0").rstrip("."))
            self.labelStatus.setText(self.tr("Calcul effectué : A = {0:.4f} ; B = {1:.4f}").format(a, b))
            self._update_properties(self._operator())
        except Exception as exc:
            self.labelResult.setText(self.tr("Erreur"))
            self.labelStatus.setText(str(exc))
            self.tableProperties.setRowCount(0)

    def _update_properties(self, func):
        """
        Diagnostics numériques indicatifs sur [0,1]².

        Les résultats décrivent uniquement la grille testée : ils ne constituent
        pas une démonstration mathématique globale.
        """
        n = 40
        eps = 1e-9
        values = {}
        errors = []
        min_value = float("inf")
        max_value = float("-inf")
        out_of_bounds = 0
        symmetry_failures = 0
        monotone_x_failures = 0
        monotone_y_failures = 0
        max_symmetry_error = 0.0
        max_neighbor_jump = 0.0
        evaluated = 0

        # Évaluation de la grille, en conservant les erreurs de calcul.
        for i in range(n + 1):
            x = i / n
            for j in range(n + 1):
                y = j / n
                try:
                    value = float(func(x, y))
                    if not math.isfinite(value):
                        raise ValueError(self.tr("résultat non fini"))
                except Exception as exc:
                    if len(errors) < 3:
                        errors.append(self.tr("({0:.3f}, {1:.3f}) : {2}").format(x, y, exc))
                    continue

                values[(i, j)] = value
                evaluated += 1
                min_value = min(min_value, value)
                max_value = max(max_value, value)
                if value < -eps or value > 1.0 + eps:
                    out_of_bounds += 1

        # Symétrie : comparaison de chaque paire une seule fois.
        for i in range(n + 1):
            for j in range(i, n + 1):
                a = values.get((i, j))
                b = values.get((j, i))
                if a is None or b is None:
                    continue
                difference = abs(a - b)
                max_symmetry_error = max(max_symmetry_error, difference)
                if difference > eps:
                    symmetry_failures += 1

        # Monotonie coordonnée par coordonnée et variation maximale
        # entre deux points voisins de la grille.
        for i in range(n + 1):
            for j in range(n + 1):
                value = values.get((i, j))
                if value is None:
                    continue

                if i < n:
                    neighbor = values.get((i + 1, j))
                    if neighbor is not None:
                        delta = neighbor - value
                        max_neighbor_jump = max(max_neighbor_jump, abs(delta))
                        if delta < -eps:
                            monotone_x_failures += 1

                if j < n:
                    neighbor = values.get((i, j + 1))
                    if neighbor is not None:
                        delta = neighbor - value
                        max_neighbor_jump = max(max_neighbor_jump, abs(delta))
                        if delta < -eps:
                            monotone_y_failures += 1

        total_points = (n + 1) ** 2
        complete = evaluated == total_points

        def status(ok):
            if not complete:
                return self.tr("Incomplet")
            return self.tr("Oui") if ok else self.tr("Non")

        if evaluated:
            range_text = self.tr("min={0:.6g} ; max={1:.6g}").format(min_value, max_value)
        else:
            range_text = self.tr("Aucune valeur exploitable")

        symmetry_text = (
            self.tr("{0} écart(s) ; erreur max {1:.3g}").format(symmetry_failures, max_symmetry_error)
        )
        bounds_text = (
            self.tr("{0} valeur(s) hors [0,1] ; {1}").format(out_of_bounds, range_text)
        )
        monotone_text = (
            self.tr("A : {0} baisse(s) ; B : {1} baisse(s)").format(monotone_x_failures, monotone_y_failures)
        )
        continuity_text = (
            self.tr("Écart maximal entre voisins : {0:.6g} (pas de grille = 0,025)").format(max_neighbor_jump)
        )

        selected_key = str(self.comboOperator.currentData() or "")
        is_asymmetric = False
        if selected_key.startswith("asymmetric_"):
            selected_code = selected_key[len("asymmetric_"):]
            is_asymmetric = not fuzzy_functions.is_symmetric_aggregation_code(selected_code)
        symmetry_row = (
            self.tr("Symétrie"), self.tr("Non requise") if is_asymmetric else status(symmetry_failures == 0),
            self.tr("Diagnostic informatif" if is_asymmetric else "Comparaison numérique"), symmetry_text
        )

        rows = [
            symmetry_row,
            (self.tr("Bornes [0,1]"), status(out_of_bounds == 0),
             self.tr("Contrôle numérique"), bounds_text),
            (self.tr("Monotonie"), status(
                monotone_x_failures == 0 and monotone_y_failures == 0
             ), self.tr("Grille 41 × 41"), monotone_text),
            (self.tr("Continuité"), self.tr("Non certifiée"), self.tr("Diagnostic numérique"),
             continuity_text),
            (self.tr("Couverture du test"),
             f"{evaluated}/{total_points}",
             self.tr("Grille régulière"), (
                 self.tr("Évaluation complète") if complete
                 else self.tr("{0} point(s) en erreur").format(total_points - evaluated)
             )),
        ]

        if errors:
            rows.append((
                self.tr("Erreurs de calcul"), str(total_points - evaluated),
                self.tr("Évaluation de la fonction"), " ; ".join(errors)
            ))

        self.tableProperties.setRowCount(len(rows))
        self.tableProperties.setColumnCount(4)
        self.tableProperties.setHorizontalHeaderLabels([
            self.tr("Propriété"), self.tr("Résultat"), self.tr("Méthode"), self.tr("Détail")
        ])

        for row, values_row in enumerate(rows):
            for col, value in enumerate(values_row):
                item = QTableWidgetItem(str(value))
                editable_flag = (
                    Qt.ItemFlag.ItemIsEditable
                    if hasattr(Qt, "ItemFlag")
                    else Qt.ItemIsEditable
                )
                item.setFlags(item.flags() & ~editable_flag)
                self.tableProperties.setItem(row, col, item)

        self.tableProperties.resizeColumnsToContents()
        self.tableProperties.setWordWrap(True)

    def update_comparison(self, *args):
        """Compare deux opérateurs sur une grille commune de 41 × 41."""
        try:
            code_a = self.comboCompareA.currentData()
            code_b = self.comboCompareB.currentData()
            if code_a is None or code_b is None:
                return
            func_a = self.comparison_functions[code_a]
            func_b = self.comparison_functions[code_b]
            self.compareSurfaceA.setFunction(func_a)
            self.compareSurfaceB.setFunction(func_b)
            self.labelSurfaceA.setText(self.tr("Agrégateur A — {0}").format(self.comparison_labels[code_a]))
            self.labelSurfaceB.setText(self.tr("Agrégateur B — {0}").format(self.comparison_labels[code_b]))
            self.differenceMap.setFunctions(func_a, func_b)

            abs_diffs = []
            signed_diffs = []
            for i in range(41):
                a = i / 40.0
                for j in range(41):
                    b = j / 40.0
                    va = float(func_a(a, b))
                    vb = float(func_b(a, b))
                    d = va - vb
                    abs_diffs.append(abs(d))
                    signed_diffs.append(d)

            max_diff = max(abs_diffs) if abs_diffs else 0.0
            mean_diff = sum(abs_diffs) / len(abs_diffs) if abs_diffs else 0.0
            rmse = (sum(d*d for d in signed_diffs) / len(signed_diffs)) ** 0.5 if signed_diffs else 0.0
            label_max = self.tr("Écart absolu maximal")
            label_mean = self.tr("Écart absolu moyen")

            self.metricMax.setText(
                f"<span style='font-size:9pt'>{label_max}</span>"
                f"<br><span style='font-size:17pt;font-weight:600'>{max_diff:.4f}</span>"
            )

            self.metricMean.setText(
                f"<span style='font-size:9pt'>{label_mean}</span>"
                f"<br><span style='font-size:17pt;font-weight:600'>{mean_diff:.4f}</span>"
            )

            self.metricRmse.setText(
                f"<span style='font-size:9pt'>RMSE</span>"
                f"<br><span style='font-size:17pt;font-weight:600'>{rmse:.4f}</span>"
            )
            self.labelCompareMetrics.setText(
                self.tr("{0} comparé à {1} — grille de 41 × 41 points.").format(self.comparison_labels[code_a], self.comparison_labels[code_b])
            )
        except Exception as exc:
            self.labelCompareMetrics.setText(self.tr("Comparaison impossible : {0}").format(exc))

    def reset_values(self):
        self.spinA.setValue(0.5)
        self.spinB.setValue(0.5)
        default_operator_index = self.comboOperator.findData("new_210")
        if default_operator_index < 0:
            # Repli sûr : première entrée réelle, en ignorant les en-têtes.
            for index in range(self.comboOperator.count()):
                if self.comboOperator.itemData(index) is not None:
                    default_operator_index = index
                    break
        if default_operator_index >= 0:
            self.comboOperator.setCurrentIndex(default_operator_index)
        self.calculate()
