# Triangle trimer coverings of the body-centred cubic lattice: local pair moves and their linear conservation laws

**Finn Hinrichsen — working draft 0.3, 11 December 2026.** Not submitted, not peer reviewed. Release
[`trimer-bcc-v0.3`](https://github.com/fmhc/physics/releases/tag/trimer-bcc-v0.3).

*Kurz auf Deutsch:* Arbeitsentwurf zu Überdeckungen des raumzentrierten kubischen Gitters mit Dreiecken (Trimeren) und
zu den linearen Erhaltungsgrößen der Zwei-Trimer-Umlagerungen. Es ist ein Entwurf, kein fertiges Paper: Der Text enthält
Stichpunkte, Entwurfssätze und offene Randnotizen in eckigen Klammern, teils auf Deutsch. Text und Rechnungen sind
überwiegend mit KI-Werkzeugen entstanden (Claude, Codex). Keine Messdaten. Text CC BY 4.0.

## What it contains

- Exact kernels of the pair-move relation matrix over ℚ and over 𝔽₃ on finite tori, and their extension to all box
  sizes through a local symbol with finite certificates (computer-assisted; partly resting on results from the
  literature, as stated in the text).
- New in 0.3 (10–11 December 2026): the integral structure of the relations. For every box size the nonzero Smith
  invariant factors are 1 and exactly 3, 3, 3 (Proposition "integral structure and Smith factors"), and the three
  factors correspond to the three windings (the remark after it).
- A comparison with triangle coverings of the face-centred cubic lattice, enumerations of frozen coverings and an
  appendix on tube geometries, each with its own status note.

## How far it has been checked

- The parts from November were read internally by a second AI model during drafting; nobody outside the project has
  reviewed them.
- The new proposition was read once by a second AI model on 11 December 2026. That reading followed the algebra by hand
  and did **not** rerun the computations; it found one wrong interpretation, corrected in this version. The part of the
  remark on windings written after that reading was read once more by the same model, again by hand.
- All computations share the same definitions of triangles and hexads. The run archives of the November computations are
  not public; the scripts for the new proposition are in
  [`reproducibility/trimer-smith-20261210`](../../../reproducibility/trimer-smith-20261210/README.md).
- No statement is made about the phase or dynamics of any quantum model.

## Files

| File | Content |
|---|---|
| [`paper.pdf`](paper.pdf) | the draft (31 pages) |
| `main.tex`, `sections/` | LaTeX sources, without the internal source comments |
