# -*- coding: utf-8 -*-
"""
Core classes for chandas.

@author: Avinash Vora
"""

from __future__ import absolute_import, division, print_function, unicode_literals

import logging
import re

from chandas import syllabize
from indic_transliteration import sanscript

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(asctime)s {%(filename)s:%(lineno)d}: %(message)s"
)


class Akshara(object):
    """An akshara, with an optional mātrā value."""
    def __init__(self, chars, matra=None):
        """Initialize an Akshara.

        Args:
          chars (unicode): The characters that make up this akshara.
          matra (int): The number of mātrās in this akshara.
        """
        self.chars = chars
        self.matra = matra

    def __str__(self):
        return self.chars

    @classmethod
    def from_text(cls, text):
        """Syllabify text and return a list of Akshara objects."""
        return [cls(c) for c in syllabize.get_syllables(text)]


class Gana(object):
    """A Gana, which is a triplet of laghu/guru syllables."""
    def __init__(self, pattern):
        """Initialize a Gana.

        Args:
          pattern (unicode): A three-character string of L and G.
        """
        self.pattern = pattern

    def __str__(self):
        return self.pattern


class Pada(object):
    """A pada (quarter) of a verse."""
    def __init__(self, aksharas, yati=None):
        """Initialize a Pada.

        Args:
          aksharas ([Akshara]): A list of Aksharas that make up the pada.
          yati (int): The position of the yati (caesura).
        """
        self.aksharas = aksharas
        self.yati = yati

    def __str__(self):
        return ''.join(str(a) for a in self.aksharas)


class Vrtta(object):
    """A vr̥tta (meter) in Indian prosody."""
    def __init__(self, name, pattern=None, ganas=None, regexp=None):
        """Initialize a Vrtta.

        Args:
          name (unicode): The name of the vr̥tta.
          pattern (unicode): A string of L and G that defines the vr̥tta.
          ganas ([Gana]): A list of Ganas that defines the vr̥tta.
          regexp (unicode): A regular expression that can be used to identify
            the vr̥tta.
        """
        self.name = name

    def __str__(self):
        return self.name