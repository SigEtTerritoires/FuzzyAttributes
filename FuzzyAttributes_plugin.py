
from qgis.core import (
    Qgis,QgsProject, QgsVectorLayer, QgsField, edit, QgsFeature,
    QgsFields, QgsWkbTypes, QgsCoordinateReferenceSystem,
    QgsVectorFileWriter, QgsApplication
)


from qgis.PyQt.QtCore import QTranslator, QCoreApplication, QLocale
from qgis.PyQt.QtWidgets import QDialog, QMessageBox, QToolTip, QLabel
from qgis.PyQt.QtWidgets import QVBoxLayout, QTableWidget, QTableWidgetItem
from qgis.PyQt.QtWidgets import QAction, QDialog
from qgis.PyQt.QtGui import QIcon
from .fuzzyattributes_dialog import FuzzyAttributesDialog
from .fuzzyaggregate_dialog import FuzzyAggregateDialog
from .fuzzy_lab_dialog import FuzzyLabDialog
from .fuzzyraster_dialog import FuzzyRasterDialog
from qgis.PyQt.QtWidgets import QDialog
from qgis.core import QgsRasterLayer, QgsRasterBandStats

import os
from qgis.PyQt.QtCore import QTranslator, QCoreApplication, QLocale 
from qgis.PyQt import QtCore

import qgis.PyQt
print(">>> FuzzyAttributes détecté avec Qt", QtCore.QT_VERSION_STR)
_translator = None
def load_translator():
    global _translator
    locale = QLocale(QgsApplication.instance().locale().name()[0:2])
    path = os.path.join(os.path.dirname(__file__), f"FuzzyAttributes_{locale}.qm")
    if os.path.exists(path):
        _translator = QTranslator()
        if _translator.load(path):
            QCoreApplication.installTranslator(_translator)
def is_aggregation_code_consistent(code):
    """
    Vérifie si une combinaison est logiquement cohérente :
    - On compare (A=1, B=0) et (A=0, B=1)
    - Si A meilleur que B donne un moins bon score que B meilleur que A → incohérence
    """
    
    if len(code) != 4:
        return True  # Pas de vérification si ce n’est pas un code asymétrique

    try:
        a1b0 = int(code[0])
        a0b1 = int(code[3])
        return a1b0 <= a0b1
    except ValueError:
        return True  # Ne pas bloquer pour code malformé
def generate_fuzzy_function(code):
    """
    Génère dynamiquement une fonction floue symétrique à partir d’un code à 3 chiffres
    """
    vals = {
        "0": 1.0,
        "1": 0.75,
        "2": 0.5,
        "3": 0.25,
        "4": 0.0
    }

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
        # Approximation continue entre ces points :
        val = v2 * x * y + v3 * abs(x - y)
        return max(0, min(1, val))

    return fuzzy_func
def generate_asymmetric_function(code):
    vals = {
        "0": 1.0,
        "1": 0.75,
        "2": 0.5,
        "3": 0.25,
        "4": 0.0
    }

    vA1B0 = vals[code[0]]
    vA05B05 = vals[code[1]]
    vA05B1 = vals[code[2]]
    vA0B1 = vals[code[3]]

    def fuzzy_func(x, y):
        if x == 1 and y == 0:
            return vA1B0
        elif x == 0.5 and y == 0.5:
            return vA05B05
        elif x == 0.5 and y == 1:
            return vA05B1
        elif x == 0 and y == 1:
            return vA0B1
        # Interpolation générique
        val = vA05B05 * x * y + vA05B1 * x * abs(x - y) + vA0B1 * (1 - x) * y
        return max(0, min(1, val))

    return fuzzy_func

class FuzzyAttributes:
    def __init__(self, iface):
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)
        
        # Récupérer la locale du système ou de QGIS
        #self.locale = QLocale.system().name()[0:2]  # ex 'fr'
        # ou mieux encore, récupérer la locale de QGIS : iface.locale() ou QgsApplication.locale()
        self.locale = QgsApplication.locale()[:2]  # récupère les 2 premiers caractères, ex: "fr"
        # Charger le fichier de traduction .qm correspondant
        locale_path = os.path.join(self.plugin_dir, 'i18n', f'FuzzyAttributes_{self.locale}.qm')
        if os.path.exists(locale_path):
            self.translator = QTranslator()
            self.translator.load(locale_path)
            QCoreApplication.installTranslator(self.translator)
    
            
        self.action = None
        self.fuzzy_attributes_dialog = None
        self.fuzzy_aggregate_dialog = None
        self.fuzzy_lab_dialog = None
    @staticmethod
    def tr(message):
        return QCoreApplication.translate("FuzzyAttributes", message)

    def initGui(self):
        icon = QIcon(os.path.join(self.plugin_dir, "icon.png"))

        # Nom du menu principal
        menu_name = self.tr("Fuzzy Plugin")

        # Action principale : FuzzyAttributes
        self.main_action = QAction(icon, "FuzzyAttributes", self.iface.mainWindow())
        self.main_action.triggered.connect(self.run)
        self.iface.addPluginToMenu(menu_name, self.main_action)

        # Action : Agrégation floue
        self.aggregate_action = QAction(icon, self.tr("Agrégation floue"), self.iface.mainWindow())
        self.aggregate_action.triggered.connect(self.run_fuzzy_aggregate)
        self.iface.addPluginToMenu(menu_name, self.aggregate_action)

        # ➕ Nouvelle action : Fuzzy Text
        self.text_action = QAction(icon, self.tr("Texte → Flou"), self.iface.mainWindow())
        self.text_action.triggered.connect(self.run_fuzzy_text)
        self.iface.addPluginToMenu(menu_name, self.text_action)

        # --- Ajout d’un séparateur ---
        self.sep_action = QAction(self.iface.mainWindow())
        self.sep_action.setSeparator(True)
        self.iface.addPluginToMenu(menu_name, self.sep_action)

        # Action : FuzzyRaster
        self.raster_action = QAction(icon, self.tr("FuzzyRaster"), self.iface.mainWindow())
        self.raster_action.triggered.connect(self.run_fuzzy_raster)
        self.iface.addPluginToMenu(menu_name, self.raster_action)

        # Action : Agrégation Raster
        self.raster_aggregate_action = QAction(icon, self.tr("Agrégation Raster"), self.iface.mainWindow())
        self.raster_aggregate_action.triggered.connect(self.run_raster_aggregate)
        self.iface.addPluginToMenu(menu_name, self.raster_aggregate_action)
        
        # ➕ Nouvelle action : Fuzzy Classe
        self.classe_action = QAction(icon, self.tr("Classes → Flou"), self.iface.mainWindow())
        self.classe_action.triggered.connect(self.run_fuzzy_classe)
        self.iface.addPluginToMenu(menu_name, self.classe_action)

        # --- Ajout d’un séparateur ---
        self.sep_action2 = QAction(self.iface.mainWindow())
        self.sep_action2.setSeparator(True)
        self.iface.addPluginToMenu(menu_name, self.sep_action2)
        
        # Laboratoire des agrégateurs (première étape : test d'ouverture)
        self.lab_action = QAction(icon, self.tr("Laboratoire des agrégateurs"), self.iface.mainWindow())
        self.lab_action.triggered.connect(self.run_fuzzy_lab)
        self.iface.addPluginToMenu(menu_name, self.lab_action)

    def run_fuzzy_raster(self):
        if not hasattr(self, 'fuzzy_raster_dialog') or self.fuzzy_raster_dialog is None:
            self.fuzzy_raster_dialog = FuzzyRasterDialog()
            self.fuzzy_raster_dialog.finished.connect(self.clear_fuzzy_raster_dialog)
        layer = self.iface.activeLayer()
        if not layer:
            self.iface.messageBar().pushMessage("Erreur", "Aucune couche active sélectionnée",Qgis.MessageLevel.Critical)
            return
        self.fuzzy_raster_dialog.show()
        self.fuzzy_raster_dialog.raise_()
        self.fuzzy_raster_dialog.activateWindow()


    def run_raster_aggregate(self):
        from .fuzzyaggregation_raster_dialog import RasterAggregationDialog
        from . import raster_processing

        dlg = RasterAggregationDialog(self.iface.mainWindow())
        layer = self.iface.activeLayer()
        if not layer:
            self.iface.messageBar().pushMessage("Erreur", "Aucune couche active sélectionnée",Qgis.MessageLevel.Critical)
            return
        # Remplir les combos
        for layer in QgsProject.instance().mapLayers().values():
            if isinstance(layer, QgsRasterLayer):
                dlg.comboRaster1.addItem(layer.name(), layer.id())
                dlg.comboRaster2.addItem(layer.name(), layer.id())

        if dlg.exec():
            config = dlg.get_config()
            try:
                output_layer = raster_processing.run_raster_aggregation(config)
                if output_layer:
                    QgsProject.instance().addMapLayer(output_layer)
            except Exception as e:
                self.iface.messageBar().pushWarning("Erreur agrégation raster", str(e))

    def clear_fuzzy_raster_dialog(self):
        self.fuzzy_raster_dialog = None

        

    def unload(self):
        menu_name = self.tr("Fuzzy Plugin")
        
        if hasattr(self, 'main_action'):
            self.iface.removePluginMenu(menu_name, self.main_action)

        if hasattr(self, 'aggregate_action'):
            self.iface.removePluginMenu(menu_name, self.aggregate_action)

        if hasattr(self, 'text_action'):   # ➕ suppression de l'action Texte→Flou
            self.iface.removePluginMenu(menu_name, self.text_action)
        if hasattr(self, 'raster_action'):   # ➕ suppression de l'action raster
            self.iface.removePluginMenu(menu_name, self.raster_action)
        if hasattr(self, 'raster_aggregate_action'):   # ➕ suppression de l'action raster
            self.iface.removePluginMenu(menu_name, self.raster_aggregate_action)
        if hasattr(self, 'classe_action'):   # ➕ suppression de l'action Classes→Flou
            self.iface.removePluginMenu(menu_name, self.classe_action)
        if hasattr(self, 'lab_action'):
            self.iface.removePluginMenu(menu_name, self.lab_action)
    def run_fuzzy_lab(self):
        """Ouvre le laboratoire indépendant des fonctions d'agrégation."""
        if self.fuzzy_lab_dialog is None:
            self.fuzzy_lab_dialog = FuzzyLabDialog(self.iface.mainWindow())
            self.fuzzy_lab_dialog.finished.connect(self.clear_fuzzy_lab_dialog)

        self.fuzzy_lab_dialog.show()
        self.fuzzy_lab_dialog.raise_()
        self.fuzzy_lab_dialog.activateWindow()

    def clear_fuzzy_lab_dialog(self):
        self.fuzzy_lab_dialog = None

    def run(self):
        if self.fuzzy_attributes_dialog is None:
            self.fuzzy_attributes_dialog = FuzzyAttributesDialog()
            self.fuzzy_attributes_dialog.finished.connect(self.clear_fuzzy_attributes_dialog)
        layer = self.iface.activeLayer()
        if not layer:
            self.iface.messageBar().pushMessage("Erreur", "Aucune couche active sélectionnée",Qgis.MessageLevel.Critical)
            return
        self.fuzzy_attributes_dialog.show()
        self.fuzzy_attributes_dialog.raise_()
        self.fuzzy_attributes_dialog.activateWindow()

    def run_fuzzy_aggregate(self):
        if self.fuzzy_aggregate_dialog is None:
            self.fuzzy_aggregate_dialog = FuzzyAggregateDialog()
            self.fuzzy_aggregate_dialog.finished.connect(self.clear_fuzzy_aggregate_dialog)
        layer = self.iface.activeLayer()
        if not layer:
            self.iface.messageBar().pushMessage("Erreur", "Aucune couche active sélectionnée",Qgis.MessageLevel.Critical)
            return
        self.fuzzy_aggregate_dialog.show()
        self.fuzzy_aggregate_dialog.raise_()
        self.fuzzy_aggregate_dialog.activateWindow()

    def clear_fuzzy_attributes_dialog(self):
        self.fuzzy_attributes_dialog = None
    def clear_fuzzy_aggregate_dialog(self):
        self.fuzzy_aggregate_dialog = None
    def load_translator(self):
        from qgis.PyQt.QtCore import QTranslator, QLocale, QCoreApplication
        from qgis.core import QgsApplication
        import os

        # Obtenir la langue actuelle de QGIS (ex : 'fr')
        locale_name = QgsApplication.instance().locale()
        locale = QLocale(locale_name).name()[0:2]  # 'fr', 'en', etc.
        from qgis.core import QgsMessageLog, Qgis
        QgsMessageLog.logMessage(f"Langue QGIS détectée : {locale}", "FuzzyAttributes", Qgis.MessageLevel.Info)



        translations_path = os.path.join(os.path.dirname(__file__), 'i18n')
        translation_file = f'FuzzyAttributes_{locale}.qm'
        translation_path = os.path.join(translations_path, translation_file)

        if os.path.exists(translation_path):
            self.translator = QTranslator()
            if self.translator.load(translation_path):
                QCoreApplication.installTranslator(self.translator)
        from qgis.PyQt.QtCore import QCoreApplication

    def _(text):
        return QCoreApplication.translate("FuzzyAttributes", text)
    def run_fuzzy_text(self):
        from .fuzzytext_dialog import FuzzyTextDialog
        layer = self.iface.activeLayer()
        if not layer:
            self.iface.messageBar().pushMessage("Erreur", "Aucune couche active sélectionnée",Qgis.MessageLevel.Critical)
            return

        dlg = FuzzyTextDialog(self.iface, layer)
        dlg.exec()
    def run_fuzzy_classe(self):
        from .fuzzyclass_dialog import FuzzyClassDialog
        layer = self.iface.activeLayer()
        if not layer:
            self.iface.messageBar().pushMessage("Erreur", "Aucune couche active sélectionnée",Qgis.MessageLevel.Critical)
            return

        dlg = FuzzyClassDialog(self.iface, layer)
        dlg.exec()


