#!/bin/bash


# Copyright (c) 2025 Antonio Daniele Gialluisi

# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.




MODE_PACK="pack"
MODE_UNPACK="unpack"
MODE_ERROR="error"



help_prg() {
    echo "xournalpp_packer <xml_file> <xopp_file> (pack xml to xopp)"
    echo "xournalpp_packer <xopp_file> <xml_file> (unpack xopp to xml)"
    echo "xournalpp_packer (<xml_file>|<xopp_file>) (pack/unpack automatically, based on the file extension)"
}

pack_xopp() {
    srcPath="$1"
    destPath="$2"
    gzip -ck "$srcPath" > "$destPath"
}

unpack_xopp() {
    srcPath="$1"
    destPath="$2"
    gzip -cdk "$srcPath" > "$destPath"
}





## MAIN PROGRAM
if [ "$#" -lt 1 -o "$#" -gt 2 ]
then
    help_prg
    exit 1
fi


# Collect all info on the source path
srcPath="$1"
srcRealPath=$(realpath "$srcPath")
srcDirname=$(dirname "$srcRealPath")
srcBasename=$(basename "$srcRealPath")
srcExt=${srcBasename##*.}
[ "$srcExt" = "$srcBasename" ] && srcExt=""
[ "$srcExt" != "" ] && srcBasenameNoExt=${srcBasename%.*} || srcBasenameNoExt="$srcBasename"
srcExists=$(test -e "$srcRealPath" && echo -n 0 || echo -n "")
srcIsFile=$(test "$srcExists" -a -f "$srcRealPath" && echo -n 0 || echo -n "")
srcIsDir=$(test "$srcExists" -a -d "$srcRealPath" && echo -n 0 || echo -n "")


# Source path checks
if [ ! "$srcExists" ]
then
    printf "Error: Source file \"%s\" does not exist!\n" "$srcPath"
    exit 2
fi

if [ "$srcExists" -a ! "$srcIsFile" ]
then
    printf "Error: Source file \"%s\" is not a valid regular file!\n" "$srcPath"
    exit 2
fi

if [ "$srcExt" != "xopp" -a "$srcExt" != "xml" ]
then
    printf "Error: Source file must have \"xopp\" or \"xml\" extension. %s found!\n" "$srcExt"
    exit 3
fi




# Make destination according to number of arguments
if [ "$#" -eq 1 ]
then
    destPath="$srcPath"
    destRealPath=$(realpath "$destPath")
    destBasename=$(basename "$destRealPath")
    destDirname=$(dirname "$destRealPath")
    destExt=${destBasename##*.}
    destBasenameNoExt=${destBasename%.*}

    [ "$destExt" = "xopp" ] && destExt="xml" || destExt="xopp"
    destBasename="$destBasenameNoExt"."$destExt"
    destPath="$destDirname"/"$destBasename"
    destRealPath=$(realpath "$destPath")

    destExists=$(test -e "$destRealPath" && echo -n 0 || echo -n "")
    destIsFile=$(test "$destExists" -a -f "$destRealPath" && echo -n 0 || echo -n "")
    destIsDir=$(test "$destExists" -a -d "$destRealPath" && echo -n 0 || echo -n "")


else
    # Two arguments
    destPath="$2"
    destRealPath=$(realpath "$destPath")
    destDirname=$(dirname "$destRealPath")
    destBasename=$(basename "$destRealPath")
    destExt=${destBasename##*.}
    [ "$destExt" = "$destBasename" ] && destExt=""
    [ "$destExt" != "" ] && destBasenameNoExt=${destBasename%.*} || destBasenameNoExt="$destBasename"
    destExists=$(test -e "$destRealPath" && echo -n 0 || echo -n "")
    destIsFile=$(test "$destExists" -a -f "$destRealPath" && echo -n 0 || echo -n "")
    destIsDir=$(test "$destExists" -a -d "$destRealPath" && echo -n 0 || echo -n "")

fi


# Destination path checks
if [ "$destExists" -a ! "$destIsFile" -a ! "$destIsDir" ]
then
    echo "Error: Destination file is not a valid path!"
    exit 4
fi



if [ "$destIsFile" ]
then
    if [ "$srcExt" = "xml" -a "$destExt" = "xopp" ]
    then
        mode="$MODE_PACK"

    elif [ "$srcExt" = "xopp" -a "$destExt" = "xml" ]
    then
        mode="$MODE_UNPACK"

    else
        printf "Error: Invalid pair of extensions \"%s\" and \"%s\"" "$srcExt" "$destExt"
        exit 5
    fi


elif [ "$destIsDir" ]
then
    if [ "$srcExt" = "xml" ]
    then
        mode="$MODE_PACK"

    elif [ "$srcExt" = "xopp" ]
    then
        mode="$MODE_UNPACK"

    else:
        printf "Error: Invalid extension \"%s\"" "$srcExt"
        exit 6
    fi
fi




if [ "$mode" = "$MODE_PACK" ]
then
    pack_xopp "$srcPath" "$destPath"
else
    unpack_xopp "$srcPath" "$destPath"
fi