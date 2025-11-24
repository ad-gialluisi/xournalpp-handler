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


from .utils import *



class XOPPStrokePoint(object):
    def __init__(self, x=None, y=None):
        self.__x = decimal.Decimal(0)
        self.__y = decimal.Decimal(0)
        if x is not None:
            self.__x = decimal.Decimal(x)
        if y is not None:
            self.__y = decimal.Decimal(y)

    def get(self):
        return (self.__x, self.__y)

    def set(self, x, y):
        self.__x = decimal.Decimal(x)
        self.__y = decimal.Decimal(y)

    def getX(self):
        return self.__x

    def setX(self, x):
        self.__x = decimal.Decimal(x)

    def getY(self):
        return self.__y

    def setY(self, y):
        self.__y = decimal.Decimal(y)


    def translate(self, xoff, yoff):
        self.__x = decimal.Decimal(self.__x + xoff)
        self.__y = decimal.Decimal(self.__y + yoff)




"""
The main means of drawing in Xournal++
"""
class XOPPStroke(object):
    TOOL_HIGHLIGHTER = "highlighter"
    TOOL_PEN = "pen"

    # These are the default sizes used within Xournal++
    # These can't be set to an arbitrary value
    SIZE_VERYFINE = 0.42
    SIZE_FINE = 0.85
    SIZE_MEDIUM = 1.41
    SIZE_THICK = 2.26
    SIZE_VERYTHICK = 5.67

    STYLE_DASH = "dash"
    STYLE_DASHDOT = "dashdot"
    STYLE_DOT = "dot"

    # Default opacity for Highlighter in percentage
    # This is non-settable from within Xournal++,
    # moreover, it doesn't seem to make much difference
    # as Xournal++, automatically sets 50% on highlighters
    # and 100% on pens.
    OPACITY_DEFAULT = 50

    # Black color as default
    COLOR_DEFAULT = 0x000000



    def __init__(self):
        self.__tool = XOPPStroke.TOOL_PEN
        self.__color = XOPPStroke.COLOR_DEFAULT
        self.__opacity = XOPPStroke.OPACITY_DEFAULT
        self.__width = decimal.Decimal(XOPPStroke.SIZE_MEDIUM)
        self.__fill = None
        self.__style = None
        self.__points = []



    def duplicate(self):
        xoppStroke = XOPPStroke()
        xoppStroke.setTool(self.getTool())
        xoppStroke.setColor(self.getColor())
        xoppStroke.setOpacity(self.getOpacity())
        xoppStroke.setWidth(self.getWidth())
        xoppStroke.setFill(self.getFill())
        xoppStroke.setStyle(self.getStyle())
        xoppStroke.setPoints(self.getPoints())
        return xoppStroke


    def getTool(self):
        return self.__tool

    def isHighlighter(self):
        return self.__tool == XOPPStroke.TOOL_HIGHLIGHTER

    def isPen(self):
        return self.__tool == XOPPStroke.TOOL_PEN

    def setTool(self, tool):
        self.__tool = tool

    def getColor(self):
        return self.__color

    def setColor(self, color):
        self.__color = color


    """
    This doesn't seem to work in general.
    Xournal++ seems to only consider the used tool, not the actual
    opacity value
    """
    def getOpacity(self):
        return self.__opacity

    def setOpacity(self, opacity):
        self.__opacity = opacity


    def getFill(self):
        return self.__fill

    def setFill(self, fill):
        if fill is None:
            self.__fill = fill
        else:
            self.__fill = decimal.Decimal(fill)


    def getWidth(self):
        return self.__width

    def setWidth(self, width):
        self.__width = decimal.Decimal(width)


    def setStyle(self, style):
        self.__style = style

    def getStyle(self):
        return self.__style


    def getPoints(self):
        return list(self.__points)

    def __getPoints(self):
        tuples = []
        for i in self.__points:
            tuples.append(i.get())
        return tuples

    def setPoints(self, *points):
        self.__points.clear()
        for i in points:
            self.__points.append(i)



    def getPoint(self, idx):
        if idx < 0 or idx >= len(self.__points):
            raise XOPPInvalidPointIndex("Error: non-existent point with idx %d" % (idx,))

        return self.__points[idx]


    def addPoint(self, x, y, idx=None):
        point = XOPPStrokePoint(x, y)

        if idx is None:
            self.__points.append(point)
        elif idx < 0:
            self.__point.insert(0, point)
        else:
            self.__point.insert(idx, point)

        return point


    def removePoint(self, idx=None):
        if idx < 0 or idx >= len(self.__points):
            raise XOPPInvalidPointIndex("Error: non-existent point with idx %d" % (idx,))

        p = self.__points[idx]
        return p


    def translate(self, xoff, yoff):
        for i in self.__points:
            i.translate(xoff, yoff)


    @staticmethod
    def fromET(fileversion, strokeET):
        if fileversion == "4" and strokeET.tag == "stroke":
            xoppStroke = XOPPStroke()

            coords = stroke_text_to_coordinates(strokeET.text)
            for i in coords:
                xoppStroke.addPoint(i[0], i[1])

            color = xopp_to_color_opacity(strokeET.get("color"))
            xoppStroke.setColor(color[0])

            # Convert from byte value to percentage
            bval = color[1]
            pval = int((bval / 255) * 100)
            xoppStroke.setOpacity(pval)

            xoppStroke.setTool(strokeET.get("tool"))
            xoppStroke.setWidth(strokeET.get("width"))

            if "fill" in strokeET.attrib:
                # Convert from byte value to percentage
                bval = int(strokeET.get("fill"))
                pval = int((bval / 255) * 100)
                xoppStroke.setFill(pval)

            return xoppStroke
        return None



    def toET(self, fileversion, containerET):
        if fileversion == "4":
            if containerET is None:
                strokeET = ET.Element("stroke")
            else:
                strokeET = ET.SubElement(containerET, "stroke")

            coordinates = self.__getPoints()
            strokeET.text = coordinates_to_stroke_text(coordinates)
            strokeET.set("tool", self.getTool())

            # Convert from percentage to byte value
            pval = self.getOpacity()
            bval = (255 * pval) // 100
            strokeET.set("color", color_opacity_to_xopp(self.getColor(), bval))

            strokeET.set("width", str(self.getWidth()))

            fill = self.getFill()
            if fill is not None:
                # Convert from percentage to byte value
                bval = (255 * fill) // 100
                strokeET.set("fill", str(bval))

            style = self.getStyle()
            if style is not None:
                strokeET.set("style", style)

            # These doesn't seem to change
            #strokeET.set("ts", "0")
            #strokeET.set("fn", "")
            strokeET.set("capStyle", "round")

            return strokeET
        return None



    def __str__(self):
        rappr = {
            "tool": self.__tool,
            "color": self.__color,
            "opacity": self.__opacity,
            "width": self.__widths,
            "points": self.__points,
            "fill": self.__fill,
        }
        return str(rappr)