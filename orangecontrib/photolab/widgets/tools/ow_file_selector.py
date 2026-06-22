from AnyQt.QtWidgets import QApplication
from AnyQt.QtCore import QRect

from orangewidget import gui
from orangewidget.settings import Setting
from orangewidget.widget import Output

import oasys2.widget.gui as oasysgui
from oasys2.widget.gui import ConfirmDialog
from oasys2.canvas.util.canvas_util import add_widget_parameters_to_module

from orangecontrib.photolab.widgets.gui.ow_photolab_widget import OWPhotolabWidget
from orangecontrib.photolab.util.photolab_objects import PLPhoto


# import matplotlib.pyplot as plt
import matplotlib.image as mpimg


from AnyQt.QtWidgets import QApplication, QTreeView, QWidget, QVBoxLayout
from AnyQt.QtGui import QFileSystemModel


class OWFileSelector(OWPhotolabWidget):
    name = "File Selector"
    description = "File Selector"
    icon = "icons/selector.png"
    maintainer = "Manuel Sanchez del Rio"
    maintainer_email = "msanchezdelrio@gmail.com"
    priority = 10
    category = "Tools"
    keywords = ["data", "file", "load", "read"]


    class Outputs:
        plphoto  = Output("PLPhoto", PLPhoto, id="photolab photo", default=True, auto_summary=False)
        filename = Output("filename", str, id="filename", auto_summary=False)

    want_main_area=1


    filename = Setting("None")
    input_data = PLPhoto()

    def __init__(self):
        super().__init__()

        file_box = oasysgui.widgetBox(self.general_options_box, "", addSpace=False, orientation="vertical", height=25)
        self.le_file = oasysgui.lineEdit(file_box, self, "filename", label="Select file", addSpace=False, orientation="horizontal")


        file_box = oasysgui.widgetBox(self.general_options_box, "", addSpace=False,
                                      orientation="vertical")
        self.model = QFileSystemModel()
        self.model.setRootPath('/Users/srio/Desktop/')
        self.tree = QTreeView(file_box)
        self.tree.setModel(self.model)

        self.tree.setAnimated(False)
        self.tree.setIndentation(20)
        self.tree.setSortingEnabled(True)

        self.tree.setWindowTitle("Dir View")
        self.tree.resize(370, 600)
        self.tree.clicked.connect(self.onClicked)

        file_box = oasysgui.widgetBox(self.general_options_box, "", addSpace=False, orientation="vertical", height=25)


    def onClicked(self, index):
        path = self.sender().model().filePath(index)
        print(path)
        self.le_file.setText(path)
        self.process()

    def select_file(self):
        self.filename = oasysgui.selectFileFromDialog(self, self.filename, "Open File", file_extension_filter="*.*")
        self.le_file.setText(self.filename)

    def process_specific(self):

        self.input_data.set_url(self.filename)
        self.input_data.load()

        self.photolab_output.setText("\nCurrent image: \n" + self.input_data.info())

        self.preview(self.input_data.image())

        self.Outputs.filename.send(self.filename)
        self.Outputs.plphoto.send(self.input_data)

        self.photolab_python_script.set_code(self.input_data.to_python_code())


    def set_input(self, input_data):
        pass

add_widget_parameters_to_module(__name__)

if __name__ == "__main__":

    import sys

    app = QApplication(sys.argv)
    w = OWFileSelector()

    w.filename = "/Users/srio/Public/ines/DSC_1575.jpg"

    w.show()

    app.exec()
    w.saveSettings()
