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



def xopp_to_color_opacity(color):
    color = color.strip().upper()
    return (int("0x" + color[1:7], 16), int("0x" + color[7:], 16))


def color_opacity_to_xopp(color, opacity):
    return "#" + hex(color << 8 | opacity)[2:].upper()


def stroke_text_to_coordinates(pointsText):
    values = pointsText.split(" ")
    valSz = len(values)

    if valSz % 2 != 0:
        values.append("0")
        valSz += 1

    points = []
    for i in range(0, valSz, 2):
        x = values[i]
        y = values[i + 1]
        points.append((x, y,))

    return points


def coordinates_to_stroke_text(coordinates):
    values = []
    for i in coordinates:
        values.append(str(i[0]))
        values.append(str(i[1]))

    return " ".join(values)






class CustomException(Exception):
    def __init__(self, message):
        super().__init__(message)