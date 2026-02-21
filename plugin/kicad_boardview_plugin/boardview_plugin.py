import pcbnew
import os
import subprocess
import wx
from pcbnew import ActionPlugin


class BoardviewExporter(ActionPlugin):

    def defaults(self):
        self.name = "Export Boardview"
        self.category = "Manufacturing"
        self.description = "Export KiCad PCB to Boardview (.brd)"
        self.show_toolbar_button = True
        self.icon_file_name = os.path.join(os.path.dirname(__file__), "icon.png")

    def Run(self):

        board = pcbnew.GetBoard()

        pcb_file = board.GetFileName()

        base = os.path.splitext(pcb_file)[0]

        output = base + ".brd"

        plugin_dir = os.path.dirname(__file__)

        script = os.path.join(plugin_dir, "pcbnew2boardview.py")

        subprocess.run(
            ["python", script, pcb_file, output],
            check=True
        )

        wx.MessageBox(
            "Boardview exported:\n" + output,
            "Boardview Export",
            wx.OK | wx.ICON_INFORMATION
        )


BoardviewExporter().register()