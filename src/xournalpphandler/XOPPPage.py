# Copyright (c) 2025 Antonio Daniele Gialluisi

# This file is part of "xournalpp-handler"

# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.



import lxml.etree as ET
import decimal


from .XOPPLayer import *
from .XOPPExceptions import *
from .utils import *


class XOPPPageBackground(object):
    TYPE_PDF = "pdf"
    TYPE_PIXMAP = "pixmap"
    TYPE_SOLID = "solid"

    # Solid type styles
    STYLE_PLAIN = "plain"
    STYLE_RULED = "ruled"
    STYLE_STAVES = "staves"
    STYLE_LINED = "lined"
    STYLE_GRAPH = "graph"
    STYLE_DOTTED = "dotted"

    STYLE_GRAPH_BORDER = "graphBorder"
    GRAPH_BORDER_CONFIG = "m1=40,rm=1"


    def __init__(self):
        self.__type =  XOPPPageBackground.TYPE_SOLID
        self.__color = 0xffffff
        self.__opacity = 0xff
        self.__style = XOPPPageBackground.STYLE_RULED
        self.__config = None # Used for graph border
        self.__pageno = 0
        self.__domain = None
        self.__filename = None


    def duplicate(self):
        xoppPageBack = XOPPPageBackground()
        xoppPageBack.__type = self.__type
        xoppPageBack.__color = self.__color
        xoppPageBack.__opacity = self.__opacity
        xoppPageBack.__style = self.__style
        xoppPageBack.__pageno = self.__pageno
        xoppPageBack.__domain = self.__domain
        xoppPageBack.__filename = self.__filename
        return xoppPageBack


    def setBackgroundSolid(self, color, opacity, style):
        self.__type = XOPPPageBackground.TYPE_SOLID
        self.__color = color
        self.__opacity = opacity
        self.__style = style


    def setBackgroundPDF(self, filename, pageNo):
        self.__type = XOPPPageBackground.TYPE_PDF
        self.__pageno = pageNo
        if pageNo == 0:
            self.__domain = "absolute"
            self.__filename = filename
        else:
            self.__domain = None
            self.__filename = None


    def setBackgroundPixMap(self, filename):
        self.__type = XOPPPageBackground.TYPE_PIXMAP
        self.__domain = "absolute"
        self.__filename = filename



    def fromET(self, fileversion, backgroundET):
        backgroundType = backgroundET.get("type")

        if backgroundType == XOPPPageBackground.TYPE_PDF:
            self.__pageno = int(i.get("pageno").strip()[:-2]) - 1
            if "filename" in backgroundET.attrib:
                self.__filename = backgroundET.get("filename").strip()
                self.__domain = backgroundET.get("domain").strip()

        elif backgroundType == XOPPPageBackground.TYPE_PIXMAP:
            self.__filename = backgroundET.get("filename").strip()
            self.__domain = backgroundET.get("domain").strip()

        elif backgroundType == XOPPPageBackground.TYPE_SOLID:
            color = xopp_to_color_opacity(backgroundET.get("color"))
            self.__color = color[0]
            self.__opacity = color[1]

            style = backgroundET.get("style").strip()
            if style == XOPPPageBackground.STYLE_GRAPH and "config" in backgroundET.attrib:
                self.__style = XOPPPageBackground.STYLE_GRAPH_BORDER
                self.__config = backgroundET.get("config")
            else:
                self.__style = style

        else:
            raise XOPPInvalidBackgroundTypeException("Invalid background type found!")

        self.__type = backgroundType



    def toET(self, fileversion, containerET=None):
        if containerET is None:
            backgroundET = ET.Element("background")
        else:
            backgroundET = ET.SubElement(containerET, "background")

        backgroundET.set("type", self.__type)
        if self.__type == XOPPPageBackground.TYPE_PDF:
            backgroundET.set("pageno", str(self.__pageno + 1) + "ll")
            if self.__filename is not None:
                backgroundET.set("filename", self.__filename)
                backgroundET.set("domain", self.__domain)

        elif self.__type == XOPPPageBackground.TYPE_PIXMAP:
            backgroundET.set("filename", self.__filename)
            backgroundET.set("domain", self.__domain)

        elif self.__type == XOPPPageBackground.TYPE_SOLID:
            if self.__style == XOPPPageBackground.STYLE_GRAPH_BORDER:
                backgroundET.set("style", XOPPPage.BACKGROUND_STYLE_GRAPH)
                backgroundET.set("config", self.__config)
            else:
                backgroundET.set("style", self.__style)

            backgroundET.set("color", color_opacity_to_xopp(self.__color, self.__opacity))

        else:
            raise XOPPProblemOfficerException("Problem, officer?")




"""
A page of the XournalPP document
"""
class XOPPPage(object):
    def __init__(self):
        self.__width = decimal.Decimal("0.00000000")
        self.__height = decimal.Decimal("0.00000000")
        self.__layers = []
        self.__background = XOPPPageBackground()


    def duplicate(self):
        xoppPage = XOPPPage()
        xoppPage.__background = self.__background.duplicate()
        self.__width = decimal.Decimal(self.getWidth())
        self.__height = decimal.Decimal(self.getHeight())

        self.__layers = []
        for i in self.getLayers():
            self.addLayer(i.duplicate())



    def getWidth(self):
        return self.__width

    def setWidth(self, width):
        self.__width = decimal.Decimal(width)

    def getHeight(self):
        return self.__height

    def setHeight(self, height):
        self.__height = decimal.Decimal(height)

    def addLayer(self, layer):
        self.__layers.append(layer)

    def getLayer(self, idx):
        if idx < 0 or idx >= self.numLayers():
            raise XOPPNonExistentLayerException("Error: non-existent layer with idx %d!" % (idx,))

        return self.__layers[idx]

    def removeLayer(self, idx):
        if idx < 0 or idx >= self.numLayers():
            raise XOPPNonExistentLayerException("Error: non-existent layer with idx %d!" % (idx,))

        layer = self.__layers[idx]
        return layer


    def exchangeLayer(self, idx1, idx2):
        if idx1 < 0 or idx1 >= self.numLayers():
            raise XOPPNonExistentLayerException("Error: non-existent layer with idx %d!" % (idx1,))

        if idx2 < 0 or idx2 >= self.numLayers():
            raise XOPPNonExistentLayerException("Error: non-existent layer with idx %d!" % (idx2,))

        if idx1 == idx2:
            return

        tmp = self.__layers[idx1]
        self.__layers[idx1] = self.__layers[idx2]
        self.__layers[idx2] = tmp


    def numLayers(self):
        return len(self.__layers)


    def getBackground(self):
        return self.__background





    @staticmethod
    def fromET(fileversion, pageET):
        if fileversion == "4" and pageET.tag == "page":
            xoppPage = XOPPPage()

            xoppPage.setWidth(pageET.get("width"))
            xoppPage.setHeight(pageET.get("height"))

            background = xoppPage.getBackground()

            for i in pageET:
                if i.tag == "background":
                    background.fromET(fileversion, i)

                elif i.tag == "layer":
                    #print("<layer>")
                    xoppPage.addLayer(XOPPLayer.fromET(fileversion, i))
                    #print("</layer>")

            return xoppPage
        return None



    def toET(self, fileversion, containerET=None):
        if fileversion == "4":
            if containerET is None:
                pageET = ET.Element("page")
            else:
                pageET = ET.SubElement(containerET, "page")

            pageET.set("width", str(self.getWidth()))
            pageET.set("height", str(self.getHeight()))

            self.__background.toET(fileversion, pageET)

            for i in range(0, self.numLayers()):
                currLayer = self.getLayer(i)
                currLayer.toET(fileversion, pageET)

            return pageET
        return None


    def __repr__(self):
        return self.getLayer(0).__repr__()