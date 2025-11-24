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



from .XOPPImage import *
from .XOPPStroke import *
from .XOPPText import *
from .XOPPExceptions import *



"""
A layer of the Xournal++ document.
"""
class XOPPLayer(object):
    ELM_STROKE = 0
    ELM_TEXT = 1
    ELM_TEXIMAGE = 2
    ELM_IMAGE = 3
    ELM_TYPES = (ELM_STROKE, ELM_TEXT, ELM_TEXIMAGE, ELM_IMAGE,)



    def __init__(self):
        """
        In Xournal++, an element's depth is given from the instant it is drawn.
        In other words, more recent strokes (higher depth) are put ahead in respect
        to older ones (lower depth).
        In the .xopp file, strokes are saved in increasing temporal order, meaning,
        first the older strokes, then the newer ones.
        """

        # Contains all the type of elements, grouped by type
        self.__elementsByType = {
            XOPPLayer.ELM_STROKE: [],
            XOPPLayer.ELM_TEXT: [],
            XOPPLayer.ELM_TEXIMAGE: [],
            XOPPLayer.ELM_IMAGE: []
        }

        # Parallel dictionary to __elementsByType
        # This contains, the elements' assigned depth, in the exact indexes
        # they reside in __elementsByType
        self.__elementsByTypeDepth = {
            XOPPLayer.ELM_STROKE: [],
            XOPPLayer.ELM_TEXT: [],
            XOPPLayer.ELM_TEXIMAGE: [],
            XOPPLayer.ELM_IMAGE: []
        }

        # Maximum and minimum depth value
        self.__minimumReachedDepth = 0
        self.__maximumReachedDepth = 0

        # Collection of depths, each depth correspond to exactly one element found in __elementsByType.
        # This means that this list, creates a list of elements in increasing order of depth, regardless
        # of the actual type of the element.
        self.__sortedDepths = []
        self.__name = None




    def getName(self):
        return self.__name


    def setName(self, name):
        self.__name = name




    def duplicate(self):
        xoppLayer = XOPPLayer()
        xoppLayer.setName(self.getName())

        for elmType in XOPPLayer.ELM_TYPES:
            for idx, oldelm in enumerate(self.__elementsByType[elmType]):
                element = oldelm.duplicate()
                depth = self.__elementsByTypeDepth[elmType][idx]
                xoppLayer.__elementsByType[elmType].append(element)
                xoppLayer.__elementsByTypeDepth.append(depth)

        xoppLayer.__sortedDepths = list(self.__sortedDepths)

        return xoppLayer



    """
    Strokes
    """
    def addStroke(self, stroke, depth=None):
        self.__addElement(stroke, XOPPLayer.ELM_STROKE, depth)

    def addStrokes(self, strokes, depth=None):
        self.__addElements(strokes, XOPPLayer.ELM_STROKE, depth)

    def getStroke(self, idx):
        return self.__getElementByIdx(XOPPLayer.ELM_STROKE, idx)

    def getStrokeByDepth(self, depth):
        return self.__getElementByDepth(XOPPLayer.ELM_STROKE, depth)

    def getStrokeIdx(self, stroke):
        return self.__getElementIdx(XOPPLayer.ELM_STROKE, stroke)

    def getStrokeDepth(self, stroke):
        return self.__getElementDepth(XOPPLayer.ELM_STROKE, stroke)

    def getStrokes(self):
        return self.__getElements(XOPPLayer.ELM_STROKE)

    def setStroke(self, idx, stroke):
        self.__setElement(XOPPLayer.ELM_STROKE, stroke, idx)

    def removeStroke(self, idx):
        self.__removeElement(XOPPLayer.ELM_STROKE, idx)

    def removeStrokes(self, indexes):
        self.__removeElements(XOPPLayer.ELM_STROKE, indexes)

    def numOfStrokes(self):
        return self.__numberOfElements(XOPPLayer.ELM_STROKE)



    """
    Texts
    """
    def addText(self, text, depth=None):
        self.__addElement(text, XOPPLayer.ELM_TEXT, depth)

    def addTexts(self, texts, depth=None):
        self.__addElements(texts, XOPPLayer.ELM_TEXT, depth)

    def getText(self, idx):
        return self.__getElementByIdx(XOPPLayer.ELM_TEXT, idx)

    def getTextByDepth(self, depth):
        return self.__getElementByDepth(XOPPLayer.ELM_TEXT, depth)

    def getTextIdx(self, text):
        return self.__getElementIdx(XOPPLayer.ELM_TEXT, text)

    def getTextDepth(self, text):
        return self.__getElementDepth(XOPPLayer.ELM_TEXT, text)

    def getTexts(self):
        return self.__getElements(XOPPLayer.ELM_TEXT)

    def setText(self, idx, text):
        self.__setElement(XOPPLayer.ELM_TEXT, text, idx)

    def removeText(self, idx):
        self.__removeElement(XOPPLayer.ELM_TEXT, idx)

    def removeTexts(self, indexes):
        self.__removeElements(XOPPLayer.ELM_TEXT, indexes)

    def numOfTexts(self):
        return self.__numberOfElements(XOPPLayer.ELM_TEXT)



    """
    TexImages
    """
    def addTexImage(self, texImage, depth=None):
        self.__addElement(texImage, XOPPLayer.ELM_TEXIMAGE, depth)

    def addTexImages(self, texImages, depth=None):
        self.__addElements(texImages, XOPPLayer.ELM_TEXIMAGE, depth)

    def getTexImage(self, idx):
        return self.__getElementByIdx(XOPPLayer.ELM_TEXIMAGE, idx)

    def getTexImageByDepth(self, depth):
        return self.__getElementByDepth(XOPPLayer.ELM_TEXIMAGE, depth)

    def getTexImageIdx(self, texImage):
        return self.__getElementIdx(XOPPLayer.ELM_TEXIMAGE, texImage)

    def getTexImageDepth(self, texImage):
        return self.__getElementDepth(XOPPLayer.ELM_TEXIMAGE, texImage)

    def getTexImages(self):
        return self.__getElements(XOPPLayer.ELM_TEXIMAGE)

    def setTexImage(self, idx, texImage):
        self.__setElement(XOPPLayer.ELM_TEXIMAGE, texImage, idx)

    def removeTexImage(self, idx):
        self.__removeElement(XOPPLayer.ELM_TEXIMAGE, idx)

    def removeTexImages(self, indexes):
        self.__removeElements(XOPPLayer.ELM_TEXIMAGE, indexes)

    def numOfTexImages(self):
        return self.__numberOfElements(XOPPLayer.ELM_TEXIMAGE)



    """
    Images
    """
    def addImage(self, image, depth=None):
        self.__addElement(image, XOPPLayer.ELM_IMAGE, depth)

    def addImages(self, images, depth=None):
        self.__addElements(images, XOPPLayer.ELM_IMAGE, depth)

    def getImage(self, idx):
        return self.__getElementByIdx(XOPPLayer.ELM_IMAGE, idx)

    def getImageByDepth(self, depth):
        return self.__getElementByDepth(XOPPLayer.ELM_IMAGE, depth)

    def getImageIdx(self, image):
        return self.__getElementIdx(XOPPLayer.ELM_IMAGE, image)

    def getImageDepth(self, image):
        return self.__getElementDepth(XOPPLayer.ELM_IMAGE, image)

    def getImages(self):
        return self.__getElements(XOPPLayer.ELM_IMAGE)

    def setImage(self, idx, image):
        self.__setElement(XOPPLayer.ELM_IMAGE, image, idx)

    def removeImage(self, idx):
        self.__removeElement(XOPPLayer.ELM_IMAGE, idx)

    def removeImages(self, indexes):
        self.__removeElements(XOPPLayer.ELM_IMAGE, indexes)

    def numOfImages(self):
        return self.__numberOfElements(XOPPLayer.ELM_IMAGE)






    def getAllElementsByDepth(self):
        elements = []
        for i in self.__sortedDepths:
            elements.append(self.getElementByDepth(i))
        return elements


    def getElementByDepth(self, depth):
        for i in XOPPLayer.ELM_TYPES:
            element = self.__getElementByDepth(i, depth)
            if element != None:
                return element

        return None





    """
    These private/protected methods are used to add/remove and, in general,
    to manipulate elements
    """
    def __addElement(self, element, elmType, depth=None):
        if depth == None:
            depth = self.__maximumReachedDepth + 1

        if element in self.__elementsByType[elmType]:
            raise XOPPElementAlreadyBelongingToLayerException("Error: element already belongs to the Layer!")

        if depth in self.__sortedDepths:
            raise XOPPElementDepthAlreadyUsedException("Error: depth %d, is already used!" % (depth,))

        self.__elementsByType[elmType].append(element)
        self.__elementsByTypeDepth[elmType].append(depth)

        if depth < self.__minimumReachedDepth:
            self.__minimumReachedDepth = depth

        elif depth > self.__maximumReachedDepth:
            self.__maximumReachedDepth = depth

        # Properly sort elements in `__sortedDepths`
        self.__addDepthToSortedDepths(depth)



    def __addElements(self, elements, elmType, depth=None):
        for i in elements:
            self.__addElement(i, elmType, depth)
            if depth != None:
                depth += 1



    def __getElementByIdx(self, elmType, idx):
        if idx < 0 or idx >= len(self.__elementsByType[elmType]):
            return None
        return self.__elementsByType[elmType][idx]



    def __getElementByDepth(self, elmType, depth):
        depthFoundAt = -1

        if depth in self.__elementsByTypeDepth[elmType]:
            depthFoundAt = self.__elementsByTypeDepth[elmType].index(depth)

        element = None
        if depthFoundAt != -1:
            element = self.__elementsByType[elmType][depthFoundAt]

        return element



    def __getElementIdx(self, elmType, element):
        idxFoundAt = -1

        if element in self.__elementsByType[elmType]:
            idxFoundAt = self.__elementsByType[elmType].index(element)

        return None if idxFoundAt == -1 else idxFountAt



    def __getElementDepth(self, elmType, element):
        idx = self.__getElementIdx(elmType, element)
        if idx != None:
            return self.__elementsByTypeDepth[elmType][idx]

        return None



    def __getElements(self, elmType):
        return list(self.__elementsByType[elmType])



    def __setElement(self, elmType, element, idx):
        if idx < 0 or idx > len(self.__elementsByType[elmType]):
            raise XOPPInvalidElementIndexOfGivenTypeException("Error: non-existing element index \"%d\" for the given type!" % (idx,))

        self.__elementsByType[elmType][idx] = element



    def __removeElement(self, elmType, idx):
        if idx < 0 or idx > len(self.__elementsByType[elmType]):
            raise XOPPInvalidElementIndexOfGivenTypeException("Error: non-existing element index \"%d\" for the given type!" % (idx,))

        depth = self.__elementsByTypeDepth[elmType][idx]
        self.elementsByDepth.remove(depth)
        del self.__elementsByTypeDepth[elmType][idx]
        del self.__elementsByType[elmType][idx]



    def __clearElements(self, elmType):
        depths = list(self.__elementsByTypeDepth[elmType])
        self.__elementsByTypeDepth[elmType].clear()
        self.__elementsByType[elmType].clear()
        for i in depths:
            self.elementsByDepth.remove(i)



    def __removeElements(self, elmType, indexes):
        indexes.sort()
        indexes.reverse()
        for i in indexes:
            self.__removeElement(elmType, i)



    def __numberOfElements(self, elmType):
        return len(self.__elementsByType[elmType])



    def __addDepthToSortedDepths(self, depth):
        start = 0
        end = len(self.__sortedDepths) - 1
        middle = 0
        found = False

        while start <= end:
            middle = (start + end) // 2

            v = self.__sortedDepths[middle]
            if depth > v:
                start = middle + 1
                middle = start

            elif depth < v:
                end = middle - 1
                middle = end

            else:
                found = True
                start = end + 1

        if found:
            raise XOPPElementDepthAlreadyUsedException("Error: depth %d, is already used!" % (depth,))
        else:
            middle = 0 if middle < 0 else middle
            self.__sortedDepths.insert(middle, depth)



    @staticmethod
    def fromET(fileversion, layerET):
        if fileversion == "4" and layerET.tag == "layer":
            xoppLayer = XOPPLayer()

            if "name" in layerET.attrib:
                xoppLayer.setName(layerET.get("name"))

            for graphicalET in layerET:
                if graphicalET.tag == "stroke":
                    xoppLayer.addStroke(XOPPStroke.fromET(fileversion, graphicalET))

                elif graphicalET.tag == "image":
                    xoppLayer.addImage(XOPPImage.fromET(fileversion, graphicalET))

                elif graphicalET.tag == "text":
                    xoppLayer.addText(XOPPText.fromET(fileversion, graphicalET))

                elif graphicalET.tag == "teximage":
                    xoppLayer.addTexImage(XOPPTexImage.fromET(fileversion, graphicalET))

            return xoppLayer
        return None



    def toET(self, fileversion, containerET):
        if fileversion == "4":
            if containerET is None:
                layerET = ET.Element("layer")
            else:
                layerET = ET.SubElement(containerET, "layer")

            if self.getName() is not None:
                layerET.set("name", self.getName())

            elementsByDepth = self.getAllElementsByDepth()
            for i in elementsByDepth:
                i.toET(fileversion, layerET)

            return layerET
        return None



    def __repr__(self):
        return "Elements: %d" % (len(self.__sortedDepths),)
