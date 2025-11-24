# Xournal++ Handler library

[Xournal++](https://xournalpp.github.io/) is a wonderful note-taking software that I used during my university studies.\
It derived from the original [Xournal](https://sourceforge.net/projects/xournal/) program, which I also used.

This library is aimed at manipulating the files made with Xournal++ (.xopp extension), within Python programs.



## Features

- Ability to load xopp files as XOPPData instances;
- Ability to save XOPPData instances as xopp files;
- Ability to add/remove/edit XOPPStrokes, XOPPImages, XOPPTexImages, XOPPTexts, XOPPLayers and XOPPPages;



## Current limitations

This library was not used too much, so there may be still some problems to fix and features missing.\
Some of missing features are:

- No support for audio recording features;
- No easy way to retrieve XOPPStrokes/XOPPImages/XOPPTexImages, if their position in the document is unknown (i.e. the page and the layer);
As of now, there's no support for audio recording features.
- There's still no "anchor" between an element and its container (e.g. there's no way to tell if a layer belongs to a page, an element to a layer and so on);



## How to use

You may use the available `Makefile` to run the test script I wrote. Just type `make`.\
The file `test_1.py` was used to test:

- Reading from a xopp file;
- Writing to a xopp file;
- Setting a PDF background;
- Adding a XOPPStroke;
- Checking for the contents of a XOPPText;

To install the library, place the directory `src/xournalpphandler` wherever you desire, and add something like the following:

```
export PYTHONPATH=$PYTHONPATH:<absolute path to parent dir of xournalpphandler>
```

to your `.bashrc` file or similar, depending on the shell you use.\
Now, `xournalpphandler` will be available to your Python scripts.

To get started, read the above-mentioned script, and the library itself, as its code is very easy to read.\
If I have the time, I might expand this section.


The script `xournalpp_packer.sh` was provided in order to easily pack/unpack xopp files, if needed.\
I used it mostly for debugging purposes, in particular, to verify if the XML tags/attributes/values were correctly generated.



## Dependencies

This library depends on [lxml](https://lxml.de/) to write XML files.



## Copyright

Xournal++ is distributed under the GPLv2 license, but this library is released under the MIT license.


The test image `bird-vintage-floral-postcard-15929770032sR.jpg` is available in public domain at the address [https://www.publicdomainpictures.net/en/view-image.php?image=348588&picture=bird-vintage-floral-postcard](https://www.publicdomainpictures.net/en/view-image.php?image=348588&picture=bird-vintage-floral-postcard).
