# Chapter 8: Microbial Genetics

> **Syllabus (✅ official, 15 hrs):** Structure and function of prokaryotic DNA; genetic code; plasmids; concepts of bacterial genetics and role of RNA and DNA; bacterial recombination (transformation, conjugation and transduction); types and importance of mutation.
> 📘 Reference: Prescott's Microbiology, Ch. "Bacterial Genome Replication and Expression", "Mechanisms of Genetic Variation"; Pelczar, Ch. "Microbial Genetics"; Brock, Ch. "Molecular Information Flow" and "Genetics of Bacteria and Archaea"; Tortora, Ch. 8 "Microbial Genetics".

---

## 8.1 Introduction – Basic Concepts of Bacterial Genetics

| Term | Definition |
|---|---|
| **Genetics** | Study of **heredity and variation** – how traits are inherited and how genes work. |
| **Gene** | A segment of DNA (or RNA in some viruses) that codes for a **functional product** (a polypeptide, rRNA or tRNA). |
| **Genome** | The **complete set of genetic material** of an organism (chromosome + plasmids in bacteria). |
| **Genotype** | The genetic makeup (genes) of an organism. |
| **Phenotype** | The observable characteristics produced by the genotype and environment. |
| **Allele** | Alternative form of a gene. |
| **Wild type** | The normal, most common form found in nature. |
| **Mutant** | An organism with a changed (mutated) gene. |
| **Recombination** | Exchange or combination of genes from two different DNA molecules to form a new combination. |

### Why are bacteria good models for genetics?
1. **Haploid** (one copy of each gene) – mutations show their effect immediately.
2. **Very fast growth** (20 min generation time) and huge populations (10⁹ cells/mL) – rare events can be detected.
3. **Small, simple genomes.**
4. Easy and cheap to grow on defined media; easy **selection** of mutants (antibiotic resistance, auxotrophy).
5. Natural gene transfer systems (transformation, conjugation, transduction) and plasmids.
- Much of molecular biology (DNA as genetic material, genetic code, operons, gene regulation, recombinant DNA) was discovered in *E. coli* and its phages.

### The central dogma of molecular biology (Francis Crick, 1958)
```
            Replication
           ┌─────────┐
           ▼         │
          DNA ───────┘
           │  Transcription          Translation
           └────────────→ RNA ────────────────→ Protein
               ◄────────
           Reverse transcription (retroviruses)
```
- **Replication:** DNA → DNA (copying genetic information before cell division).
- **Transcription:** DNA → RNA (by **RNA polymerase**).
- **Translation:** mRNA → protein (on **ribosomes**, using tRNA).
- Exceptions: **reverse transcription** (RNA → DNA; retroviruses like HIV), **RNA replication** (RNA viruses).

---

## 8.2 Evidence That DNA Is the Genetic Material (📘 frequently asked)

### 1. Griffith's transformation experiment (Frederick Griffith, 1928)
Used *Streptococcus pneumoniae* and mice:
- **S strain** (smooth, **capsulated**, virulent) → mouse **dies**.
- **R strain** (rough, **non-capsulated**, avirulent) → mouse **lives**.
- **Heat-killed S** → mouse **lives**.
- **Heat-killed S + live R** → mouse **dies**; **live S bacteria** recovered from the dead mouse.
- **Conclusion:** some "**transforming principle**" from dead S cells converted R cells into S cells (**transformation**).

### 2. Avery, MacLeod and McCarty (1944)
- Purified the transforming principle from S cells and treated it with enzymes:
  - **Protease** or **RNase** → transformation **still occurred**.
  - **DNase** → transformation **stopped**.
- **Conclusion:** the transforming principle is **DNA**.

### 3. Hershey–Chase experiment (1952)
- T2 bacteriophage labelled with **³²P (DNA)** or **³⁵S (protein)**, allowed to infect *E. coli*, then blended and centrifuged.
- **³²P (DNA) entered the bacteria**; ³⁵S (protein coat) stayed outside.
- **Conclusion:** **DNA** is the genetic material of phage.

### 4. RNA as genetic material
- **Fraenkel-Conrat and Singer (1957)** – reconstitution of **tobacco mosaic virus (TMV)** showed that **RNA** is the genetic material in some viruses.

```
Diagram: Griffith's experiment
Live S ───→ mouse dies          Live R ───→ mouse lives
Heat-killed S ───→ mouse lives  Heat-killed S + live R ───→ mouse dies (live S recovered)
```

---

## 8.3 Structure and Function of Prokaryotic DNA ⭐⭐

### 8.3.1 Chemical composition of DNA
- **DNA (deoxyribonucleic acid)** is a polymer of **nucleotides**.
- Each **nucleotide** = **nitrogenous base** + **deoxyribose sugar** (5-carbon) + **phosphate group**.
  - **Nucleoside** = base + sugar.
- **Bases:**
  - **Purines** (two rings): **adenine (A)** and **guanine (G)**.
  - **Pyrimidines** (one ring): **cytosine (C)** and **thymine (T)** (in RNA, **uracil (U)** replaces thymine).
- **Phosphodiester bonds** join the **3′-OH of one sugar to the 5′-phosphate of the next**, forming the **sugar–phosphate backbone**.
- **Chargaff's rules (1950):** in double-stranded DNA, **A = T** and **G = C**; so **purines = pyrimidines** (A + G = C + T). The **(G + C)%** varies between species (used in taxonomy).

### 8.3.2 Watson and Crick double helix model (1953) ⭐
Based on X-ray diffraction data of **Rosalind Franklin** and **Maurice Wilkins**.
1. DNA is a **double helix** of **two polynucleotide strands** wound around a common axis (right-handed; **B-form**).
2. The strands are **antiparallel**: one runs **5′→3′**, the other **3′→5′**.
3. The **sugar–phosphate backbone is outside**; **bases are inside**, stacked perpendicular to the axis.
4. Bases pair by **hydrogen bonds** (**complementary base pairing**):
   - **A = T (2 hydrogen bonds)**
   - **G ≡ C (3 hydrogen bonds)** – so high G+C DNA is more stable (higher melting temperature).
5. **Diameter: 2 nm (20 Å)**; one complete turn = **3.4 nm (34 Å)** = **10 base pairs** (10.5 bp in solution); distance between adjacent base pairs = **0.34 nm**.
6. The helix has a **major groove** and a **minor groove** (proteins bind here).
7. Complementarity explains **semiconservative replication**.

```
Diagram: DNA double helix and base pairing
  5′  P─S─A ═══ T─S─P  3′
      │           │
      P─S─G ≡≡≡ C─S─P
      │           │
      P─S─T ═══ A─S─P
      │           │
      P─S─C ≡≡≡ G─S─P
  3′                  5′
 (S = deoxyribose, P = phosphate; ═ 2 H-bonds, ≡ 3 H-bonds)
Labels: sugar–phosphate backbone, base pairs, hydrogen bonds, 5′ and 3′ ends,
antiparallel strands, major and minor groove, 3.4 nm per turn, 2 nm diameter.
```

### 8.3.3 Organization of prokaryotic DNA (bacterial chromosome)
1. **Usually a single, circular, double-stranded DNA** molecule (some exceptions: linear in *Borrelia burgdorferi* and *Streptomyces*; two chromosomes in *Vibrio cholerae*).
2. **Size:** *E. coli* ~**4.6 Mbp**, ~4,300 genes; *Mycoplasma genitalium* ~0.58 Mbp (~480 genes); *Streptomyces* ~8–10 Mbp.
3. Located in the **nucleoid**, not enclosed by a membrane.
4. **Compaction:** the 1.5 mm chromosome fits into a 2 µm cell by:
   - **Supercoiling** – negative supercoils introduced by **DNA gyrase (topoisomerase II)**; target of **quinolone** antibiotics (ciprofloxacin, nalidixic acid).
   - **Looped domains** – about 50–100 (or more) independently supercoiled loops attached to a protein core/membrane.
   - **Nucleoid-associated proteins** (HU, H-NS, IHF, Fis) – histone-like (true histones absent in bacteria; present in many archaea).
5. **Genes are closely packed**, with very little non-coding DNA (~88% of the *E. coli* genome is coding).
6. **Few or no introns.**
7. Genes are often organized in **operons** – several genes under one promoter, transcribed together as **polycistronic mRNA** (e.g. *lac* operon).
8. Has **one origin of replication (oriC)** and a **terminus (ter)**.
9. Additional DNA: **plasmids**, **transposons**, **prophages**, **genomic islands** (e.g. pathogenicity islands).

### Prokaryotic vs eukaryotic DNA
| Feature | Prokaryotic DNA | Eukaryotic DNA |
|---|---|---|
| Location | Nucleoid (cytoplasm) | Nucleus (+ mitochondria, chloroplasts) |
| Shape | Usually circular | Linear |
| Number | Usually one chromosome | Many chromosomes |
| Proteins | Histone-like proteins (HU, H-NS) | **Histones** → nucleosomes, chromatin |
| Introns | Rare | Common |
| Non-coding DNA | Very little | Large amounts (repetitive DNA) |
| Operons | Common (polycistronic) | Rare (monocistronic) |
| Origins of replication | Single (oriC) | Many |
| Plasmids | Common | Rare |
| Telomeres | Absent (circular) | Present |

### 8.3.4 Functions of DNA
1. **Storage of genetic information** (instructions for all proteins and RNA).
2. **Replication** – transmits information faithfully to daughter cells.
3. **Expression** – information is transcribed to RNA and translated to proteins (controls phenotype).
4. **Variation** – mutation and recombination provide raw material for evolution.
5. Regulatory sequences (promoters, operators) control **when genes are expressed**.

### 8.3.5 DNA replication in bacteria ⭐
**Semiconservative replication** – each daughter DNA has **one old (parental) strand and one new strand**; proved by **Meselson and Stahl (1958)** using ¹⁵N/¹⁴N and density-gradient centrifugation.

**Features in bacteria:**
- Begins at **a single origin (oriC)** and proceeds **bidirectionally** with **two replication forks** → forms a **theta (θ) structure** (seen by John Cairns, 1963) → ends at the **terminus (ter)**.
- Rate: about **1,000 nucleotides per second per fork**; *E. coli* chromosome replicated in ~40 min.
- **Rolling circle replication** in some plasmids (during conjugation) and phages.

**Enzymes and proteins:**
| Enzyme/protein | Function |
|---|---|
| **DnaA** | Binds oriC, initiates replication (opens DNA) |
| **Helicase (DnaB)** | **Unwinds** the double helix (breaks H-bonds) |
| **Single-strand binding proteins (SSB)** | Keep strands apart, prevent re-pairing |
| **DNA gyrase (topoisomerase II)** | Relieves supercoiling (tension) ahead of the fork |
| **Primase (DnaG)** | Synthesizes short **RNA primers** (DNA polymerase cannot start a new chain) |
| **DNA polymerase III** | **Main replicating enzyme**; adds nucleotides **5′→3′**; has **3′→5′ exonuclease (proofreading)** |
| **DNA polymerase I** | Removes **RNA primers** (5′→3′ exonuclease) and fills the gaps with DNA |
| **DNA ligase** | **Joins Okazaki fragments** (forms phosphodiester bond) |
| **Tus protein** | Stops replication at ter sites |

**Leading and lagging strands:**
- DNA polymerase synthesizes only **5′→3′**.
- **Leading strand:** synthesized **continuously** towards the fork.
- **Lagging strand:** synthesized **discontinuously** away from the fork as short **Okazaki fragments** (1,000–2,000 nucleotides in bacteria), later joined by ligase.

```
Diagram: Replication fork
 3′ ──────────────────────────────── 5′   parental strand
                 ◄── Leading strand (continuous) 5′──────────→3′
            ════╗ Helicase ▲ (fork moves →)   SSB proteins
                ╚═══════
     Lagging strand: 3′←──5′ (primer) 3′←──5′ (primer)   (Okazaki fragments)
 5′ ──────────────────────────────── 3′   parental strand
Labels: helicase, gyrase, SSB, primase, RNA primer, DNA polymerase III, leading
strand, lagging strand, Okazaki fragments, DNA polymerase I, ligase.
```

---

## 8.4 Role of RNA and DNA – Gene Expression ⭐

### 8.4.1 RNA – types and functions
**RNA (ribonucleic acid):** usually single-stranded; sugar **ribose**; base **uracil** instead of thymine.

| Type | Function | Features |
|---|---|---|
| **mRNA (messenger RNA)** | Carries the **genetic message** (codons) from DNA to ribosomes; template for protein synthesis | Short-lived (half-life ~2 min in bacteria); **polycistronic** in bacteria; has **Shine–Dalgarno sequence** (ribosome-binding site) |
| **tRNA (transfer RNA)** | **Carries specific amino acids** to the ribosome and reads codons with its **anticodon** | ~75–90 nucleotides; **cloverleaf** structure (L-shape in 3D); **CCA-3′ end** carries the amino acid; anticodon loop |
| **rRNA (ribosomal RNA)** | Structural and **catalytic** component of ribosomes (**23S rRNA acts as peptidyl transferase – a ribozyme**) | 16S (30S subunit), 23S and 5S (50S subunit); most abundant RNA (~80%) |
| Small regulatory RNAs (sRNA), tmRNA, RNase P RNA | Gene regulation, ribosome rescue, tRNA processing | 📘 |

```
Diagram: tRNA cloverleaf
              3′ A
                 C
                 C  ← amino acid attachment site (acceptor stem)
          5′ ─┐  │
              ═══ acceptor stem
   D loop  (   )     ( TΨC loop
              ═══
              (  )  ← variable loop
              ═══
             (   )  ← anticodon loop (reads mRNA codon)
             3 bases = anticodon
```

### DNA vs RNA ⭐
| Feature | DNA | RNA |
|---|---|---|
| Sugar | **Deoxyribose** (no OH at 2′) | **Ribose** (OH at 2′) |
| Bases | A, G, C, **T** | A, G, C, **U** |
| Strands | Usually **double-stranded** | Usually **single-stranded** |
| Structure | Double helix (B-form) | Folds into secondary structures (hairpins, cloverleaf) |
| Stability | **More stable** (no 2′-OH) | Less stable; easily hydrolysed by alkali |
| Chargaff's rule | A = T, G = C | Not applicable |
| Function | **Stores** genetic information | **Expresses** information (mRNA, tRNA, rRNA); genetic material in some viruses |
| Types | One main type | mRNA, tRNA, rRNA and others |
| Location in bacteria | Nucleoid, plasmids | Cytoplasm, ribosomes |
| Synthesis | Replication | Transcription |
| Life span | Long | mRNA short-lived |
| Catalytic activity | No (except artificial) | Some RNAs are catalytic (**ribozymes**) |

### 8.4.2 Transcription in bacteria (DNA → RNA)
- Enzyme: **RNA polymerase** – a single type in bacteria. **Core enzyme** (α₂ββ′ω) + **sigma (σ) factor** = **holoenzyme**. The **σ factor recognizes the promoter**.
- **Promoter:** DNA sequence upstream of a gene where RNA polymerase binds; bacterial consensus sequences: **−10 box (Pribnow box, TATAAT)** and **−35 box (TTGACA)**.
- **Steps:**
  1. **Initiation:** σ factor guides RNA polymerase to the promoter; DNA unwinds (open complex); synthesis starts (no primer needed).
  2. **Elongation:** RNA polymerase moves along the **template (antisense) strand** reading 3′→5′, synthesizing RNA **5′→3′**; σ factor is released.
  3. **Termination:** (a) **Rho-independent (intrinsic)** – GC-rich **hairpin** followed by a string of U's; (b) **Rho-dependent** – **Rho protein** (helicase) releases the RNA.
- **Rifampicin** inhibits bacterial RNA polymerase (β subunit) – used in TB treatment.

### 8.4.3 Translation (protein synthesis) in bacteria
- Takes place on **70S ribosomes** in the cytoplasm.
- **Steps:**
  1. **Initiation:** 30S subunit binds mRNA at the **Shine–Dalgarno sequence** (pairs with 16S rRNA); initiator **fMet-tRNA** (N-formylmethionine) binds the **start codon AUG** at the **P site**; 50S subunit joins → 70S initiation complex (needs initiation factors IF1, IF2, IF3 and GTP).
  2. **Elongation:** aminoacyl-tRNA enters the **A site** (with EF-Tu, GTP); **peptidyl transferase** (23S rRNA) forms a **peptide bond**; ribosome moves one codon (**translocation**, EF-G, GTP); empty tRNA leaves from the **E site**.
  3. **Termination:** a **stop codon (UAA, UAG, UGA)** enters the A site; **release factors** free the polypeptide; ribosome dissociates.
- **Coupled transcription–translation:** in bacteria, ribosomes begin translating mRNA **while it is still being transcribed** (no nuclear membrane).
- Antibiotics act here: streptomycin, tetracycline (30S); chloramphenicol, erythromycin (50S).

### 8.4.4 Gene regulation – the operon concept (📘 important concept of bacterial genetics)
**Operon (Jacob and Monod, 1961; Nobel 1965):** a cluster of **structural genes** transcribed together as one mRNA, controlled by a common **promoter** and **operator**, plus a **regulatory gene** that makes a repressor.

**The *lac* operon (inducible operon) of *E. coli*:**
- **Structural genes:** ***lacZ*** (**β-galactosidase** – splits lactose into glucose + galactose), ***lacY*** (**permease** – lactose uptake), ***lacA*** (transacetylase).
- **Regulatory gene *lacI*** makes the **repressor protein**.
- **No lactose:** repressor binds the **operator** → RNA polymerase is blocked → genes **OFF**.
- **Lactose present:** allolactose (**inducer**) binds the repressor → repressor changes shape and leaves the operator → genes **ON**.
- **Catabolite repression:** when glucose is present, cAMP is low, so the **CAP–cAMP** activator does not bind → lac operon is expressed only weakly even if lactose is present (explains diauxic growth).

**The *trp* operon (repressible operon):** genes for tryptophan synthesis are **ON** normally; when tryptophan is plentiful it acts as a **corepressor**, activating the repressor → genes **OFF**. Also controlled by **attenuation**.

```
Diagram: lac operon
  [lacI]──[P]──[O]──[lacZ]──[lacY]──[lacA]
    │ repressor protein
    ▼
 No lactose: repressor binds O → no transcription
 Lactose:    inducer + repressor → repressor leaves O → mRNA (Z,Y,A) → enzymes
```

---

## 8.5 The Genetic Code ⭐⭐

### Definition
The **genetic code** is the set of rules by which the **sequence of nucleotides in mRNA** (in groups of three, called **codons**) is translated into the **sequence of amino acids** in a protein.
- Deciphered by **Marshall Nirenberg and Heinrich Matthaei (1961)** (UUU = phenylalanine using poly-U), **Har Gobind Khorana** (synthetic repeating polymers) and **Robert Holley** (tRNA structure) – Nobel Prize 1968.

### Properties of the genetic code ⭐
1. **Triplet code:** each codon has **three nucleotides**. 4 bases → 4³ = **64 codons**.
2. **Universal:** the same codons code for the same amino acids in almost all organisms (minor exceptions: mitochondria, *Mycoplasma* uses **UGA for tryptophan**, some ciliates).
3. **Degenerate (redundant):** most amino acids have **more than one codon** (61 sense codons for 20 amino acids). E.g. leucine, serine, arginine have 6 codons each. Only **methionine (AUG)** and **tryptophan (UGG)** have one codon each.
4. **Non-overlapping:** each nucleotide is part of only one codon (in a given reading frame).
5. **Comma-less (no punctuation):** codons are read continuously without gaps.
6. **Unambiguous:** one codon codes for **only one** amino acid.
7. **Start codon:** **AUG** (codes for **N-formylmethionine** in bacteria and methionine in eukaryotes); occasionally GUG or UUG in bacteria.
8. **Stop (termination / nonsense) codons:** **UAA (ochre), UAG (amber), UGA (opal)** – do not code for any amino acid.
9. **Colinearity:** the order of codons in mRNA corresponds to the order of amino acids in the protein.
10. **Wobble hypothesis (Crick, 1966):** the **third base** of the codon can pair loosely (non-standard pairing) with the first base of the anticodon (e.g. G–U pairing, inosine). This explains degeneracy and why fewer than 61 tRNAs are needed.
11. **Polarity:** read in the **5′→3′** direction.

**Memory trick for stop codons:** "**U A**re **A**way, **U A**re **G**one, **U G**o **A**way" → UAA, UAG, UGA.

### Example
mRNA: 5′-**AUG** GCU UUU AAA **UAA**-3′
Protein: fMet – Ala – Phe – Lys – (stop)

---

## 8.6 Plasmids ⭐⭐

### Definition
**Plasmids** are **small, circular (sometimes linear), double-stranded, extrachromosomal DNA molecules** that **replicate independently** of the chromosome (**replicons** with their own origin of replication). They carry **non-essential** but often useful genes.
- Term coined by **Joshua Lederberg (1952)**.
- Size: about **1 kb to more than 1,000 kb**.
- Found in bacteria, archaea and some yeasts (2 µm plasmid of *Saccharomyces*).

### Properties
1. **Self-replicating** (have an **ori** site); use host enzymes.
2. **Copy number:** **low-copy** (1–2 per cell, usually large plasmids, stringent control, e.g. F plasmid) or **high-copy** (10–100+ per cell, small plasmids, relaxed control, e.g. ColE1, pUC).
3. **Not essential** for survival under normal conditions, but give a **selective advantage** in certain environments.
4. **Curing:** plasmids can be **lost** spontaneously or by treatment with **acridine orange, ethidium bromide, SDS** or high temperature – called **plasmid curing**.
5. **Incompatibility:** two plasmids with the same replication control system cannot coexist stably in the same cell (incompatibility groups – Inc groups).
6. **Transfer:** **conjugative** plasmids (carry *tra* genes – can transfer themselves) vs **non-conjugative** plasmids (can be mobilized by others).
7. **Episomes:** plasmids that can **integrate into the chromosome** (e.g. **F plasmid** → Hfr cells).

### Types of plasmids ⭐
| Type | Genes / function | Example |
|---|---|---|
| **1. F (fertility) plasmid** | Genes for **sex pilus** and **DNA transfer (tra genes)** – **conjugation** | F factor of *E. coli* (~100 kb) |
| **2. R (resistance) plasmids** | **Antibiotic resistance genes** (and heavy metal resistance). Consist of **RTF (resistance transfer factor)** + **r-determinant** (resistance genes). Often carry **transposons** | R100 (resistance to sulfonamide, streptomycin, chloramphenicol, tetracycline, mercury); plasmids carrying β-lactamases (ESBL, NDM-1) |
| **3. Col (colicinogenic) plasmids** | Code for **colicins** (bacteriocins) – proteins that kill other related bacteria | ColE1 of *E. coli* |
| **4. Virulence plasmids** | **Toxins, adhesins, invasion factors** | Enterotoxin (LT, ST) plasmids of ETEC; anthrax toxin plasmid pXO1 and capsule plasmid pXO2 of *B. anthracis*; *Shigella* invasion plasmid; *Yersinia* pYV |
| **5. Degradative (catabolic) plasmids** | Enzymes to degrade unusual compounds (**hydrocarbons, toluene, camphor, salicylate**) | **TOL** plasmid (toluene), CAM (camphor), OCT (octane) plasmids of *Pseudomonas putida* – bioremediation |
| **6. Tumour-inducing (Ti) plasmid** | Transfers **T-DNA** into plant cells → crown gall tumour | *Agrobacterium tumefaciens* – used for plant genetic engineering |
| **7. Metabolic / symbiotic plasmids** | Lactose fermentation, nitrogen fixation, nodulation (*nif*, *nod* genes) | *Rhizobium* Sym plasmid; lactose plasmids in *Lactococcus* (dairy) |
| **8. Cryptic plasmids** | No known function | Many |
| **9. Cloning vectors** (artificial) | Genetically engineered for gene cloning (ori + selectable marker + multiple cloning site) | **pBR322**, **pUC18/19** |

### Significance / applications of plasmids
1. **Spread of antibiotic resistance** among bacteria (R plasmids transferred by conjugation) – major public health problem (MDR bacteria, MRSA, ESBL producers).
2. **Virulence** of many pathogens.
3. **Bioremediation** (degradative plasmids).
4. **Genetic engineering:** plasmids are the most important **cloning vectors** (insulin, growth hormone production).
5. **Plant biotechnology:** Ti plasmid vectors.
6. **Bacteriocins** used as food preservatives (nisin, though chromosomally/transposon encoded in some strains).
7. **Epidemiology:** plasmid profiling used to trace outbreaks.

### Transposons (📘 related "jumping genes")
- **Transposable elements** = DNA segments that **move** from one location to another (chromosome ↔ plasmid) – discovered by **Barbara McClintock** in maize (Nobel 1983).
- **Insertion sequences (IS):** simplest; contain only the **transposase gene** flanked by **inverted repeats**.
- **Composite transposons (Tn):** carry extra genes (e.g. **antibiotic resistance**: Tn5 – kanamycin, Tn10 – tetracycline) between two IS elements.
- Cause **mutations** (insertional inactivation) and help spread resistance genes.

---

## 8.7 Bacterial Recombination – Gene Transfer ⭐⭐⭐

### Introduction
**Genetic recombination** is the process by which genetic material from two sources combines to form a **new combination of genes**.
- Bacteria do not reproduce sexually, but they exchange genes by **horizontal (lateral) gene transfer (HGT)**:
  1. **Transformation** – uptake of **naked DNA** from the environment.
  2. **Conjugation** – transfer of DNA through **direct cell-to-cell contact** (sex pilus).
  3. **Transduction** – transfer of DNA by a **bacteriophage**.
- Transfer is **one-way**: from a **donor** to a **recipient**; usually only part of the genome is transferred, forming a **merozygote** (partial diploid).
- The incoming DNA (exogenote) must **recombine** with the recipient's chromosome (endogenote) by **homologous recombination** (requires **RecA protein**) to be inherited – unless it is a replicating plasmid.

**Types of recombination:**
- **General (homologous) recombination:** between DNA molecules with **similar sequences**; requires **RecA**; occurs by crossing over (Holliday junction).
- **Site-specific recombination:** at specific sequences (e.g. **λ phage integration** at *attB*), no extensive homology needed.
- **Transposition / replicative recombination:** transposons moving.

### 8.7.1 Transformation ⭐

**Definition:** Transformation is the **uptake of free (naked) DNA fragments** from the surrounding medium by a **competent** recipient bacterium and their **incorporation** into its genome, resulting in a **change in genotype/phenotype**.

**History:** Griffith (1928) and Avery, MacLeod and McCarty (1944) – see 8.2.

**Naturally transformable bacteria:** *Streptococcus pneumoniae*, *Bacillus subtilis*, *Haemophilus influenzae*, *Neisseria gonorrhoeae*, *Acinetobacter*, *Helicobacter pylori*. (*E. coli* is not naturally competent – it is made competent artificially.)

**Competence:** the physiological state in which a cell **can take up DNA**. Usually occurs in **late log phase**; controlled by **competence factors** (small peptides – a quorum-sensing mechanism in *S. pneumoniae*), DNA-binding proteins, and autolysins that modify the wall.

**Mechanism (Gram-positive, e.g. *S. pneumoniae*, *B. subtilis*):**
1. **Release of DNA:** donor cells lyse and release DNA fragments (~10–20 kb, ~about 10–20 genes).
2. **Binding:** double-stranded DNA binds to **DNA-binding proteins/receptors** on the surface of the competent cell (usually type IV pilus-like apparatus).
3. **Uptake:** a **nuclease** degrades **one strand**; the **other single strand** enters the cell through a membrane channel (ComEC).
4. **Protection:** single-stranded DNA is coated by proteins (SsbB, DprA) to prevent degradation.
5. **Integration (recombination):** the ssDNA pairs with the **homologous region** of the recipient chromosome and replaces it by **RecA-mediated homologous recombination** → **heteroduplex** DNA.
6. **Replication/segregation:** after replication and division, one daughter cell carries the new gene → **transformant**.

*In Gram-negative bacteria (*Haemophilus*, *Neisseria*), uptake is specific for DNA containing **uptake signal sequences (USS)** of the same species, and dsDNA enters in a membrane vesicle (transformasome) before conversion to ssDNA.*

```
Diagram: Transformation
 Donor cell lyses → DNA fragments
          ↓
 Competent recipient: dsDNA binds receptor → one strand degraded →
 ssDNA enters → pairs with homologous chromosome region (RecA) →
 recombination (heteroduplex) → replication → transformed cell + normal cell
Labels: donor DNA fragment, receptor, nuclease, ssDNA, recipient chromosome,
homologous recombination, transformant.
```

**Artificial transformation (📘, used in genetic engineering):**
- **Chemical (CaCl₂) method:** *E. coli* cells treated with **ice-cold CaCl₂** then **heat shock (42 °C, ~90 s)** → membranes become permeable to plasmid DNA (Mandel and Higa, 1970).
- **Electroporation:** high-voltage electric pulses create temporary pores in the membrane.

**Significance:**
1. First proof that **DNA is the genetic material**.
2. Natural source of genetic variation and spread of **antibiotic resistance** (penicillin resistance in *S. pneumoniae* via mosaic PBP genes) and **capsule switching**.
3. **Genetic mapping** (co-transformation frequency of linked genes).
4. Basis of **recombinant DNA technology** (introducing plasmids into *E. coli*).

### 8.7.2 Conjugation ⭐⭐

**Definition:** Conjugation is the **transfer of genetic material (usually a plasmid, sometimes chromosomal genes) from a donor to a recipient bacterium by direct cell-to-cell contact**, through a **sex (conjugation) pilus** or mating bridge.

**Discovery:** **Joshua Lederberg and Edward Tatum (1946)** using **auxotrophic mutants** of *E. coli* K-12:
- Strain A: met⁻ bio⁻ thr⁺ leu⁺ thi⁺; Strain B: met⁺ bio⁺ thr⁻ leu⁻ thi⁻.
- Neither grew on **minimal medium** alone; when mixed, **prototrophic colonies (met⁺ bio⁺ thr⁺ leu⁺ thi⁺)** appeared at a frequency of about 1 in 10⁷.
- **Bernard Davis (1950) U-tube experiment:** the two strains separated by a **filter** (which let medium and DNA fragments pass but not cells) produced **no recombinants** → **cell-to-cell contact is required** (distinguishes conjugation from transformation).

```
Diagram: Davis U-tube experiment
      Strain A  │filter│  Strain B    (medium moved back and forth by pressure)
        ↓       │      │     ↓
  plate on minimal medium → NO prototrophs → contact needed
```

**The F factor (fertility factor):**
- A **conjugative plasmid** (~100 kb) carrying ***tra* genes** (for sex pilus and DNA transfer) and an **origin of transfer (oriT)**.
- **F⁺ cells** (donor, "male") have the F plasmid and make **sex pili**.
- **F⁻ cells** (recipient, "female") lack the F plasmid.

#### (a) F⁺ × F⁻ conjugation (transfer of F plasmid)
1. **Contact:** the **sex pilus** of the F⁺ cell attaches to the F⁻ cell, then **retracts**, pulling the cells together → **conjugation bridge (mating pore)** forms.
2. **Nicking:** the **relaxase** enzyme (TraI) **nicks one strand** of the F plasmid at **oriT**.
3. **Transfer:** the nicked strand (5′ end first) is transferred **as a single strand** into the F⁻ cell through the bridge (type IV secretion system), while **rolling circle replication** replaces it in the donor.
4. **Synthesis of complementary strands:** in both cells.
5. **Result:** **both cells become F⁺**. (Only the plasmid is transferred; chromosomal genes are usually not transferred.)
- Frequency of F transfer: very high (almost 100% of F⁻ cells converted).

```
Diagram: F⁺ × F⁻ conjugation
 F⁺ (F plasmid ○)  ═sex pilus═  F⁻
        ↓ pilus retracts, bridge forms
 F⁺ ○ nick at oriT → single strand → F⁻
        ↓ rolling circle replication; complementary strand made
 F⁺ ○          F⁺ ○      (both now donors)
```

#### (b) Hfr × F⁻ conjugation (transfer of chromosomal genes)
- **Hfr (high frequency of recombination)** cells: the F plasmid has **integrated into the bacterial chromosome** (by recombination at IS elements) – discovered by **Cavalli-Sforza (1950)** and **William Hayes (1953)**.
- **Mechanism:**
  1. The Hfr chromosome is nicked at **oriT** (within the integrated F).
  2. A single strand of the **chromosome** is transferred **linearly** into the F⁻ cell, beginning with a part of F, followed by chromosomal genes **in a fixed order**.
  3. Because the whole chromosome would take **~100 minutes** to transfer and the cells usually separate before that, **only part of the chromosome** is transferred; the **rest of F (with tra genes) is transferred last**, so it rarely enters.
  4. Transferred chromosomal genes **recombine** with the recipient's chromosome (RecA).
- **Result:** recipient becomes a **recombinant but usually remains F⁻**. High frequency of chromosomal gene recombination (~1,000× more than F⁺ × F⁻).
- **Interrupted mating experiment (Wollman and Jacob, 1955–57):** mating was stopped at intervals in a blender; genes entered the recipient at specific times → used to make the **genetic map of *E. coli*** in **minutes** (total map = 100 min).

#### (c) F′ × F⁻ conjugation (sexduction)
- **F′ (F-prime) plasmid:** formed when the integrated F plasmid **excises imprecisely** from an Hfr chromosome and **carries some adjacent chromosomal genes** with it (e.g. F′-lac).
- F′ × F⁻: the F′ plasmid (with the chromosomal genes) is transferred at high frequency → recipient becomes **F′** and a **partial diploid (merodiploid)** for those genes.
- This transfer of chromosomal genes via F′ is called **sexduction (F-duction)**.
- Used for **complementation tests** (e.g. lac operon studies by Jacob and Monod).

### Comparison of F⁺, Hfr and F′ conjugation
| Feature | F⁺ × F⁻ | Hfr × F⁻ | F′ × F⁻ |
|---|---|---|---|
| State of F in donor | Free plasmid | **Integrated** in chromosome | Free plasmid carrying chromosomal genes |
| DNA transferred | F plasmid only | **Chromosomal genes** (part of F first, rest last) | F′ plasmid + some chromosomal genes |
| Recipient after mating | **F⁺** | Remains **F⁻** (recombinant) | **F′** (merodiploid) |
| Frequency of chromosomal gene transfer | Very low | **High** | High for the genes on F′ |
| Recombination with chromosome needed? | No | Yes | Not necessarily |

**Conjugation in Gram-positive bacteria (📘):** occurs without pili, e.g. *Enterococcus faecalis* – recipient cells secrete **sex pheromones** that induce donors to form aggregation substances and clump.

**Significance of conjugation:**
1. **Spread of antibiotic resistance (R plasmids)** – even between different species and genera (e.g. from commensal *E. coli* to *Salmonella*/*Shigella*); causes **multidrug resistance**.
2. Spread of **virulence genes** and metabolic capabilities.
3. **Gene mapping** (interrupted mating).
4. Evolution and genetic diversity of bacteria.
5. Transfer of genes from bacteria to plants (*Agrobacterium* T-DNA uses a conjugation-like system).

### 8.7.3 Transduction ⭐⭐

**Definition:** Transduction is the **transfer of bacterial DNA from one bacterium (donor) to another (recipient) by a bacteriophage (virus)**.
- Discovered by **Norton Zinder and Joshua Lederberg (1952)** in *Salmonella typhimurium* with **phage P22** (they used a U-tube; DNase did not stop it, distinguishing it from transformation).
- Requires **no cell contact**, and the DNA is **protected inside the phage coat** (resistant to DNase).

**Two types:**

#### (a) Generalized transduction
- **Any gene** of the donor bacterium can be transferred.
- Carried out by **virulent (lytic) phages** or temperate phages in the lytic cycle, e.g. **P22** (*Salmonella*), **P1** (*E. coli*).
- **Mechanism:**
  1. Phage infects the donor bacterium and enters the **lytic cycle**.
  2. Phage enzymes **degrade the host chromosome** into small fragments.
  3. During **assembly** (packaging), a phage head occasionally **packages a fragment of bacterial DNA by mistake** instead of phage DNA (**headful packaging**) → **transducing particle** (about 1 in 10³–10⁵ phage particles).
  4. The donor lyses, releasing normal phages and transducing particles.
  5. The transducing particle **injects the donor DNA** into a new recipient bacterium (it cannot cause lytic infection because it carries no phage genes).
  6. Donor DNA **recombines** with the recipient chromosome (homologous recombination) → **complete transduction** (stable transductant).
  7. If not integrated, the DNA persists without replicating and is passed to only one daughter cell → **abortive transduction** (forms minute colonies).

```
Diagram: Generalized transduction
Phage infects donor → host DNA fragmented → phage DNA replicated →
assembly: some heads package BACTERIAL DNA (transducing particle) →
lysis → transducing phage infects recipient → injects donor DNA →
recombination → transductant
```

#### (b) Specialized (restricted) transduction
- **Only specific genes** located **next to the prophage integration site** are transferred.
- Carried out by **temperate phages** that integrate into a specific site, e.g. **phage lambda (λ)** of *E. coli*, which integrates at ***attλ*** between the ***gal*** (galactose) and ***bio*** (biotin) genes.
- **Mechanism:**
  1. Phage λ **lysogenizes** the host: its DNA integrates as a **prophage** at the attachment site (site-specific recombination).
  2. On **induction** (e.g. by UV light), the prophage **excises**. Rarely (~1 in 10⁶), excision is **imprecise**: the phage takes a piece of **adjacent bacterial DNA** (*gal* or *bio*) and leaves some phage genes behind.
  3. The resulting phage (**λdgal** = defective, galactose-transducing; or **λdbio**) replicates and is packaged.
  4. It infects a new recipient and transfers the ***gal*** (or *bio*) gene, which can integrate with the phage → recipient becomes gal⁺.
- Transducing phages are often **defective** (missing phage genes) and need a **helper phage**.

### Generalized vs Specialized transduction ⭐
| Feature | Generalized | Specialized |
|---|---|---|
| Genes transferred | **Any** bacterial gene | **Only genes adjacent** to the prophage site |
| Phage type | Lytic (or temperate in lytic cycle), e.g. P1, P22 | **Temperate**, e.g. λ |
| Mechanism | **Faulty packaging** of host DNA fragments during assembly | **Faulty excision** of prophage from the chromosome |
| Transducing particle contains | Only bacterial DNA | Phage DNA + some bacterial DNA (hybrid) |
| Prophage stage | Not required | Required (lysogeny) |
| Frequency | ~10⁻⁵–10⁻⁷ per gene | ~10⁻⁶ but high for the specific genes (HFT lysates) |
| Example | P22 in *Salmonella* | λ (*gal*, *bio*) in *E. coli* |

#### Lysogenic conversion (phage conversion) (📘)
When a prophage **changes the phenotype** of the host by expressing its own genes:
- ***Corynebacterium diphtheriae*** produces **diphtheria toxin** only when lysogenized by **β-phage** (tox gene).
- ***Clostridium botulinum*** – botulinum toxins (C and D).
- ***Streptococcus pyogenes*** – **erythrogenic toxin** (scarlet fever).
- ***Vibrio cholerae*** – **cholera toxin** (CTXφ phage).
- **Shiga toxin** of *E. coli* O157:H7.
- *Salmonella* – change in O antigen.

**Significance of transduction:**
1. **Transfer of genes** including **antibiotic resistance** (e.g. penicillinase in *S. aureus*) and **toxin genes**.
2. **Gene mapping** (co-transduction of closely linked genes).
3. Evidence for **phage–host coevolution**.
4. Tool in **genetic engineering** (phage vectors, e.g. λ vectors) and gene therapy (viral vectors).
5. **Phage typing** for epidemiology.

### Comparison of transformation, conjugation and transduction ⭐⭐
| Feature | Transformation | Conjugation | Transduction |
|---|---|---|---|
| Discovered by | Griffith (1928); Avery et al. (1944) | Lederberg & Tatum (1946) | Zinder & Lederberg (1952) |
| Mode of transfer | **Naked DNA** taken up from the environment | **Direct cell contact** (sex pilus) | **Bacteriophage** carries DNA |
| Cell contact | Not needed | **Required** | Not needed |
| Sensitive to DNase | **Yes** | No | **No** (DNA inside phage coat) |
| Donor | Dead/lysed cell | Living F⁺/Hfr/F′ cell | Phage-infected cell |
| Special requirement | **Competent** recipient | **F factor (sex pilus)** in donor | Phage receptors on recipient |
| Amount of DNA | Small fragment (~10–20 genes) | Large (plasmid or up to whole chromosome) | Small (~1–2% of genome; size of phage head) |
| Example | *S. pneumoniae*, *B. subtilis* | *E. coli* | *Salmonella* (P22), *E. coli* (P1, λ) |

**Memory trick:** "**T**ransformation = **T**aken from surroundings; **C**onjugation = **C**ontact; **T**ransduction = **T**axi (phage) ride."

---

## 8.8 Mutation – Types and Importance ⭐⭐

### 8.8.1 Definition
**Mutation** is a **sudden, heritable (permanent) change in the nucleotide sequence of DNA** (or RNA in RNA viruses). The term was coined by **Hugo de Vries** (1901).
- **Mutant:** organism carrying a mutation. **Wild type:** the normal, non-mutated form.
- **Mutagen:** an agent that causes mutations.
- **Mutation rate:** probability of a mutation per gene per cell division – usually **10⁻⁶ to 10⁻⁹** for a given gene in bacteria.

**Random nature of mutations:** the **Luria–Delbrück fluctuation test (1943)** showed that **bacteriophage-resistant mutants arise randomly (spontaneously) before exposure** to the phage, not as a response to it. **Lederberg's replica plating (1952)** confirmed this for streptomycin resistance.

### 8.8.2 Classification of mutations

#### (A) Based on origin
| Type | Description | Causes |
|---|---|---|
| **Spontaneous mutation** | Occurs **naturally** without known mutagen; rate ~10⁻⁶–10⁻⁹ | **Errors in DNA replication** (mispairing), **tautomeric shifts** of bases (keto ↔ enol, amino ↔ imino), **deamination** (C → U), **depurination** (loss of A/G), oxidative damage by ROS, **transposons** |
| **Induced mutation** | Caused by **mutagens**; much higher frequency | Physical (radiation) and chemical mutagens (below) |

#### (B) Based on the change in DNA (molecular types) ⭐
**1. Point mutations (base substitutions)** – one base pair is replaced by another.
- **Transition:** a **purine replaced by a purine** (A ↔ G) or **pyrimidine by a pyrimidine** (C ↔ T). Most common.
- **Transversion:** a **purine replaced by a pyrimidine** or vice versa (A/G ↔ C/T).

**2. Frameshift mutations** – **insertion or deletion** of one or a few nucleotides (not a multiple of three) → **shifts the reading frame** → all downstream codons change → usually a **non-functional protein** (often an early stop codon).
- Example: THE CAT ATE THE RAT → delete "C" → THE ATA TET HER AT… (meaningless)

**3. Large-scale (chromosomal) mutations** – **deletions** of large segments, **duplications**, **inversions**, **translocations**, insertions of transposons.

#### (C) Based on effect on the protein (consequences of point mutations) ⭐
| Type | Change | Effect | Example (codon) |
|---|---|---|---|
| **Silent mutation** | Base change gives a **codon for the same amino acid** (due to degeneracy) | **No change** in protein | CUU (Leu) → CUC (Leu) |
| **Missense mutation** | Base change gives a codon for a **different amino acid** | Protein changed – may be harmless, reduced or lost function | GAG (Glu) → GUG (Val) – sickle-cell haemoglobin |
| **Nonsense mutation** | Codon changes to a **stop codon** (UAA, UAG, UGA) | **Premature termination** → truncated, usually non-functional protein | UAC (Tyr) → UAG (stop) |
| **Neutral mutation** | Missense change to a chemically similar amino acid | Protein function unchanged | Lys → Arg |
| **Frameshift** | Insertion/deletion | Changes all following amino acids | – |

#### (D) Based on phenotypic effect
| Type | Description | Example |
|---|---|---|
| **Morphological mutation** | Changes visible form (colony type, capsule, flagella, pigment) | Smooth → rough colonies; loss of capsule |
| **Lethal mutation** | Kills the organism (essential gene inactivated) | Mutation in DNA polymerase III gene |
| **Conditional lethal mutation** | Lethal only under certain conditions | **Temperature-sensitive (ts) mutants** – grow at 30 °C (permissive) but not at 42 °C (restrictive) |
| **Biochemical (nutritional) mutation** | Loss of ability to make a nutrient → **auxotroph** | his⁻ (needs histidine), trp⁻, met⁻ |
| **Resistance mutation** | Resistance to antibiotics, phages, toxins | Streptomycin resistance (ribosomal protein S12), rifampicin resistance (*rpoB* in *M. tuberculosis*) |
| **Regulatory mutation** | Change in control regions (promoter, operator) | Constitutive lac operon mutants (lacI⁻, lacOᶜ) |

#### (E) Forward and reverse mutations
- **Forward mutation:** wild type → mutant.
- **Reverse mutation (reversion / back mutation):** mutant → wild type (restores original sequence).
- **Suppressor mutation:** a **second mutation** at a different site that **restores the phenotype** without restoring the original sequence (intragenic or intergenic, e.g. suppressor tRNA).

### 8.8.3 Mutagens (causes of induced mutation) ⭐
| Category | Mutagen | Mechanism |
|---|---|---|
| **Physical** | **Ultraviolet (UV) light** (~260 nm) | Forms **thymine dimers** (covalent links between adjacent pyrimidines) → distorts DNA, blocks replication → errors during repair |
| | **Ionizing radiation** (X-rays, γ-rays) | Forms **free radicals**; causes **single- and double-strand breaks**, base damage |
| **Chemical – base analogues** | **5-Bromouracil (5-BU)** (thymine analogue), **2-aminopurine (2-AP)** (adenine analogue) | Incorporated into DNA in place of normal bases; mispair (e.g. 5-BU pairs with G) → **transitions** |
| **Chemical – base-modifying agents** | **Nitrous acid (HNO₂)** | **Deaminates** bases: A → hypoxanthine (pairs with C), C → uracil (pairs with A) → transitions |
| | **Hydroxylamine (NH₂OH)** | Hydroxylates cytosine → pairs with A → C:G → T:A transitions |
| | **Alkylating agents**: **EMS (ethyl methanesulfonate)**, **nitrosoguanidine (NTG)**, nitrogen mustard | Add alkyl groups to bases (e.g. O⁶-ethylguanine pairs with T) → transitions, transversions |
| **Chemical – intercalating agents** | **Acridine orange, proflavine, ethidium bromide** | Flat molecules **insert between base pairs** → stretch the DNA → **insertions/deletions** → **frameshift mutations** |
| **Biological** | **Transposons**, insertion sequences, viruses | Insert into genes → **insertional inactivation** |

### 8.8.4 Detection and isolation of mutants (📘)
1. **Replica plating (Joshua and Esther Lederberg, 1952):** colonies on a **master plate** (complete medium) are transferred with **sterile velvet** onto **replica plates** (minimal medium, or medium with antibiotic). Colonies that grow on the master but **not on the minimal plate are auxotrophs** (negative selection).
2. **Direct (positive) selection:** plate on a medium where only mutants grow (e.g. antibiotic plate for resistant mutants).
3. **Penicillin enrichment:** penicillin kills growing (prototrophic) cells in minimal medium; non-growing auxotrophs survive.
4. **Ames test (Bruce Ames, 1970s):** uses **histidine auxotrophs (his⁻) of *Salmonella typhimurium*** to test whether a chemical is a **mutagen** (and therefore a possible **carcinogen**). The chemical (with **rat liver extract S9** to mimic metabolic activation) is added; an increase in **his⁺ revertant colonies** on histidine-free medium compared with control indicates mutagenicity.

```
Diagram: Replica plating
 Master plate (complete medium) → press velvet → replica plates:
   (1) complete medium – all colonies grow
   (2) minimal medium – auxotroph colony missing  → identify auxotroph on master
```

### 8.8.5 DNA repair (📘 brief)
Cells repair DNA damage to limit mutation:
- **Proofreading** by DNA polymerase (3′→5′ exonuclease).
- **Mismatch repair** (MutS, MutL, MutH; recognizes the new strand by lack of methylation).
- **Photoreactivation** – **photolyase** enzyme uses visible light to split thymine dimers.
- **Excision repair** (nucleotide excision – UvrABC; base excision – glycosylases).
- **Recombination repair** and **SOS repair** (error-prone; induced by severe damage; RecA, LexA).

### 8.8.6 Importance (significance) of mutation ⭐
**Beneficial / useful:**
1. **Source of genetic variation** – raw material for **evolution** and natural selection.
2. **Strain improvement in industry** – high-yielding mutants (e.g. *Penicillium chrysogenum* strains producing >1,000 times more penicillin than Fleming's strain; mutants for amino acid production).
3. **Vaccines** – **attenuated (weakened) mutant strains** (e.g. **BCG**, oral polio vaccine – Sabin, typhoid Ty21a).
4. **Genetic research** – mutants reveal gene function, metabolic pathways (one gene–one enzyme), gene regulation and mapping.
5. **Ames test** – screening for carcinogens.
6. **Genetic engineering** – site-directed mutagenesis to create better enzymes.

**Harmful:**
1. **Antibiotic resistance** – e.g. MDR-TB (mutations in *rpoB*, *katG*), quinolone resistance (*gyrA*).
2. **New pathogenic strains** and **antigenic drift** of viruses (influenza, SARS-CoV-2 variants) – vaccines need updating.
3. **Lethal and deleterious mutations** reduce fitness.
4. **Cancer** and genetic diseases in higher organisms.
5. Loss of useful properties in industrial strains (strain degeneration).

---

## 8.9 Revision Summary
- DNA is the genetic material: Griffith (1928), Avery et al. (1944), Hershey–Chase (1952).
- DNA: deoxyribose, A-T (2 H-bonds), G-C (3 H-bonds), antiparallel double helix (Watson & Crick 1953), 3.4 nm/turn, 10 bp/turn, 2 nm wide.
- Bacterial chromosome: circular, supercoiled (gyrase), nucleoid, operons, oriC; semiconservative bidirectional replication (Pol III, Pol I, primase, helicase, ligase, Okazaki fragments).
- RNA: mRNA, tRNA, rRNA; transcription (RNA polymerase + σ factor, −10/−35 promoter), translation (70S, fMet, Shine–Dalgarno); lac operon.
- Genetic code: triplet, universal, degenerate, non-overlapping, comma-less, unambiguous; AUG start; UAA/UAG/UGA stop; wobble.
- Plasmids: F, R, Col, virulence, degradative, Ti; curing; vectors.
- Gene transfer: **transformation** (naked DNA, competence, DNase-sensitive), **conjugation** (contact, F⁺/Hfr/F′), **transduction** (phage; generalized/specialized).
- Mutation: spontaneous/induced; transition/transversion; frameshift; silent/missense/nonsense; mutagens (UV, base analogues, nitrous acid, alkylating, intercalating); replica plating; Ames test; importance.

---

# Exam Preparation – Chapter 8

### A. Long-answer questions
1. Describe the structure of DNA with a labelled diagram. How is DNA organized in prokaryotes?
2. What is genetic recombination? Describe transformation, conjugation and transduction.
3. Describe bacterial conjugation with reference to F⁺, Hfr and F′ cells.
4. Define transduction. Differentiate between generalized and specialized transduction with diagrams.
5. What are plasmids? Describe their properties, types and significance.
6. What is mutation? Describe the types of mutations and their importance.
7. Describe the properties of the genetic code.
8. Describe the mechanism of DNA replication in bacteria.

#### Model answer – Q2 (Bacterial recombination)
**Introduction:** Bacteria lack sexual reproduction but exchange genes by horizontal gene transfer: transformation, conjugation and transduction. The donor DNA forms a merozygote and integrates by RecA-mediated homologous recombination.
**1. Transformation:** definition; Griffith and Avery experiments; competence; steps (binding, one strand degraded, ssDNA uptake, recombination); examples; artificial transformation (CaCl₂, electroporation); significance. [Diagram]
**2. Conjugation:** definition; Lederberg–Tatum experiment; Davis U-tube; F factor; F⁺ × F⁻ (both become F⁺), Hfr × F⁻ (chromosomal genes, interrupted mating), F′ × F⁻ (sexduction); significance – spread of R plasmids. [Diagram]
**3. Transduction:** definition; Zinder & Lederberg; generalized (P22, P1, faulty packaging) and specialized (λ, gal/bio, faulty excision); lysogenic conversion; significance. [Diagram]
**Comparison table** (8.7.3).
**Conclusion:** these mechanisms explain the rapid spread of antibiotic resistance and virulence among bacteria and are the basis of bacterial genetic mapping and genetic engineering.

### B. Short-answer questions
1. Griffith's experiment. 2. Chargaff's rules. 3. Operon concept (lac operon). 4. Hfr cells. 5. Interrupted mating. 6. Lysogenic conversion. 7. R plasmids. 8. Plasmid curing. 9. Transposons. 10. Replica plating. 11. Ames test. 12. Frameshift mutation. 13. Mutagens. 14. Wobble hypothesis. 15. DNA vs RNA. 16. Competence. 17. Semiconservative replication.

### C. Very short-answer questions (with answers)
1. Number of codons? – **64** (61 sense + 3 stop).
2. Start codon? – **AUG.**
3. Stop codons? – **UAA, UAG, UGA.**
4. H-bonds between G and C? – **3.**
5. Enzyme that joins Okazaki fragments? – **DNA ligase.**
6. Who discovered conjugation? – **Lederberg and Tatum (1946).**
7. Who discovered transduction? – **Zinder and Lederberg (1952).**
8. Phage used in specialized transduction? – **Lambda (λ).**
9. Mutagen that causes thymine dimers? – **UV light.**
10. Intercalating agent? – **Acridine orange / ethidium bromide.**
11. Organism used in the Ames test? – ***Salmonella typhimurium* his⁻ strains.**
12. Enzyme relieving supercoils in bacteria? – **DNA gyrase.**
13. Hfr stands for? – **High frequency of recombination.**
14. Protein needed for homologous recombination? – **RecA.**
15. Toxin produced due to lysogenic conversion? – **Diphtheria toxin (β-phage).**

### D. Definitions
Gene, genome, genotype, phenotype, plasmid, episome, F factor, Hfr, F′, competence, merozygote, transformation, conjugation, transduction, transducing particle, lysogenic conversion, mutation, mutagen, transition, transversion, frameshift, silent/missense/nonsense mutation, auxotroph, prototroph, codon, anticodon, operon, transposon, replicon.

### E. Differentiate between
1. DNA and RNA (table 8.4).
2. Prokaryotic and eukaryotic DNA.
3. Transformation, conjugation and transduction (table 8.7).
4. Generalized and specialized transduction.
5. F⁺ and Hfr cells.
6. Transition and transversion:

| Transition | Transversion |
|---|---|
| Purine ↔ purine, or pyrimidine ↔ pyrimidine | Purine ↔ pyrimidine |
| A ↔ G, C ↔ T | A/G ↔ C/T |
| More common | Less common |
| Caused by base analogues, nitrous acid | Caused by some alkylating agents, spontaneous |

7. Spontaneous and induced mutation.
8. Missense and nonsense mutation.
9. Leading and lagging strand.
10. Plasmid and chromosome:

| Plasmid | Chromosome |
|---|---|
| Small, extrachromosomal | Large, main genome |
| Non-essential genes | Essential genes |
| Can be lost (cured) | Cannot be lost |
| Often multiple copies | Usually one copy |
| Can be transferred (conjugation) | Transferred rarely (Hfr) |

### F. Diagram-based questions
1. DNA double helix. 2. Replication fork. 3. tRNA cloverleaf. 4. Transformation. 5. F⁺ × F⁻ conjugation and Hfr conjugation. 6. Generalized and specialized transduction. 7. Lac operon. 8. Replica plating. 9. Griffith's experiment.

### G. MCQs
1. Transformation was first demonstrated in: (a) *E. coli* (b) *S. pneumoniae* (c) *Salmonella* (d) *B. subtilis*
   **Answer: (b).**
2. Conjugation requires: (a) phage (b) naked DNA (c) cell-to-cell contact (d) competence
   **Answer: (c).**
3. In Hfr × F⁻ crosses the recipient usually: (a) becomes F⁺ (b) becomes Hfr (c) remains F⁻ (d) dies
   **Answer: (c).**
4. Specialized transduction involves: (a) P22 (b) P1 (c) λ phage (d) T4
   **Answer: (c).**
5. Acridine dyes cause: (a) transitions (b) transversions (c) frameshift mutations (d) thymine dimers
   **Answer: (c).**
6. 5-Bromouracil is an analogue of: (a) adenine (b) guanine (c) cytosine (d) thymine
   **Answer: (d).**
7. A mutation changing a codon to UAG is: (a) silent (b) missense (c) nonsense (d) frameshift
   **Answer: (c).**
8. The genetic code is degenerate because: (a) one codon codes for many amino acids (b) many codons code for one amino acid (c) codons overlap (d) code is universal
   **Answer: (b).**
9. Plasmids carrying antibiotic resistance genes are: (a) F (b) R (c) Col (d) Ti
   **Answer: (b).**
10. Which process is NOT inhibited by DNase? (a) transformation (b) transduction (c) both (d) none
   **Answer: (b).**
11. The proofreading activity of DNA polymerase III is: (a) 5′→3′ polymerase (b) 3′→5′ exonuclease (c) 5′→3′ exonuclease (d) ligase
   **Answer: (b).**

### H. Commonly confused concepts
- **Transformation** = naked DNA (DNase-sensitive); **transduction** = phage (DNase-resistant).
- **F⁺ × F⁻**: recipient becomes **F⁺**; **Hfr × F⁻**: recipient stays **F⁻**.
- **Generalized** = faulty **packaging**; **specialized** = faulty **excision**.
- **Silent** mutation changes DNA but **not** the protein.
- **Transition** (same type of base) vs **transversion** (different type).
- In bacteria, **fMet** is the first amino acid; in eukaryotes, Met.

### I. Terms to memorize
Nucleotide, nucleoside, purine, pyrimidine, phosphodiester bond, Chargaff's rule, supercoiling, gyrase, oriC, θ-replication, Okazaki fragment, primase, ligase, σ factor, Pribnow box, Shine–Dalgarno sequence, codon, anticodon, wobble, operon, repressor, inducer, plasmid, episome, oriT, relaxase, sex pilus, Hfr, F′, sexduction, merozygote, RecA, transducing particle, prophage, lysogenic conversion, transposon, IS element, mutagen, thymine dimer, intercalating agent, auxotroph, replica plating, Ames test, photolyase, SOS response.
