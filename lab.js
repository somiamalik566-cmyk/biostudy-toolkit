"use strict";
(function (root) {
  function analyzeDNA(input) {
    const seq = input.replace(/\s/g, "").toUpperCase();
    if (!seq) throw new Error("Enter a DNA sequence first.");
    if (/[^ACGTN]/.test(seq)) throw new Error("Use only A, C, G, T or N.");
    const counts = { A: 0, C: 0, G: 0, T: 0, N: 0 };
    for (const b of seq) counts[b]++;
    const known = seq.length - counts.N;
    const complement = { A: "T", C: "G", G: "C", T: "A", N: "N" };
    return {
      length: seq.length, counts,
      gc: known ? 100 * (counts.G + counts.C) / known : null,
      reverse: Array.from(seq).reverse().map(b => complement[b]).join(""),
      rna: seq.replace(/T/g, "U")
    };
  }
  if (typeof module === "object" && module.exports) module.exports = { analyzeDNA };
  else root.analyzeDNA = analyzeDNA;
})(typeof globalThis !== "undefined" ? globalThis : this);
