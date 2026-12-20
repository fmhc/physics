# Triangle trimer coverings of the body-centred cubic lattice: local pair moves and their linear conservation laws

**Finn Hinrichsen — working draft 0.4, 20 December 2026.** Not submitted, not peer reviewed. Release
[`trimer-bcc-v0.4`](https://github.com/fmhc/physics/releases/tag/trimer-bcc-v0.4).

*Kurz auf Deutsch:* Arbeitsentwurf zu Überdeckungen des raumzentrierten kubischen Gitters mit Dreiecken (Trimeren) und
zu den linearen Erhaltungsgrößen der Zwei-Trimer-Umlagerungen. Es ist ein Entwurf, kein fertiges Paper: Der Text enthält
Stichpunkte, Entwurfssätze und offene Randnotizen in eckigen Klammern, teils auf Deutsch. Text und Rechnungen sind
überwiegend mit KI-Werkzeugen entstanden (Claude, Codex, Antigravity). Keine Messdaten. Text CC BY 4.0.

## What it contains

- Exact kernels of the pair-move relation matrix over ℚ and over 𝔽₃ on finite tori, and their extension to all box
  sizes through a local symbol with finite certificates (computer-assisted; partly resting on results from the
  literature, as stated in the text).
- Since 0.3: the integral structure of the relations. For every box size the nonzero Smith invariant factors are 1 and
  exactly 3, 3, 3 (Proposition "integral structure and Smith factors").
- New in 0.4 (20 December 2026): winding conservation modulo 3 is proved for every L ≥ 4, so the 𝔽₃ kernel is the span of
  site functions, the constant and the three windings for every L ≥ 4; the windings are the dual basis of the three
  torsion classes (corollary after the proposition); the computer inputs of the proposition have a written-out
  certificate and an end-to-end check. Version 0.3 is kept unchanged in [`../trimer-bcc-v0.3/`](../trimer-bcc-v0.3/README.md).
- A comparison with triangle coverings of the face-centred cubic lattice, enumerations of frozen coverings and an
  appendix on tube geometries, each with its own status note.

## How far it has been checked

- The parts from November were read internally by a second AI model during drafting; nobody outside the project has
  reviewed them.
- The new parts were read by two other AI models (Codex; a model run through the Antigravity command-line tool) in three rounds on 20 December 2026. They
  followed the arguments by hand and could **not** run code. After the third round one notational correction remained; it is
  made in this version, which nobody has read since.
- A separate role with its own code and no target values recomputed the catalogue, the symbol, ranks, Smith forms and
  windings for small boxes; all values agree (same model family as the author; details in the reproducibility package).
- All computations share the same definitions of triangles and hexads. The run archives of the November computations are
  not public; the scripts for the new proposition are in
  [`reproducibility/trimer-smith-20261210`](../../../reproducibility/trimer-smith-20261210/README.md).
- No statement is made about the phase or dynamics of any quantum model.

## Files

| File | Content |
|---|---|
| [`paper.pdf`](paper.pdf) | the draft (33 pages) |
| `main.tex`, `sections/` | LaTeX sources, without the internal source comments |
