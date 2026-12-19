# User Story Mapping — Jeff Patton

**Source**: Jeff Patton (with Peter Economy), *User Story Mapping: Discover the Whole Story, Build the Right Product*, O'Reilly, 2014, ISBN 978-1-491-90490-9. PDF of **324 pages**, extractable text.

**Pagination**: printed page 1 is PDF page 47. The mapping is **printed page = PDF page − 46**. Front matter uses Roman numerals: **Roman page = PDF page − 2** (`xi` = PDF 13, `xxix` = PDF 31). All references (`p. 137`) point to the **printed page**, never to the PDF page.

**Nature of the file**: PDF of the English edition, with a real text layer — therefore citable by page, unlike the Chinese scan that used to sit on the shelf. Its `startxref` is corrupted: `pypdf` repairs it on its own, but `qpdf --check` must be run before automating any extraction.

## Scope: a slice, not the whole book

This folder covers the chapters that deal with **slicing work** — the only question the kit had no owner to settle. The rest of the book is named, not digested.

| File | Chapters | Pages | Content |
|---|---|---|---|
| `01-building-less.md` | 2-3 | 21-50 | "there's always too much to do", outcome vs. feature, the three definitions of MVP, building less than the minimum |
| `02-slicing-by-value.md` | 10-12 | 131-166 | cake and cupcakes, the three sizes of a story, rocks, epics and themes, opportunity → discovery → delivery, workshops, evaluation |
| `03-small-steps-and-just-in-time.md` | 4, 16-17 | 51-66, 217-246 | walking skeleton, delivery budget, da Vinci, story workshop, *split and thin*, Good-Better-Best, asteroids |
| `04-limits-and-collisions.md` | — | — | what the book does not give, collisions with Cohn and Torres, design of the skill |

**Chapters set aside and why**: 1 and 5-9 (narrative, *backbone*, cards and conversations) describe how to make a map, not slicing; they are cited occasionally when they illuminate a rule. 13-15 (opportunities, discovery, validated learning) overlap `mapping-opportunities`, `generating-solutions` and `conducting-weekly-customer-interviews`: digesting them here would create a second owner. 18 (learning in production) belongs to measurement, outside the kit.

## What the book does not provide

- **No named catalogue of slicing patterns.** Patton gives *moves* (slice by outcome, by workflow step, by business rule, by acceptance criteria, by Good-Better-Best), not a numbered list. A skill that claimed to cite "pattern 7" would be making it up.
- **No definitive MVP definition.** Three definitions coexist (p. 33-35) and the author accepts the word's ambiguity; he prefers *minimum viable solution*.
- **No measurement method.** The book says "use metrics" (p. 153-154) without saying which ones: that is `framing-outcomes`, or nothing.
- **No prioritization rule.** He rejects feature-based prioritization (p. 29) and refers back to the outcome; choosing between two outcomes remains outside the book.

## Extraction defects to declare

- **`Y ou` for `You`**: 182 occurrences, a kerning artifact on uppercase Y at the start of a word. Any quotation must reconstruct the word, and flag it if the letter matters.
- **16 pages without usable text** (figures, plates, blank pages): maps, diagrams and photos are not extractable. The digests describe only what the prose says about them; no figure is reconstructed.
- **Tables are sometimes flattened** (columns lost); each case encountered is flagged in the relevant file.

## Place in the kit

The book owns only one skill: `story-slicing`. It does not replace `user-stories` (readiness, INVEST, Cohn's smells) or `mapping-opportunities` (structure of the problem space). It answers a single question: **this work is too big — where and how should it be sliced?**
