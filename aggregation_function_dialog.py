from qgis.PyQt.QtWidgets import QDialog
from .aggregation_function_dialog_ui import Ui_AggregationFunctionDialog
from qgis.PyQt.QtCore import QTranslator, QCoreApplication, QLocale 
from qgis.PyQt.QtWidgets import QMessageBox
from qgis.PyQt.QtCore import Qt
import os
from qgis.core import QgsApplication

_translator = None
def load_translator():
    global _translator
    locale = QLocale(QgsApplication.instance().locale().name()[0:2])
    path = os.path.join(os.path.dirname(__file__), f"FuzzyAttributes_{locale}.qm")
    if os.path.exists(path):
        _translator = QTranslator()
        if _translator.load(path):
            QCoreApplication.installTranslator(_translator)
class AggregationFunctionDialog(QDialog, Ui_AggregationFunctionDialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        self.checkSymmetry.stateChanged.connect(self.toggle_symmetry_section)
        self.toggle_symmetry_section(self.checkSymmetry.checkState())

 
    def toggle_symmetry_section(self, state):
        visible = state == Qt.CheckState.Checked  # Qt.CheckState.Checked = 2
        self.group4.setVisible(visible)
        self.group5.setVisible(visible)
        self.line.setVisible(visible)
        self.label_symmetry_test.setVisible(visible)

    def get_selected_values(self):
        """
        Retourne un code à cinq chiffres :
        Q1=F(0,1), Q2=F(0.5,0.5), Q3=F(0.5,1),
        Q4=F(1,0), Q5=F(1,0.5).

        Si la vérification de symétrie est désactivée, les points inversés
        sont déduits : Q4=Q1 et Q5=Q3.
        """
        selected_values = []

        # Les trois questions de base sont toujours nécessaires.
        for group in (1, 2, 3):
            selected = None
            for i in range(1, 6):
                radio = getattr(self, f"radio{group}_{i}")
                if radio.isChecked():
                    selected = str(i - 1)
                    break

            if selected is None:
                QMessageBox.warning(
                    self, "Erreur",
                    f"Aucune option sélectionnée pour le Critère {group}."
                )
                return None

            selected_values.append(selected)

        if self.checkSymmetry.isChecked():
            # Les deux questions inversées sont indépendantes.
            for group in (4, 5):
                selected = None
                for i in range(1, 6):
                    radio = getattr(self, f"radio{group}_{i}")
                    if radio.isChecked():
                        selected = str(i - 1)
                        break

                if selected is None:
                    QMessageBox.warning(
                        self, "Erreur",
                        f"Aucune option sélectionnée pour le Critère {group}."
                    )
                    return None

                selected_values.append(selected)
        else:
            # Par défaut, on impose les deux égalités de symétrie.
            selected_values.extend((selected_values[0], selected_values[2]))

        return "".join(selected_values)

    def set_selected_values(self, code):
        """
        Initialise les réponses depuis un code à cinq chiffres.

        Compatibilité de lecture :
        - ancien code à quatre chiffres : Q5 est initialisé comme Q3 ;
        - nouveau code à cinq chiffres : les cinq réponses sont restaurées.

        Un code à quatre chiffres ne permet pas de retrouver la valeur
        historique de Q5 : elle est donc initialisée par symétrie.
        """
        if not isinstance(code, str) or not code.isdigit():
            return

        if len(code) == 4:
            values = [int(char) for char in code] + [int(code[2])]
            # L'ancien format ne mémorisait pas explicitement l'état de
            # la case à cocher. On l'active si Q4 diffère de Q1.
            self.checkSymmetry.setChecked(values[3] != values[0])
        elif len(code) == 5:
            values = [int(char) for char in code]
            self.checkSymmetry.setChecked(
                values[3] != values[0] or values[4] != values[2]
            )
        else:
            return

        for group, value in enumerate(values, start=1):
            radio = getattr(self, f"radio{group}_{value + 1}", None)
            if radio:
                radio.setChecked(True)

        self.toggle_symmetry_section(self.checkSymmetry.checkState())

    def set_criteria_labels(self, nom_couche_1, nom_couche_2):
        self.group1.setTitle(
            self.tr(
                "Critère 1 : si '{0}' est Très mauvais et '{1}' est Très bon, "
                "le résultat doit être :"
            ).format(nom_couche_1, nom_couche_2)
        )
        self.group2.setTitle(
            self.tr(
                "Critère 2 : si '{0}' et '{1}' sont Moyens, "
                "le résultat doit être :"
            ).format(nom_couche_1, nom_couche_2)
        )
        self.group3.setTitle(
            self.tr(
                "Critère 3 : si '{0}' est Moyen et '{1}' est Très bon, "
                "le résultat doit être :"
            ).format(nom_couche_1, nom_couche_2)
        )
        self.group4.setTitle(
            self.tr(
                "Critère 4 : si '{0}' est Très bon et '{1}' est Très mauvais, "
                "le résultat doit être :"
            ).format(nom_couche_1, nom_couche_2)
        )
        self.group5.setTitle(
            self.tr(
                "Critère 5 : si '{0}' est Très bon et '{1}' est Moyen, "
                "le résultat doit être :"
            ).format(nom_couche_1, nom_couche_2)
        )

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



