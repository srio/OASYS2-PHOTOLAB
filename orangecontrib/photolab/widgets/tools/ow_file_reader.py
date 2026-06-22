
import os
import numpy

from AnyQt.QtWidgets import QMessageBox

from orangewidget import gui
from orangewidget.settings import Setting
from orangewidget.widget import Output

from oasys2.widget import gui as oasysgui
from oasys2.widget.util import congruence
from oasys2.widget.widget import OWWidget, OWAction
from oasys2.canvas.util.canvas_util import add_widget_parameters_to_module

from orangecontrib.photolab.util.photolab_objects import PLPhoto

# import matplotlib.image as mpimg


class OWFileReader(OWWidget):
    name = "File reader"
    description = "File reader (using matplotlib)"
    icon = "icons/image_file_reader.png"
    maintainer = "Manuel Sanchez del Rio"
    maintainer_email = "msanchezdelrio@gmail.com"
    priority = 5
    category = "Tools"
    keywords = ["data", "view"]

    class Outputs:
        image    = Output("image", numpy.ndarray, id="image", default=True, auto_summary=False)
        plphoto  = Output("PLPhoto", PLPhoto, id="photolab photo", auto_summary=False)
        filename = Output("filename", str, id="filename", auto_summary=False)

    want_main_area = 0

    filename = Setting("")



    def __init__(self):
        super().__init__()

        self.runaction = OWAction("Read image [jpeg] File", self)
        self.runaction.triggered.connect(self.read_file)
        self.addAction(self.runaction)

        self.setFixedWidth(590)
        self.setFixedHeight(150)

        left_box_1 = oasysgui.widgetBox(self.controlArea, "Image File Selection", addSpace=True, orientation="vertical",
                                         width=570, height=70)

        figure_box = oasysgui.widgetBox(left_box_1, "", addSpace=True, orientation="horizontal", width=550, height=35)

        self.le_beam_file_name = oasysgui.lineEdit(figure_box, self, "filename", "Image File Name",
                                                    labelWidth=120, valueType=str, orientation="horizontal")
        self.le_beam_file_name.setFixedWidth(330)

        gui.button(figure_box, self, "...", callback=self.selectFile)


        button = gui.button(self.controlArea, self, "Read Image File", callback=self.read_file)
        button.setFixedHeight(45)

        gui.rubber(self.controlArea)

    def selectFile(self):
        self.le_beam_file_name.setText(oasysgui.selectFileFromDialog(self, self.filename, "Open Image File"))

    def load_file_to_numpy_array(self):

        self.current_image = PLPhoto(url=self.filename) # mpimg.imread(self.filename)

    def read_file(self):
        self.setStatusMessage("")
        filename = self.le_beam_file_name.text()
        if not os.path.exists(filename):
            raise Exception("File not found %s"%filename)

        try:
            if congruence.checkFileName(filename):

                try:
                    self.load_file_to_numpy_array()
                except:
                    raise FileExistsError("Error loading imagefile: %s"%filename)

        except:
            raise Exception("Failed to read file %s"%filename)

        self.Outputs.filename.send(self.current_image.get_url())
        self.Outputs.image.send(self.current_image.image())
        self.Outputs.plphoto.send(self.current_image)


add_widget_parameters_to_module(__name__)

if __name__ == "__main__":
    from AnyQt.QtWidgets import QApplication
    import sys

    a = QApplication(sys.argv)
    ow = OWFileReader()

    ow.filename = "/Users/srio/Public/ines/DSC_1575.jpg"

    ow.show()
    a.exec()
