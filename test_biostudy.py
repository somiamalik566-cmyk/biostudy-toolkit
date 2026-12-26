import unittest
from biostudy import analyze, normalize, read_fasta


class BioStudyTests(unittest.TestCase):
    def test_composition(self):
        result = analyze("ACGTACGN")
        self.assertEqual(result["length"], 8)
        self.assertEqual(result["gc_percent"], 57.14)
        self.assertEqual(result["N"], 1)
        self.assertEqual(result["reverse_complement"], "NCGTACGT")
        self.assertEqual(result["rna"], "ACGUACGN")

    def test_case_and_spaces(self):
        self.assertEqual(normalize("ac gt\nN"), "ACGTN")

    def test_unknown(self):
        self.assertIsNone(analyze("NNNN")["gc_percent"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze("ACGX")
        with self.assertRaises(ValueError):
            normalize(" ")

    def test_fasta(self):
        self.assertEqual(list(read_fasta(">one\nAC\nGT\n>two\nNN")),
                         [("one", "ACGT"), ("two", "NN")])

    def test_empty_fasta_record(self):
        with self.assertRaises(ValueError):
            list(read_fasta(">empty\n>ok\nACGT"))


if __name__ == "__main__":
    unittest.main()
