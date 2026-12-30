"""Unit tests for the three Tajwid DFA rules.

Run from the repository root with:
    python -m unittest discover -s tests -v

These tests validate the project's current token-based model. They are not a
replacement for checking the Tajwid examples with a qualified teacher/source.
"""

import unittest

from tokenizer import tokenize
from rules.muttasil import build_muttasil_dfa
from rules.munfasil import build_munfasil_dfa
from rules.aridh import build_aridh_dfa


class TajwidDFATestCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.muttasil = build_muttasil_dfa()
        cls.munfasil = build_munfasil_dfa()
        cls.aridh = build_aridh_dfa()

    @staticmethod
    def detect(dfa, arabic_text):
        """Tokenize Arabic text and run the selected DFA."""
        return dfa.run(tokenize(arabic_text))

    # Mad Wajib Muttasil: M followed immediately by H in the same word.
    def test_muttasil_positive_ja_a(self):
        self.assertTrue(self.detect(self.muttasil, "جَاءَ"))

    def test_muttasil_positive_as_samaa(self):
        self.assertTrue(self.detect(self.muttasil, "السَّمَاءِ"))

    def test_muttasil_negative_hamzah_in_next_word(self):
        self.assertFalse(self.detect(self.muttasil, "بِمَا أُنزِلَ"))

    def test_muttasil_negative_without_mad_hamzah_pattern(self):
        self.assertFalse(self.detect(self.muttasil, "مِنْ بَعْدِ"))

    # Mad Jaiz Munfasil: M, then a word boundary S, then H.
    def test_munfasil_positive_bima_unzila(self):
        self.assertTrue(self.detect(self.munfasil, "بِمَا أُنزِلَ"))

    def test_munfasil_positive_fi_anfusikum(self):
        self.assertTrue(self.detect(self.munfasil, "فِي أَنفُسِكُمْ"))

    def test_munfasil_negative_hamzah_in_same_word(self):
        self.assertFalse(self.detect(self.munfasil, "جَاءَ"))

    def test_munfasil_negative_without_mad_hamzah_pattern(self):
        self.assertFalse(self.detect(self.munfasil, "مِنْ بَعْدِ"))

    # Mad Aridh Lissukun: M-C-E when stopping at the end of the supplied text.
    def test_aridh_positive_al_alamin_when_stopping(self):
        self.assertTrue(self.detect(self.aridh, "الْعَالَمِينَ"))

    def test_aridh_positive_ar_rahim_when_stopping(self):
        self.assertTrue(self.detect(self.aridh, "الرَّحِيمِ"))

    def test_aridh_positive_qala_when_stopping(self):
        self.assertTrue(self.detect(self.aridh, "قَالَ"))

    def test_aridh_negative_when_continuing_after_qala(self):
        self.assertFalse(self.detect(self.aridh, "قَالَ مِنْ بَعْدِ"))

    def test_aridh_negative_without_mad_ending(self):
        self.assertFalse(self.detect(self.aridh, "مِنْ بَعْدِ"))

    def test_aridh_negative_silent_alif_after_plural_waw(self):
        # The final alif in قَالُوا is alif al-fariqa and is not pronounced.
        self.assertFalse(self.detect(self.aridh, "قَالُوا"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
