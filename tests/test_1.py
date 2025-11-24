from xournalpphandler.XOPPData import *

import os
import shutil

TESTS_PATH = os.path.dirname(__file__)
PROJ_PATH = os.path.dirname(TESTS_PATH)
OUT_PATH = "%s/out" % (PROJ_PATH,)


if not os.path.exists(OUT_PATH):
    os.mkdir(OUT_PATH)


xoppF = XOPPData.readFromFile("%s/sample-file.xopp" % (TESTS_PATH,))
xoppF.writeToFile("%s/out.xopp" % (OUT_PATH,))
xoppF.setBackgroundPDF("test-document.pdf")
xoppF.writeToFile("%s/out2.xopp" % (OUT_PATH,))


shutil.copy2("%s/test-document.pdf" % (TESTS_PATH,), "%s/test-document.pdf" % (OUT_PATH,),)




xoppF = XOPPData.readFromFile("%s/sample-file.xopp" % (TESTS_PATH,))
xoppL = xoppF.getPage(0).getLayer(0)

xoppStrk = XOPPStroke()
xoppStrk.setTool(XOPPStroke.TOOL_HIGHLIGHTER)
xoppStrk.setColor(0xff00ff)
#xoppStrk.setFill(25)
xoppStrk.setPoints(
    XOPPStrokePoint(100, 100),
    XOPPStrokePoint(200, 100),
    XOPPStrokePoint(200, 200),
    XOPPStrokePoint(100, 200),
    XOPPStrokePoint(100, 100),
)
xoppStrk.translate(100, 100)
xoppStrk.setStyle(XOPPStroke.STYLE_DASHDOT)
xoppStrk.setWidth(XOPPStroke.SIZE_VERYTHICK)

xoppL.addStroke(xoppStrk)
xoppF.writeToFile("%s/out3.xopp" % (OUT_PATH,))