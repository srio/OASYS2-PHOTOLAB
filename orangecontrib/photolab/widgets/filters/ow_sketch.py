import numpy

from AnyQt.QtWidgets import QApplication
from AnyQt.QtCore import QRect

from orangewidget import gui
from orangewidget.settings import Setting
from orangewidget.widget import Input, Output

from oasys2.widget.widget import OWWidget
import oasys2.widget.gui as oasysgui
from oasys2.widget.gui import ConfirmDialog
from oasys2.canvas.util.canvas_util import add_widget_parameters_to_module

# import matplotlib.pyplot as plt
import matplotlib
import matplotlib.image as mpimg
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar


from srxraylib.plot.gol import plot_image


class OWSketch(OWWidget):
    name = "Sketch"
    description = "Sketch"
    icon = "icons/sketch.png"
    maintainer = "Manuel Sanchez del Rio"
    maintainer_email = "msanchezdelrio@gmail.com"
    priority = 10
    category = "Filters"
    keywords = ["data", "view"]

    want_main_area = 1

    class Inputs:
        image = Input("image", numpy.ndarray, id="image", default=True, auto_summary=False)

    class Outputs:
        image = Output("image", numpy.ndarray, id="image", default=True, auto_summary=False)

    want_main_area=1

    MAX_WIDTH = 1320
    MAX_HEIGHT = 700

    CONTROL_AREA_WIDTH = 405
    TABS_AREA_HEIGHT = 560
    TABS_AREA_WIDTH = MAX_WIDTH - CONTROL_AREA_WIDTH

    show_axes = Setting(0)
    show_colormap = Setting(0)
    show_info = Setting(0)

    current_image = None

    def __init__(self):
        super().__init__()

        geom = QApplication.primaryScreen().availableGeometry()
        self.setGeometry(QRect(round(geom.width()*0.05),
                               round(geom.height()*0.05),
                               round(min(geom.width()*0.98, self.MAX_WIDTH)),
                               round(min(geom.height()*0.95, self.MAX_HEIGHT))))

        self.setMaximumHeight(self.geometry().height())
        self.setMaximumWidth(self.geometry().width())

        # CONTROL AREA
        self.controlArea.setFixedWidth(self.CONTROL_AREA_WIDTH)

        general_options_box = oasysgui.widgetBox(self.controlArea, "General Options", addSpace=True, orientation="vertical", width=400)


        gui.button(general_options_box, self, "View/Refresh", callback=self.run_action, height=45)

        gui.separator(general_options_box)

        gui.separator(general_options_box)

        # MAIN AREA


        tabs_setting = oasysgui.tabWidget(self.mainArea)

        tmp = oasysgui.createTabPage(tabs_setting, "View")
        self.view_id = gui.widgetBox(tmp, "", addSpace=True, orientation="vertical")
        self.view_id.setFixedHeight(self.TABS_AREA_HEIGHT - 30)
        self.view_id.setFixedWidth(self.TABS_AREA_WIDTH - 20)

        tmp = oasysgui.createTabPage(tabs_setting, "Info")
        self.info_id = oasysgui.textArea() #height=self.IMAGE_HEIGHT-35)
        info_box = oasysgui.widgetBox(tmp, "", addSpace=True, orientation="horizontal") #, height = self.IMAGE_HEIGHT-20, width = self.IMAGE_WIDTH-20)
        info_box.layout().addWidget(self.info_id)


    def run_action(self):
        # if ConfirmDialog.confirmed(self):
        self.view()
        self.Outputs.image.send(self.current_image)

    @Inputs.image
    def set_input(self, input_data):
        if input_data is not None:
            self.current_image = input_data
            self.run_action()

    def view(self):
        cmap = "hot"
        cmap = 'nipy_spectral'

        if self.current_image is None:
            raise Exception("Please load an image....")

        f = Figure()
        # A canvas must be manually attached to the figure (pyplot would automatically
        # do it).  This is done by instantiating the canvas with the figure as
        # argument.
        figure_canvas = FigureCanvasQTAgg(f)
        toolbar = NavigationToolbar(figure_canvas, self)
        # gs1 = matplotlib.gridspec.GridSpec(2, 1)
        ax = f.add_subplot(111)
        ax.imshow(self.current_image[:,:,:])

        if True: #not(self.show_axes):
            ax.set_xticks([], minor=False)
            ax.set_yticks([], minor=False)



        self.view_id.layout().removeItem(self.view_id.layout().itemAt(1))
        self.view_id.layout().removeItem(self.view_id.layout().itemAt(0))
        self.view_id.layout().addWidget(toolbar)
        self.view_id.layout().addWidget(figure_canvas)


add_widget_parameters_to_module(__name__)

if __name__ == "__main__":


    import sys
    import matplotlib.image as mpimg

    app = QApplication(sys.argv)
    w = OWSketch()

    w.set_input(mpimg.imread("/Users/srio/Public/ines/DSC_1575.jpg"))
    w.view()

    w.show()

    app.exec()
    w.saveSettings()
