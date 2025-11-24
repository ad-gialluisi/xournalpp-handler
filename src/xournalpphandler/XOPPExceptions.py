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



from .utils import CustomException



class XOPPNonExistentPageException(CustomException):
    def __init__(self, message):
        super().__init__(message)


class XOPPNonExistentLayerException(CustomException):
    def __init__(self, message):
        super().__init__(message)


class XOPPElementAlreadyBelongingToLayerException(CustomException):
    def __init__(self, message):
        super().__init__(message)


class XOPPElementDepthAlreadyUsedException(CustomException):
    def __init__(self, message):
        super().__init__(message)


class XOPPInvalidElementIndexOfGivenTypeException(CustomException):
    def __init__(self, message):
        super().__init__(message)


class XOPPInvalidPointIndex(CustomException):
    def __init__(self, message):
        super().__init__(message)


class XOPPInvalidBackgroundTypeException(CustomException):
    def __init__(self, message):
        super().__init__(message)



"""
This exception is used for absurd situations that in theory, should never occur
"""
class XOPPProblemOfficerException(CustomException):
    def __init__(self, message):
        super().__init__(message)
