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
import gzip
import pdb

from .XOPPPage import *


"""
Class representing the contents of a .xopp file, produced by Xournal++
"""
class XOPPData(object):
    CURR_FILEVERSION = "4"


    def __init__(self):
        self.__creator = ""
        self.__fileVersion = XOPPData.CURR_FILEVERSION
        self.__title = ""
        self.__preview = ""
        self.__pages = []



    def duplicate(self):
        xoppData = XOPPData()
        xoppData.setCreator(self.getCreator())
        xoppData.setFileVersion(self.getFileVersion())
        xoppData.setTitle(self.getTitle())
        xoppData.setPreview(self.getPreview())

        for i in self.__pages:
            xoppData.addPage(i.duplicate())



    def getCreator(self):
        return self.__creator

    def setCreator(self, creator):
        self.__creator = creator

    def getTitle(self):
        return self.__title

    def setTitle(self, title):
        self.__title = title

    def getPreview(self):
        return self.__preview

    def setPreview(self, preview):
        self.__preview = preview

    def getFileVersion(self):
        return self.__fileVersion

    def setFileVersion(self, fileVersion):
        self.__fileVersion = fileVersion




    def addPage(self, xoppPage):
        self.__pages.append(xoppPage)

    def getPage(self, idx):
        if idx < 0 or idx >= self.numPages():
            raise XOPPNonExistentPageException("Error: Non-existent page with idx %d" % (idx,))

        return self.__pages[idx]

    def numPages(self):
        return len(self.__pages)

    def removePage(self, idx):
        if idx < 0 or idx >= self.numPages():
            raise XOPPNonExistentPageException("Error: Non-existent page with idx %d" % (idx,))

        p = self.pages[idx]
        return p



    def setBackgroundSolid(self, color, opacity, style):
        for i in self.__pages:
            i.getBackground().setBackgroundSolid(color, opacity, style)

    def setBackgroundPDF(self, filename):
        for n, i in enumerate(self.__pages):
            i.getBackground().setBackgroundPDF(filename, n)

    def setBackgroundPixMap(self, filename):
        for i in self.__pages:
            i.getBackground().setBackgroundPixMap(filename)



    """
    Methods to extract/save on instances of lxml ET.Element/SubElement
    """
    @staticmethod
    def fromET(xoppDataET):
        if xoppDataET.tag == "xournal" and "fileversion" in xoppDataET.attrib:
            xoppData = XOPPData()
            xoppData.setCreator(xoppDataET.get("creator"))
            xoppData.setFileVersion(xoppDataET.get("fileversion").strip())

            fileVersion = xoppData.getFileVersion()

            if fileVersion == "4":
                for i in xoppDataET:
                    if i.tag == "title":
                        #print("<title/>")
                        xoppData.setTitle(i.text)
                    elif i.tag == "preview":
                        #print("<preview/>")
                        xoppData.setPreview(i.text)
                    elif i.tag == "page":
                        #print("<page>")
                        xoppData.addPage(XOPPPage.fromET(fileVersion, i))
                        #print("</page>")

                return xoppData
        return None



    def toET(self, containerET=None):
        if containerET == None:
            xoppDataET = ET.Element("xournal")
        else:
            xoppDataET = ET.SubElement(containerET, "xournal")

        fileVersion = self.getFileVersion()

        xoppDataET.set("creator", self.getCreator())
        xoppDataET.set("fileversion", fileVersion)
        titleET = ET.SubElement(xoppDataET, "title")
        titleET.text = self.getTitle()
        previewET = ET.SubElement(xoppDataET, "preview")
        previewET.text = self.getPreview()

        #pdb.set_trace()

        for i in range(0, self.numPages()):
            currPage = self.getPage(i)
            # print(currPage)
            currPage.toET(fileVersion, xoppDataET)

        return xoppDataET



    """
    Methods to extract from/save to XML strings
    """
    @staticmethod
    def readFromXMLString(data):
        xoppDataET = ET.fromstring(data)
        return XOPPData.fromET(xoppDataET)



    def writeToXMLString(self):
        xoppDataET = self.toET()
        return b"<?xml version=\"1.0\" standalone=\"no\"?>\n" + ET.tostring(xoppDataET, pretty_print=True, encoding="utf-8")



    """
    Methods to extract from/save to .xopp files
    """
    @staticmethod
    def readFromFile(xoppPath):
        gf = gzip.open(xoppPath)
        xmlContent = gf.read()
        gf.close()
        return XOPPData.readFromXMLString(xmlContent)


    def writeToFile(self, xoppPath):
        data = self.writeToXMLString()
        gf = gzip.open(xoppPath, "wb")
        gf.write(data)
        gf.close()
