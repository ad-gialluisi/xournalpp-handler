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



"""
An imported image
"""
class XOPPImage(object):
    def __init__(self):
        self.__imgdata = ""
        self.__left = decimal.Decimal('0.00000000')
        self.__top = decimal.Decimal('0.00000000')
        self.__right = decimal.Decimal('0.00000000')
        self.__bottom = decimal.Decimal('0.00000000')



    def duplicate(self):
        xoppImage = XOPPImage()
        xoppImage.setImageData(self.getImageData())
        bounds = self.getBounds()
        xoppImage.setBounds(bounds[0], bounds[1], bounds[2], bounds[3])
        return xoppImage




    def getImageData(self):
        return self.__imgdata

    def setImageData(self, imgdata):
        self.__imgdata = imgdata



    def getBounds(self):
        return (self.__left, self.__top, self.__right, self.__bottom)

    def setBounds(self, left, top, right, bottom):
        self.__left = decimal.Decimal(left)
        self.__top = decimal.Decimal(top)
        self.__right = decimal.Decimal(right)
        self.__bottom = decimal.Decimal(bottom)


    def setLeft(self, left):
        self.__left = decimal.Decimal(left)

    def getLeft(self):
        return self.__left

    def setTop(self, top):
        self.__top = decimal.Decimal(top)

    def getTop(self):
        return self.__top

    def setRight(self, right):
        self.__right = decimal.Decimal(right)

    def getRight(self):
        return self.__right

    def setBottom(self, bottom):
        self.__bottom = decimal.Decimal(bottom)

    def getBottom(self):
        return self.__bottom



    @staticmethod
    def fromET(fileversion, imageET):
        if fileversion == "4" and imageET.tag == "image":
            xoppImage = XOPPImage()
            xoppImage.setBounds(
                imageET.get("left"),
                imageET.get("top"),
                imageET.get("right"),
                imageET.get("bottom"))
            xoppImage.setImageData(imageET.text)
            return xoppImage

        return None



    def toET(self, fileversion, containerET=None):
        if fileversion == "4":
            if containerET is None:
                imageET = ET.Element("image")
            else:
                imageET = ET.SubElement(containerET, "image")

            imageET.text = self.getImageData()
            imageET.set("left", str(self.getLeft()))
            imageET.set("top", str(self.getTop()))
            imageET.set("right", str(self.getRight()))
            imageET.set("bottom", str(self.getBottom()))
            return imageET
        return None



"""
This is a TEX image, that is, a rendered image of a Tex mathematical expression.
"""
class XOPPTexImage(XOPPImage):
    def __init__(self):
        super().__init__()
        self.__latexText = ""


    def duplicate(self):
        xoppTexImage = XOPPTexImage()
        xoppTexImage.setImageData(self.getImageData())
        bounds = self.getBounds()
        xoppTexImage.setBounds(bounds[0], bounds[1], bounds[2], bounds[3])
        xoppTexImage.setLatexText(self.getLatexText())
        return xoppTexImage


    def getLatexText(self):
        return self.__latexText


    def setLatexText(self, latexText):
        self.__latexText = latexText



    @staticmethod
    def fromET(fileversion, texImageET):
        if fileversion == "4" and texImageET.tag == "teximage":
            xoppTexImage = XOPPTexImage()
            xoppTexImage.setBounds(
                texImageET.get("left"),
                texImageET.get("top"),
                texImageET.get("right"),
                texImageET.get("bottom")
            )
            xoppTexImage.setLatexText(texImageET.get("text"))
            xoppTexImage.setImageData(texImageET.text)
            return xoppTexImage
        return None



    def toET(self, fileversion, containerET=None):
        if fileversion == "4":
            if containerET is None:
                texImageET = ET.Element("teximage")
            else:
                texImageET = ET.SubElement(containerET, "teximage")

            texImageET.text = self.getImageData()
            texImageET.set("left", str(self.getLeft()))
            texImageET.set("top", str(self.getTop()))
            texImageET.set("right", str(self.getRight()))
            texImageET.set("bottom", str(self.getBottom()))
            texImageET.set("text", self.getLatexText())
            return texImageET
        return None
