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


class OWFileViewer(OWWidget):
    name = "Viewer (matplotlib)"
    description = "Viewer (matplotlib)"
    icon = "icons/viewer.png"
    maintainer = "Manuel Sanchez del Rio"
    maintainer_email = "msanchezdelrio@gmail.com"
    priority = 15
    category = "Tools"
    keywords = ["data", "view"]

    want_main_area = 1

    class Inputs:
        filename = Input("filename", str, id="filename", default=True, auto_summary=False)
        image    = Input("image", numpy.ndarray, id="image", auto_summary=False)

    class Outputs:
        filename = Output("filename", str, id="filename", default=True, auto_summary=False)
        image    = Output("image", numpy.ndarray, id="image", auto_summary=False)

    want_main_area=1

    MAX_WIDTH = 1320
    MAX_HEIGHT = 700

    CONTROL_AREA_WIDTH = 405
    TABS_AREA_HEIGHT = 560
    TABS_AREA_WIDTH = MAX_WIDTH - CONTROL_AREA_WIDTH

    filename = Setting("None")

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

        file_box = oasysgui.widgetBox(general_options_box, "", addSpace=False, orientation="horizontal", height=25)
        self.le_file = oasysgui.lineEdit(file_box, self, "filename", label="Select file", addSpace=False, orientation="horizontal")
        gui.button(file_box, self, "...", callback=self.select_file)

        gui.separator(general_options_box)

        gui.comboBox(general_options_box, self, "show_axes", label="Show axes",labelWidth=220,
                                     items=["No","Yes"],
                                     sendSelectedValue=False, orientation="horizontal",
                                     callback=self.view)

        gui.separator(general_options_box)

        gui.comboBox(general_options_box, self, "show_colormap", label="Show colormap",labelWidth=220,
                                     items=["No","Yes"],
                                     sendSelectedValue=False, orientation="horizontal",
                                     callback=self.view)

        gui.comboBox(general_options_box, self, "show_info", label="Show info",labelWidth=220,
                                     items=["No","Yes"],
                                     sendSelectedValue=False, orientation="horizontal",
                                     callback=self.view)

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



    def select_file(self):
        self.filename = oasysgui.selectFileFromDialog(self, self.filename, "Open File", file_extension_filter="*.*")
        self.le_file.setText(self.filename)

    def run_action(self):
        # if ConfirmDialog.confirmed(self):
        self.view()
        self.Outputs.filename.send(self.filename)
        self.Outputs.image.send(self.current_image)

    @Inputs.filename
    def set_filename(self, input_data):
        self.set_input(input_data)

    @Inputs.image
    def set_image(self, input_data):
        self.set_input(input_data)

    def set_input(self, input_data):
        if isinstance(input_data,str):
            self.filename = input_data
            self.load_file_to_numpy_array()
        elif isinstance(input_data,numpy.ndarray):
            self.filename = ""
            self.current_image = input_data

        self.run_action()

    def load_file_to_numpy_array(self):
        self.current_image = mpimg.imread(self.filename)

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

        if self.show_info == 1:
            ax.set_title(self.filename, fontsize=12)

        if not(self.show_axes):
            ax.set_xticks([], minor=False)
            ax.set_yticks([], minor=False)
        #
        if self.show_colormap:
            ax2 = f.add_axes([0.9, 0.1, 0.05, 0.7])
            cmap = matplotlib.cm.gray
            norm = matplotlib.colors.Normalize(vmin=0, vmax=255)
            cb1 = matplotlib.colorbar.ColorbarBase(ax2,
                                                   norm=norm,
                                                   cmap=cmap,
                                                   orientation='vertical')


        self.view_id.layout().removeItem(self.view_id.layout().itemAt(1))
        self.view_id.layout().removeItem(self.view_id.layout().itemAt(0))
        self.view_id.layout().addWidget(toolbar)
        self.view_id.layout().addWidget(figure_canvas)


add_widget_parameters_to_module(__name__)

if __name__ == "__main__":


    import sys

    app = QApplication(sys.argv)
    w = OWFileViewer()

    w.set_input("/Users/srio/Public/ines/DSC_1575.jpg")
    w.view()

    w.show()

    app.exec()
    w.saveSettings()
