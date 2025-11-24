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


"""
An arbitrary text
"""
class XOPPText(object):
    def __init__(self):
        self.__font = ""
        self.__size = decimal.Decimal('0.00000000')
        self.__x = decimal.Decimal('0.00000000')
        self.__y = decimal.Decimal('0.00000000')
        self.__color = ""
        self.__opacity = ""
        self.__textContent = ""


    def duplicate(self):
        xoppText = XOPPText()
        xoppText.setFont(self.getFont())
        xoppText.setSize(self.getSize())
        location = self.getLocation()
        xoppText.setLocation(location[0], location[1])
        xoppText.setColor(self.getColor())
        xoppText.setOpacity(self.getOpacity())
        xoppText.setTextContent(self.getTextContent())
        return xoppText



    def getFont(self):
        return self.__font

    def setFont(self, font):
        self.__font = font

    def getSize(self):
        return self.__size

    def setSize(self, size):
        self.__size = decimal.Decimal(size)

    def getX(self):
        return self.__x

    def setX(self, x):
        self.__x = decimal.Decimal(x)

    def getY(self):
        return self.__y

    def setY(self, y):
        self.__y = decimal.Decimal(y)

    def getLocation(self):
        return (self.__x, self.__y,)

    def setLocation(self, x, y):
        self.__x = decimal.Decimal(x)
        self.__y = decimal.Decimal(y)

    def getColor(self):
        return self.__color

    def setColor(self, color):
        self.__color = color

    def getOpacity(self):
        return self.__opacity

    def setOpacity(self, opacity):
        self.__opacity = opacity

    def getTextContent(self):
        return self.__textContent

    def setTextContent(self, textContent):
        self.__textContent = textContent



    @staticmethod
    def fromET(fileversion, textET):
        if fileversion == "4" and textET.tag == "text":
            xoppText = XOPPText()
            xoppText.setSize(textET.get("size"))
            xoppText.setLocation(
                textET.get("x"),
                textET.get("y")
            )
            xoppText.setFont(textET.get("font"))
            xoppText.setTextContent(textET.text)

            color = xopp_to_color_opacity(textET.get("color"))
            xoppText.setColor(color[0])
            xoppText.setOpacity(color[1])

            return xoppText
        return None



    def toET(self, fileversion, containerET):
        if fileversion == "4":
            if containerET is None:
                textET = ET.Element("text")
            else:
                textET = ET.SubElement(containerET, "text")

            textET.text = self.getTextContent()
            textET.set("size", str(self.getSize()))
            textET.set("x", str(self.getX()))
            textET.set("y", str(self.getY()))
            textET.set("color", color_opacity_to_xopp(self.getColor(), self.getOpacity()))
            textET.set("font", self.getFont())

            # What are these?
            textET.set("ts", "0")
            textET.set("fn", "")

            return textET
        return None