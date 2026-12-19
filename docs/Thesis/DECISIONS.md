# Decisions, and what he may want to overrule

Ten calls. Each is stated with what was done and what the alternative was.

## 1. Volume titles are the plan's, not the published edition's

This folder names the volumes by the plan's cut: Classical and Symmetric Failure, Public-Key Failure,
Post-Quantum and Proof-System Failure, Systems and Multiparty Failure, plus the companion. The four
volumes already built as PDFs carry a different set: *Threat Models*, *The Attack Manual: Families of
Failure, Part One*, *Part Two*, and *The Control Arm: Proof of Nothing*. Those are two different
editions, and mapping one title set onto the other is not something the record supports: the published
set is a curated theory-and-defence edition at 97 to 125 pages a volume, and this folder is the
catalogue edition the plan sized at 2,212 body pages.

**Overrule if** the folder should carry the published titles. It is a rename of five directories and
their headings, nothing structural.

## 2. The retained block is a companion here, numbered there

The plan took RET out of the numbered series into an unnumbered companion of 190 items. The repository
still numbers it `C1181`–`C1370` inside the same suite. This folder follows the plan for the book and
the repository for the numbers: it is the last of the five parts, called a companion, with its items
listed by their suite numbers.

**Overrule if** the companion should be dropped from the folder, or promoted to Volume V.

## 3. MPC sits in Volume IV

The plan's one moved boundary: MPC went from Volume III to Volume IV when the retained block left,
because keeping it in III left 613 pages against 356. ZK stayed in III because a proof system is a
primitive in this suite.

**Overrule if** threshold protocols belong with the proof systems after all.

## 4. Blocks are chapters, one to one

21 blocks, 21 chapters: 6 in Volume I, 4 in II, 4 in III, 6 in IV, 1 in the companion. No block is
split across two chapters and no chapter covers two blocks.

**Overrule if** a block is too long for one chapter (RSA at 116 items and ECC at 141 are the two
candidates) and should split, which costs nothing because the numbering does not follow chapters.

## 5. META is a chapter, not an appendix

The 13 suite meta-gates are the last chapter of Volume IV rather than an appendix. They are items with
numbers and tiers like everything else, and they are the volume's own evidence that the suite holds
together.

**Overrule if** they read as apparatus rather than content.

## 6. The published four-volume edition is not indexed here

Its PDFs and manuscripts are outside the repository and its chapter map does not follow these blocks.
Indexing it as if it were this book would have produced a folder that describes two structures at once.
It is recorded in `PROVENANCE.md` instead.

**Overrule if** the folder should mirror the published edition, in which case the chapter map changes
and the block index becomes back matter.

## 7. Tiers are shown as the suite records them, including the gaps

A block with no items in a tier says so rather than hiding the tier. The gaps at this commit:
eight blocks have no `extra` items (CLS, MAC, AEAD, HBS, ZK, MPC, PROT, META); HBS has neither
`advanced` nor `extra`; HW has no `easy` items; CHN is `extra` only; META is `medium` only. Every
chapter page states what is present and what is not.

**Overrule if** an empty tier should simply be omitted rather than named.

## 8. Item titles are the registry's, with the redundant label dropped

Titles come from the auto-generated registry table. Where a title opens with its own number (`C24: ...`),
the label is dropped from the row because the Item column already carries it. Nothing else is changed:
the rest of the title is verbatim, and no title was rewritten, shortened or reworded.

Two items sit in a block their subject does not obviously match: `C22` (differential-privacy gradient
clipping guard) and `C23` (mXSS parser differential) are in the block-cipher block `BLK`, and the
registry's tier list puts them there. The folder follows the registry rather than re-sorting them.

**Overrule if** the book's titles should be editorially rewritten for print. That is a separate pass and
should happen in one place, not here.

## 9. No prose was written

Front matter and back matter carry structure and pointers. The preface is a stub that says what it must
carry rather than a draft. Writing a preface into an index folder would have put unverified prose where
a reader expects the book.

**Overrule if** you want the front matter drafted here.

## 10. Plates and covers are indexed, not included

No image is in the folder. The plate programme and the jackets exist outside the repo, and the 84-plate
set was cut to the three-volume structure, so it does not map onto these 21 chapters. `plates/README.md`
says what a four-volume plate plan needs: 26 images.

**Overrule if** the images should be pulled in and named chapter by chapter; that needs the files, which
are not in the repository.
