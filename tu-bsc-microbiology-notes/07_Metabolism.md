# Chapter 7: Metabolism

> **Syllabus (✅ official, 15 hrs):** Introduction to metabolism; regulation and energy involvement in glycolysis (Embden–Meyerhof–Parnas pathway), glycogenesis, glycogenolysis, TCA cycle, pentose phosphate pathway, Entner–Doudoroff pathway, phosphoketolase pathway, fermentative pathways and electron transport system.
> 📘 Reference: Prescott's Microbiology, Ch. "Metabolism: Energy, Enzymes and Regulation" and "Catabolism: Energy Release and Conservation"; Pelczar, Ch. "Microbial Metabolism: Energy Production"; Brock, Ch. "Microbial Metabolism"; Lehninger, *Principles of Biochemistry* (glycolysis, glycogen, TCA, oxidative phosphorylation).

---

## 7.1 Introduction to Metabolism

### Definitions
| Term | Definition |
|---|---|
| **Metabolism** | The **sum of all chemical reactions** occurring in a living cell. |
| **Catabolism** (degradation) | Breakdown of complex molecules into simpler ones, **releasing energy** (exergonic), e.g. glucose → CO₂ + H₂O. |
| **Anabolism** (biosynthesis) | Synthesis of complex molecules from simpler ones, **using energy** (endergonic), e.g. amino acids → proteins. |
| **Amphibolic pathway** | A pathway that works in **both** catabolism and anabolism (e.g. **TCA cycle**, glycolysis). |
| **Metabolic pathway** | A sequence of enzyme-catalysed reactions where the product of one reaction is the substrate of the next. |
| **Intermediary metabolism** | The intermediate reactions linking catabolism and anabolism. |

```
Diagram: Relationship of catabolism and anabolism
 Nutrients (glucose, fats, proteins)                 Cell macromolecules
         │  CATABOLISM                              ▲  ANABOLISM
         ▼  (releases energy)                       │  (uses energy)
   CO₂, H₂O, simple molecules  ──── ATP, NADH, NADPH ──→ precursor metabolites
                  (energy and reducing power link the two)
```

### Energy currency – ATP
- **Adenosine triphosphate (ATP)** = adenine + ribose + 3 phosphates. The two terminal **phosphoanhydride bonds** are "high-energy" bonds; hydrolysis of ATP → ADP + Pi releases about **−30.5 kJ/mol (−7.3 kcal/mol)**.
- ATP **couples** energy-releasing reactions to energy-requiring reactions.

### Three ways microbes make ATP ⭐
| Mechanism | Description | Example |
|---|---|---|
| **1. Substrate-level phosphorylation (SLP)** | A phosphate group is transferred **directly from a high-energy substrate** to ADP | 1,3-bisphosphoglycerate → 3-phosphoglycerate; PEP → pyruvate; succinyl-CoA → succinate |
| **2. Oxidative phosphorylation** | Energy from **electron transport** (oxidation of NADH/FADH₂) creates a **proton motive force** used by **ATP synthase** | Aerobic and anaerobic respiration |
| **3. Photophosphorylation** | Light energy drives electron transport and ATP synthesis | Cyanobacteria, purple/green bacteria |

### Oxidation–reduction (redox) reactions
- **Oxidation** = loss of electrons (often loss of hydrogen); **reduction** = gain of electrons (gain of hydrogen). **"OIL RIG"** – Oxidation Is Loss, Reduction Is Gain.
- **Electron carriers:**
  - **NAD⁺/NADH** (nicotinamide adenine dinucleotide) – mainly **catabolism**.
  - **NADP⁺/NADPH** – mainly **biosynthesis (anabolism)** (reducing power).
  - **FAD/FADH₂** (flavin adenine dinucleotide).
- **Redox potential (E′₀):** tendency of a compound to accept electrons; electrons flow from a more **negative** E′₀ (NAD⁺/NADH = −0.32 V) to a more **positive** E′₀ (½O₂/H₂O = +0.82 V), releasing energy.

### Enzymes (brief)
- **Enzymes** are biological catalysts (mostly proteins) that speed reactions by **lowering activation energy**; they are specific and are not consumed.
- **Apoenzyme** (protein) + **cofactor** (metal ion or **coenzyme**, e.g. NAD⁺, FAD, CoA, TPP) = **holoenzyme**.
- Affected by temperature, pH, substrate concentration and inhibitors (competitive, non-competitive).

### Overview of glucose catabolism in microbes
```
                              GLUCOSE
                                 │
         ┌──────────────┬────────┴────────┬────────────────┐
     EMP (glycolysis)  Pentose phosphate  Entner–Doudoroff  Phosphoketolase
         │             pathway (HMP)      pathway           pathway
         └──────────────┴────── PYRUVATE ─┴────────────────┘
                                 │
              ┌──────────────────┼──────────────────────┐
         FERMENTATION      AEROBIC RESPIRATION      ANAEROBIC RESPIRATION
     (organic final e⁻     (pyruvate → acetyl-CoA     (TCA + ETS; final e⁻
      acceptor; lactate,    → TCA cycle → ETS;          acceptor NO₃⁻, SO₄²⁻,
      ethanol, etc.)        final e⁻ acceptor O₂)        CO₂, fumarate)
```

---

## 7.2 Glycolysis – Embden–Meyerhof–Parnas (EMP) Pathway ⭐⭐

### Introduction
- **Glycolysis** (Greek *glykys* = sweet, *lysis* = splitting) is the breakdown of **one molecule of glucose (6C) into two molecules of pyruvate (3C)**.
- Named after **Gustav Embden, Otto Meyerhof and Jakob Parnas**, who worked it out (1930s).
- **Location:** **cytoplasm** (in all cells – prokaryotes and eukaryotes).
- **Oxygen:** **not required** (occurs in aerobes and anaerobes).
- The most common pathway of glucose breakdown; found in most bacteria (*E. coli*, *Bacillus*, lactic acid bacteria), yeasts and animals.

### Two phases
1. **Preparatory (energy investment) phase** – steps 1–5: glucose is phosphorylated and split into two triose phosphates; **2 ATP are used**.
2. **Payoff (energy generation) phase** – steps 6–10: two G3P are oxidized to pyruvate; **4 ATP and 2 NADH are produced**.

### The ten reactions
| Step | Reaction | Enzyme | Energy |
|---|---|---|---|
| **1** | **Glucose → Glucose-6-phosphate** | **Hexokinase** (glucokinase) | **−1 ATP** (irreversible) [in bacteria using PTS, glucose enters already as G6P using PEP] |
| 2 | Glucose-6-P ⇌ **Fructose-6-phosphate** | Phosphoglucose isomerase | – |
| **3** | **Fructose-6-P → Fructose-1,6-bisphosphate** | **Phosphofructokinase-1 (PFK-1)** | **−1 ATP** (irreversible; **key regulatory / committed step**) |
| 4 | Fructose-1,6-bisP ⇌ **Dihydroxyacetone phosphate (DHAP)** + **Glyceraldehyde-3-phosphate (G3P)** | **Aldolase** | – |
| 5 | DHAP ⇌ G3P | Triose phosphate isomerase | – (now **2 G3P**) |
| **6** | **2 G3P + 2 NAD⁺ + 2 Pi → 2 1,3-Bisphosphoglycerate + 2 NADH + 2H⁺** | **Glyceraldehyde-3-phosphate dehydrogenase** | **+2 NADH** (oxidation step) |
| **7** | 2 1,3-BPG + 2 ADP → **2 3-Phosphoglycerate + 2 ATP** | **Phosphoglycerate kinase** | **+2 ATP** (SLP) |
| 8 | 2 3-PG ⇌ **2 2-Phosphoglycerate** | Phosphoglycerate mutase | – |
| 9 | 2 2-PG → **2 Phosphoenolpyruvate (PEP)** + 2 H₂O | **Enolase** (inhibited by **fluoride**) | – |
| **10** | 2 PEP + 2 ADP → **2 Pyruvate + 2 ATP** | **Pyruvate kinase** | **+2 ATP** (SLP; irreversible) |

```
Flowchart: Glycolysis (EMP pathway)
 Glucose
   │ Hexokinase  (ATP → ADP)                         ─┐
 Glucose-6-P                                          │
   │ Phosphoglucose isomerase                         │ PREPARATORY
 Fructose-6-P                                         │ PHASE
   │ Phosphofructokinase (ATP → ADP)   ★ regulatory   │ (−2 ATP)
 Fructose-1,6-bisP                                    │
   │ Aldolase                                         │
 DHAP  ⇌  Glyceraldehyde-3-P  (× 2)                  ─┘
   │ G3P dehydrogenase (NAD⁺ → NADH)                 ─┐
 1,3-Bisphosphoglycerate (× 2)                        │
   │ Phosphoglycerate kinase (ADP → ATP)              │ PAYOFF
 3-Phosphoglycerate (× 2)                             │ PHASE
   │ Phosphoglycerate mutase                          │ (+4 ATP,
 2-Phosphoglycerate (× 2)                             │  +2 NADH)
   │ Enolase (− H₂O)                                  │
 Phosphoenolpyruvate (× 2)                            │
   │ Pyruvate kinase (ADP → ATP)                      │
 Pyruvate (× 2)                                      ─┘
```

### Energy involvement (balance sheet) ⭐
| Step | ATP | NADH |
|---|---|---|
| Hexokinase (step 1) | −1 | |
| PFK (step 3) | −1 | |
| G3P dehydrogenase (step 6) | | +2 |
| Phosphoglycerate kinase (step 7) | +2 | |
| Pyruvate kinase (step 10) | +2 | |
| **Net** | **+2 ATP** | **+2 NADH** |

**Overall equation:**
**Glucose + 2 NAD⁺ + 2 ADP + 2 Pi → 2 Pyruvate + 2 NADH + 2 H⁺ + 2 ATP + 2 H₂O**

- Under **aerobic** conditions each NADH can give ~3 ATP (classical value; ~2.5 by modern estimates) via the ETS → glycolysis contributes **8 ATP** (classical) in respiration.
- Under **anaerobic** conditions NADH must be **re-oxidized to NAD⁺** by **fermentation** (e.g. pyruvate → lactate), otherwise glycolysis stops.

### Regulation of glycolysis ⭐
Regulated at the **three irreversible steps**:
1. **Phosphofructokinase-1 (PFK-1)** – the **main control point** (pacemaker):
   - **Inhibited by:** high **ATP**, **citrate** (signals plenty of energy/biosynthetic precursors), (H⁺ in animals); in bacteria **PEP** inhibits PFK.
   - **Activated by:** **AMP, ADP** (low energy), fructose-2,6-bisphosphate (eukaryotes).
2. **Hexokinase** – inhibited by its product **glucose-6-phosphate** (in eukaryotes).
3. **Pyruvate kinase** – **activated by fructose-1,6-bisphosphate** (**feed-forward activation**); inhibited by **ATP**, alanine, acetyl-CoA.
- **Allosteric regulation** = regulator binds a site other than the active site and changes enzyme shape.
- Gluconeogenesis uses different enzymes at these three steps, so the two pathways are controlled reciprocally.

### Significance of glycolysis
1. Produces **ATP** quickly, without oxygen.
2. Produces **NADH** (reducing power).
3. Provides **precursor metabolites** for biosynthesis (G6P, F6P, DHAP → glycerol for lipids, 3-PG → serine, PEP → aromatic amino acids, pyruvate → alanine).
4. Pyruvate links to the **TCA cycle** or **fermentation**.
5. Universal pathway – evidence of common evolutionary origin.

---

## 7.3 Glycogenesis and Glycogenolysis ⭐

### Glycogen
- **Glycogen** is a **branched polymer of glucose**: glucose units joined by **α-1,4 glycosidic bonds** in chains, with **α-1,6 branches** every 8–12 residues.
- It is a **storage polysaccharide** (carbon and energy reserve) in **bacteria** (inclusion granules, e.g. enteric bacteria), **fungi/yeast** and **animals** (liver, muscle).
- Bacteria accumulate glycogen when **carbon is in excess but growth is limited** by another nutrient (e.g. nitrogen).

### 7.3.1 Glycogenesis (synthesis of glycogen)
**Definition:** the synthesis of glycogen from glucose. It is an **anabolic**, energy-requiring process.

**Steps:**
1. **Glucose → Glucose-6-phosphate** (hexokinase; **1 ATP**).
2. **Glucose-6-P ⇌ Glucose-1-phosphate** (**phosphoglucomutase**).
3. **Activation of glucose (sugar nucleotide formation):**
   - **In bacteria:** Glucose-1-P + **ATP → ADP-glucose** + PPi – enzyme **ADP-glucose pyrophosphorylase** (**main regulatory step in bacteria**).
   - **In animals and fungi:** Glucose-1-P + **UTP → UDP-glucose** + PPi – enzyme **UDP-glucose pyrophosphorylase**.
   - PPi → 2 Pi (pyrophosphatase) – makes the reaction irreversible.
4. **Chain elongation:** **Glycogen synthase** transfers glucose from ADP-glucose (or UDP-glucose) to the **non-reducing end** of an existing glycogen chain (primer), forming an **α-1,4 bond**. (In animals, a protein primer called **glycogenin** starts new molecules.)
5. **Branching:** **Branching enzyme** (amylo-(1,4→1,6)-transglycosylase) transfers a block of ~6–7 glucose residues to form an **α-1,6 branch**. Branching increases solubility and the number of ends for rapid synthesis/breakdown.

```
Flowchart: Glycogenesis
Glucose → (hexokinase, ATP) → Glucose-6-P → (phosphoglucomutase) → Glucose-1-P
 → (ADP-glucose pyrophosphorylase, ATP)  [bacteria]  → ADP-glucose
   (UDP-glucose pyrophosphorylase, UTP)   [animals]   → UDP-glucose
 → (glycogen synthase) → α-1,4 chain → (branching enzyme) → branched glycogen
```

**Energy involvement:** about **2 high-energy phosphate bonds per glucose** added (1 ATP for hexokinase + 1 ATP/UTP for activation).

**Regulation:**
- **Bacteria (*E. coli*):** ADP-glucose pyrophosphorylase is **allosterically activated by fructose-1,6-bisphosphate** (signal of plentiful carbon) and **inhibited by AMP** (low energy). Synthesis increases when growth stops due to nitrogen limitation.
- **Animals:** glycogen synthase is **activated by insulin** (dephosphorylation) and **inhibited by glucagon and epinephrine** (phosphorylation via cAMP); activated by glucose-6-P.

### 7.3.2 Glycogenolysis (breakdown of glycogen)
**Definition:** the breakdown of glycogen to **glucose-1-phosphate / glucose**, to provide energy when needed. It is a **catabolic** process.

**Steps:**
1. **Glycogen phosphorylase** removes glucose units from the non-reducing ends by **phosphorolysis** (using inorganic phosphate, not water): (Glucose)ₙ + Pi → (Glucose)ₙ₋₁ + **Glucose-1-phosphate**. It breaks **α-1,4 bonds** and stops **4 residues before a branch point**. (Requires pyridoxal phosphate.)
2. **Debranching enzyme:**
   - **Transferase activity:** moves 3 of the remaining 4 glucose units to another chain.
   - **α-1,6-glucosidase activity:** hydrolyses the **α-1,6 bond**, releasing **free glucose**.
   (In bacteria, the debranching enzyme is **GlgX**.)
3. **Phosphoglucomutase:** Glucose-1-P → **Glucose-6-P**, which enters **glycolysis** (or, in liver, is converted to free glucose by glucose-6-phosphatase).

**Energy advantage:** phosphorolysis produces **glucose-1-P directly** (already phosphorylated), so the hexokinase step (1 ATP) is **saved**. Glycolysis from glycogen therefore yields **3 ATP net** per glucose residue (instead of 2).

**Regulation:**
- **Animals:** phosphorylase is **activated by glucagon (liver) and epinephrine (muscle)** via cAMP → phosphorylation; **AMP activates** muscle phosphorylase; **ATP and glucose-6-P inhibit**; **insulin inhibits** glycogenolysis.
- **Bacteria:** glycogen is degraded when carbon becomes scarce; phosphorylase (GlgP) activity is regulated by energy charge.
- **Reciprocal regulation:** when glycogenesis is on, glycogenolysis is off, and vice versa (prevents a futile cycle).

### Glycogenesis vs Glycogenolysis
| Feature | Glycogenesis | Glycogenolysis |
|---|---|---|
| Process | Synthesis of glycogen | Breakdown of glycogen |
| Type | Anabolic | Catabolic |
| Energy | Uses ATP/UTP | Saves energy (G1P directly) |
| Key enzyme | Glycogen synthase (+ branching enzyme); ADP-glucose pyrophosphorylase in bacteria | Glycogen phosphorylase (+ debranching enzyme) |
| Activated glucose | ADP-glucose (bacteria) / UDP-glucose (animals) | Not needed |
| When | Excess carbon / fed state | Carbon/energy shortage / fasting |
| Hormones (animals) | Insulin stimulates | Glucagon, epinephrine stimulate |

---

## 7.4 Tricarboxylic Acid (TCA) Cycle ⭐⭐

### Introduction
- Also called **Krebs cycle** (after **Sir Hans Krebs**, 1937; Nobel 1953) or **citric acid cycle**.
- **Location:** **cytoplasm (and membrane for succinate dehydrogenase) in prokaryotes**; **mitochondrial matrix** in eukaryotes.
- Requires **aerobic** conditions (indirectly, because NADH and FADH₂ must be re-oxidized by the ETS), or anaerobic respiration with another acceptor.
- **Function:** complete oxidation of **acetyl-CoA to 2 CO₂**, generating **NADH, FADH₂ and GTP/ATP**, and providing **precursors for biosynthesis**.

### Link reaction – Oxidative decarboxylation of pyruvate
**Pyruvate + CoA + NAD⁺ → Acetyl-CoA + CO₂ + NADH + H⁺**
- Enzyme: **Pyruvate dehydrogenase complex (PDH)** – three enzymes (E1 pyruvate decarboxylase, E2 dihydrolipoyl transacetylase, E3 dihydrolipoyl dehydrogenase) and **five coenzymes: TPP (B₁), lipoic acid, CoA (pantothenic acid), FAD (B₂), NAD⁺ (niacin)**.
- Irreversible; per glucose: **2 NADH, 2 CO₂**.

### Reactions of the TCA cycle
| Step | Reaction | Enzyme | Products / energy |
|---|---|---|---|
| **1** | **Acetyl-CoA (2C) + Oxaloacetate (4C) + H₂O → Citrate (6C) + CoA** | **Citrate synthase** | Condensation (irreversible; regulatory) |
| 2 | Citrate ⇌ cis-Aconitate ⇌ **Isocitrate** (6C) | **Aconitase** | Isomerization |
| **3** | **Isocitrate → α-Ketoglutarate (5C) + CO₂** | **Isocitrate dehydrogenase** | **NADH** (NADPH in many bacteria) + **CO₂** (1st decarboxylation) |
| **4** | **α-Ketoglutarate + CoA → Succinyl-CoA (4C) + CO₂** | **α-Ketoglutarate dehydrogenase complex** | **NADH + CO₂** (2nd decarboxylation) |
| **5** | **Succinyl-CoA + GDP (ADP) + Pi → Succinate + GTP (ATP) + CoA** | **Succinyl-CoA synthetase** (succinate thiokinase) | **GTP/ATP** (substrate-level phosphorylation) |
| **6** | **Succinate + FAD → Fumarate + FADH₂** | **Succinate dehydrogenase** (membrane-bound, = Complex II; inhibited by **malonate**) | **FADH₂** |
| 7 | Fumarate + H₂O → **Malate** | **Fumarase** (fumarate hydratase) | Hydration |
| **8** | **Malate + NAD⁺ → Oxaloacetate + NADH** | **Malate dehydrogenase** | **NADH** (oxaloacetate regenerated) |

```
Diagram: TCA cycle
                     Pyruvate
                        │ PDH complex → CO₂ + NADH
                     Acetyl-CoA (2C)
                        │
     Oxaloacetate (4C) ─┴─→ Citrate (6C)
          ▲  NADH ←                    │ Aconitase
          │ Malate DH                   ▼
       Malate (4C)                 Isocitrate (6C)
          ▲                             │ Isocitrate DH → CO₂ + NADH
          │ Fumarase                    ▼
       Fumarate (4C)              α-Ketoglutarate (5C)
          ▲                             │ α-KG DH → CO₂ + NADH
          │ Succinate DH → FADH₂        ▼
       Succinate (4C) ←───────── Succinyl-CoA (4C)
                   Succinyl-CoA synthetase → GTP/ATP
Labels: all 8 intermediates, enzymes, NADH (3), FADH₂ (1), GTP (1), CO₂ (2).
```

**Mnemonic for intermediates:** "**C**itrate **I**s **K**rebs' **S**tarting **S**ubstrate **F**or **M**aking **O**xaloacetate" → **C**itrate, **I**socitrate, α-**K**etoglutarate, **S**uccinyl-CoA, **S**uccinate, **F**umarate, **M**alate, **O**xaloacetate.

### Energy involvement ⭐
**Per acetyl-CoA (one turn):** 3 NADH + 1 FADH₂ + 1 GTP (ATP) + 2 CO₂
**Per glucose (two turns):** 6 NADH + 2 FADH₂ + 2 GTP + 4 CO₂

**Overall equation (one turn):**
Acetyl-CoA + 3 NAD⁺ + FAD + GDP + Pi + 2 H₂O → 2 CO₂ + 3 NADH + 3 H⁺ + FADH₂ + GTP + CoA

### Total ATP yield from aerobic oxidation of one glucose (prokaryote, classical values) ⭐
Classical P/O ratios: **NADH = 3 ATP**, **FADH₂ = 2 ATP**.

| Stage | Direct ATP (SLP) | NADH | FADH₂ | ATP (classical) |
|---|---|---|---|---|
| Glycolysis | 2 | 2 | – | 2 + 6 = **8** |
| Pyruvate → acetyl-CoA (× 2) | – | 2 | – | **6** |
| TCA cycle (× 2) | 2 (GTP) | 6 | 2 | 2 + 18 + 4 = **24** |
| **Total** | **4** | **10** | **2** | **38 ATP** |

- **Prokaryotes: 38 ATP** (no mitochondrial membrane, so no ATP is spent moving glycolytic NADH into mitochondria).
- **Eukaryotes: 36 ATP** (classical; 2 ATP lost in NADH shuttle).
- 📘 **Modern values:** P/O ≈ **2.5 for NADH, 1.5 for FADH₂** → about **30–32 ATP** per glucose. Bacterial yields vary with the ETS components. For TU exams, write the classical value (**38 ATP**) and mention the modern estimate.

**Overall equation of aerobic respiration:** C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + 38 ATP (ΔG°′ = −2,870 kJ/mol)

### Regulation of the TCA cycle
Regulated mainly by **energy charge (ATP/ADP)** and **NADH/NAD⁺ ratio**:
| Enzyme | Inhibited by | Activated by |
|---|---|---|
| **Pyruvate dehydrogenase** | Acetyl-CoA, NADH, ATP | AMP, CoA, NAD⁺ |
| **Citrate synthase** | ATP, NADH, succinyl-CoA, citrate | ADP |
| **Isocitrate dehydrogenase** | ATP, NADH | ADP, NAD⁺ |
| **α-Ketoglutarate dehydrogenase** | Succinyl-CoA, NADH | – |
- In bacteria, isocitrate dehydrogenase is also regulated by **phosphorylation** (in *E. coli*, during growth on acetate, to divert isocitrate to the **glyoxylate cycle**).
- **Glyoxylate cycle (📘):** a variation found in bacteria and fungi growing on **acetate or fatty acids**; enzymes **isocitrate lyase** and **malate synthase** bypass the two decarboxylation steps, allowing net synthesis of 4C compounds.

### Amphibolic nature / significance of TCA
1. **Final common pathway** for oxidation of carbohydrates, fats (via acetyl-CoA from β-oxidation) and proteins (amino acids enter as pyruvate, acetyl-CoA, α-KG, succinyl-CoA, fumarate, OAA).
2. Generates most of the **reducing power (NADH, FADH₂)** for ATP production.
3. Provides **biosynthetic precursors**: **α-ketoglutarate → glutamate** (amino acids); **oxaloacetate → aspartate** (amino acids, pyrimidines); **succinyl-CoA → porphyrins** (haem, cytochromes, chlorophyll); **citrate → fatty acids**.
4. **Anaplerotic reactions** replenish intermediates (e.g. pyruvate carboxylase / PEP carboxylase: pyruvate/PEP + CO₂ → oxaloacetate).
5. Industrial: **citric acid** production by *Aspergillus niger*.

---

## 7.5 Pentose Phosphate Pathway (PPP) ⭐

### Introduction
- Also called the **hexose monophosphate (HMP) shunt** or **phosphogluconate pathway** (Warburg–Dickens–Horecker pathway).
- **Location:** cytoplasm.
- Found in **most bacteria** (often operating **together with glycolysis**), fungi, plants and animals.
- **Aerobic or anaerobic.**
- **Main purposes:** to produce **NADPH** (reducing power for biosynthesis) and **pentose sugars (ribose-5-phosphate)** for nucleotides, rather than ATP.

### Phases
**1. Oxidative phase (irreversible) – produces NADPH and CO₂**
| Step | Reaction | Enzyme | Product |
|---|---|---|---|
| 1 | Glucose-6-P + NADP⁺ → **6-Phosphogluconolactone** + **NADPH** | **Glucose-6-phosphate dehydrogenase (G6PD)** – rate-limiting, regulatory | NADPH |
| 2 | 6-Phosphogluconolactone + H₂O → **6-Phosphogluconate** | Lactonase | – |
| 3 | 6-Phosphogluconate + NADP⁺ → **Ribulose-5-phosphate** + CO₂ + **NADPH** | **6-Phosphogluconate dehydrogenase** | NADPH, CO₂ |

**2. Non-oxidative phase (reversible) – interconversion of sugars**
- Ribulose-5-P → **Ribose-5-P** (isomerase) and **Xylulose-5-P** (epimerase).
- **Transketolase** (transfers 2C units; needs **TPP**) and **transaldolase** (transfers 3C units) rearrange sugars: 3C, 4C (**erythrose-4-P**), 5C, 6C, 7C (**sedoheptulose-7-P**).
- End products: **fructose-6-P and glyceraldehyde-3-P**, which re-enter **glycolysis**.

```
Flowchart: Pentose phosphate pathway
Glucose-6-P ─(G6PD; NADP⁺→NADPH)→ 6-Phosphogluconolactone ─(lactonase)→
6-Phosphogluconate ─(6PGD; NADP⁺→NADPH, −CO₂)→ Ribulose-5-P
       ├─→ Ribose-5-P  (→ nucleotides, DNA/RNA)
       └─→ Xylulose-5-P
     Transketolase / transaldolase reactions
       → Sedoheptulose-7-P, Erythrose-4-P (→ aromatic amino acids)
       → Fructose-6-P + Glyceraldehyde-3-P  (→ glycolysis)
```

### Energy involvement
- **Overall (oxidative phase):** Glucose-6-P + 2 NADP⁺ + H₂O → Ribulose-5-P + 2 NADPH + 2 H⁺ + CO₂
- **Complete oxidation stoichiometry:** 6 Glucose-6-P + 12 NADP⁺ → 5 Glucose-6-P + 6 CO₂ + 12 NADPH
- **No ATP is directly produced**; the main products are **NADPH and pentoses**. (If G3P from the pathway enters lower glycolysis, some ATP can be formed.)

### Regulation
- **G6PD** is the key enzyme: **inhibited by high NADPH** (high NADPH/NADP⁺ ratio) and activated by NADP⁺.
- The non-oxidative phase adjusts to cell needs: if the cell needs more ribose than NADPH, F6P and G3P are converted to ribose-5-P via the reversible reactions.

### Significance
1. **NADPH** for biosynthesis of **fatty acids, amino acids, nucleotides**, and for protection against oxidative stress (glutathione reduction).
2. **Ribose-5-phosphate** for **nucleotides, DNA, RNA, ATP, NAD, FAD, CoA**.
3. **Erythrose-4-P** for **aromatic amino acids** (phenylalanine, tyrosine, tryptophan).
4. Metabolism of **pentose sugars** (xylose, arabinose) obtained from plant material.
5. In some bacteria (e.g. *Acetobacter*, heterolactic organisms) it is a main catabolic route.
6. Related to the **Calvin cycle** (CO₂ fixation shares many reactions).

---

## 7.6 Entner–Doudoroff (ED) Pathway ⭐

### Introduction
- Discovered by **Nathan Entner and Michael Doudoroff (1952)** in *Pseudomonas saccharophila*.
- An **alternative pathway of glucose breakdown to pyruvate**, found mainly in **Gram-negative bacteria**, especially **strict aerobes** that lack the glycolytic enzyme **phosphofructokinase** (and so cannot use the EMP pathway).
- **Organisms:** ***Pseudomonas*** (*P. aeruginosa*), ***Zymomonas mobilis*** (anaerobic ethanol production – "pulque" and tequila fermentation), ***Azotobacter***, ***Rhizobium***, *Agrobacterium*, *Xanthomonas*, *Enterococcus faecalis*, *E. coli* (when grown on gluconate), many archaea (modified forms).

### Reactions
| Step | Reaction | Enzyme |
|---|---|---|
| 1 | Glucose + ATP → Glucose-6-P | Hexokinase (−1 ATP) |
| 2 | Glucose-6-P + NADP⁺ → 6-Phosphogluconolactone + **NADPH** | Glucose-6-P dehydrogenase |
| 3 | 6-Phosphogluconolactone → **6-Phosphogluconate** | Lactonase |
| **4** | 6-Phosphogluconate → **2-Keto-3-deoxy-6-phosphogluconate (KDPG)** + H₂O | **6-Phosphogluconate dehydratase** (**unique enzyme**) |
| **5** | KDPG → **Pyruvate + Glyceraldehyde-3-P** | **KDPG aldolase** (**unique enzyme**) |
| 6 | Glyceraldehyde-3-P → → **Pyruvate** (via lower glycolysis) | Glycolytic enzymes: +1 NADH, +2 ATP |

```
Flowchart: Entner–Doudoroff pathway
Glucose ─(ATP)→ Glucose-6-P ─(NADP⁺→NADPH)→ 6-Phosphogluconolactone → 6-Phosphogluconate
  ─(6-phosphogluconate dehydratase, −H₂O)→ KDPG
  ─(KDPG aldolase)→ Pyruvate  +  Glyceraldehyde-3-P
                                    │ (NAD⁺→NADH; 2 ADP→2 ATP)
                                  Pyruvate
Unique enzymes: 6-phosphogluconate dehydratase and KDPG aldolase.
```

### Energy involvement ⭐
| | ATP | NADH | NADPH |
|---|---|---|---|
| Used | −1 (hexokinase) | | |
| Produced | +2 (from G3P → pyruvate) | +1 | +1 |
| **Net per glucose** | **+1 ATP** | **+1 NADH** | **+1 NADPH** |

**Overall:** Glucose + ADP + Pi + NAD⁺ + NADP⁺ → 2 Pyruvate + ATP + NADH + NADPH + 2 H⁺

- ED gives **half the ATP** of EMP (1 vs 2), but produces **NADPH** directly and needs fewer enzymes (less protein cost). Strict aerobes compensate by making plenty of ATP through respiration.
- In ***Zymomonas mobilis***, pyruvate → acetaldehyde → **ethanol** (anaerobic); because of the low ATP yield, *Zymomonas* consumes glucose very fast → high ethanol productivity.

### Significance
1. Main glucose pathway in *Pseudomonas* and other organisms lacking PFK.
2. Provides NADPH for biosynthesis.
3. Industrial **ethanol** production by *Zymomonas*.
4. Used for gluconate and sugar acid metabolism.
5. KDPG pathway is a **diagnostic** feature in taxonomy.

---

## 7.7 Phosphoketolase Pathway ⭐

### Introduction
- Also called the **heterolactic fermentation pathway** or **pentose phosphoketolase pathway** (in bifidobacteria, a variant called the **"bifid shunt"** uses fructose-6-phosphate phosphoketolase).
- Found in **heterofermentative lactic acid bacteria**: ***Leuconostoc*** (*L. mesenteroides*), **heterofermentative *Lactobacillus*** (*L. brevis*, *L. fermentum*, *L. kefir*), *Oenococcus*, and in ***Bifidobacterium*** (bifid shunt).
- These organisms **lack aldolase** (and triose phosphate isomerase), so they cannot use the EMP pathway.

### Reactions
| Step | Reaction | Enzyme |
|---|---|---|
| 1 | Glucose + ATP → Glucose-6-P | Hexokinase (−1 ATP) |
| 2 | Glucose-6-P + NAD(P)⁺ → 6-Phosphogluconate + NAD(P)H | G6P dehydrogenase (+ lactonase) |
| 3 | 6-Phosphogluconate + NAD(P)⁺ → **Ribulose-5-P** + **CO₂** + NAD(P)H | 6-Phosphogluconate dehydrogenase |
| 4 | Ribulose-5-P → **Xylulose-5-P** | Epimerase |
| **5** | **Xylulose-5-P + Pi → Glyceraldehyde-3-P + Acetyl phosphate** | **Phosphoketolase** (**key enzyme**; needs TPP) |
| 6a | Glyceraldehyde-3-P → → Pyruvate (+ 2 ATP, + 1 NADH) → **Lactate** (lactate dehydrogenase uses NADH) | Glycolytic enzymes, LDH |
| 6b | Acetyl phosphate → Acetyl-CoA → Acetaldehyde → **Ethanol** (uses 2 NAD(P)H) | Phosphotransacetylase, acetaldehyde dehydrogenase, alcohol dehydrogenase |

*(If an extra electron acceptor is available, acetyl phosphate can instead give **acetate + 1 extra ATP**.)*

```
Flowchart: Phosphoketolase (heterolactic) pathway
Glucose → Glucose-6-P → 6-Phosphogluconate ─(−CO₂)→ Ribulose-5-P → Xylulose-5-P
                                                                       │ Phosphoketolase
                                       ┌───────────────────────────────┴──────────┐
                              Glyceraldehyde-3-P                         Acetyl phosphate
                                   │ (2 ATP, NADH)                             │
                                Pyruvate                                  Acetyl-CoA
                                   │ (NADH)                                    │
                                LACTATE                              Acetaldehyde → ETHANOL
Products: 1 Lactate + 1 Ethanol + 1 CO₂ + 1 ATP (net)
```

### Energy involvement ⭐
**Overall:** **Glucose → 1 Lactate + 1 Ethanol + 1 CO₂ + 1 ATP (net)**
- ATP: −1 (hexokinase) + 2 (G3P → pyruvate) = **net 1 ATP** per glucose (half of homolactic).
- NAD(P)H produced in oxidative steps (2) and G3P oxidation (1) is re-oxidized in lactate (1) and ethanol (2) formation – balanced.

### Significance
1. Produces **CO₂** – responsible for **gas holes/texture** in some foods, and **leavening** in sourdough.
2. Produces **flavour compounds** in fermented foods: sauerkraut, kimchi, pickles, **gundruk**, sourdough, kefir; malolactic fermentation in wine (*Oenococcus oeni*).
3. Helps classify lactic acid bacteria: **homofermentative** (EMP → lactate only) vs **heterofermentative** (phosphoketolase → lactate + ethanol/acetate + CO₂).
4. *Leuconostoc mesenteroides* produces **dextran** (used in medicine).

---

## 7.8 Comparison of Glucose-Catabolizing Pathways ⭐

| Feature | EMP (glycolysis) | Pentose phosphate (HMP) | Entner–Doudoroff | Phosphoketolase |
|---|---|---|---|---|
| Key / unique enzyme(s) | **Phosphofructokinase, aldolase** | G6P dehydrogenase, 6-PG dehydrogenase, transketolase, transaldolase | **6-PG dehydratase, KDPG aldolase** | **Phosphoketolase** |
| Products from glucose | 2 Pyruvate | Ribose-5-P, CO₂, (F6P, G3P) | 2 Pyruvate | Lactate + ethanol (or acetate) + CO₂ |
| Net ATP / glucose | **2** | 0 (direct) | **1** | **1** |
| NADH | 2 | – | 1 | balanced (used up in fermentation) |
| NADPH | 0 | **2 per G6P** (12 per complete oxidation of 1 glucose) | **1** | (some NADPH in oxidative steps) |
| CO₂ released | No | Yes | No | Yes |
| Main role | Energy and precursors | NADPH and pentoses | Energy in organisms lacking PFK | Energy in heterofermenters |
| Organisms | Most bacteria, yeast, animals | Most organisms (with EMP) | *Pseudomonas*, *Zymomonas*, *Azotobacter* | *Leuconostoc*, heterofermentative *Lactobacillus*, *Bifidobacterium* |

---

## 7.9 Fermentation and Fermentative Pathways ⭐⭐

### Definition
**Fermentation** (in the strict physiological sense) is an **energy-yielding anaerobic process** in which **organic compounds act as both electron donors and final electron acceptors**. ATP is made **only by substrate-level phosphorylation**; there is **no electron transport chain** and **no external electron acceptor (O₂, NO₃⁻)**.
- (In industry, "fermentation" also means any large-scale microbial process, even aerobic.)

### Why ferment? – the role of NAD⁺ regeneration ⭐
- Glycolysis reduces NAD⁺ to NADH. Cells have only a small amount of NAD⁺.
- Without O₂ (and an ETS), NADH must be re-oxidized; otherwise glycolysis would stop.
- In fermentation, **pyruvate (or a derivative) accepts electrons from NADH**, regenerating **NAD⁺**. The reduced products (lactate, ethanol, etc.) are **excreted**.
- **Energy yield is low (2 ATP/glucose by EMP)** because most of the energy stays in the end products (ethanol, lactate).

### Major fermentative pathways (all start from pyruvate)

```
Diagram: Fermentation products from pyruvate
                                       PYRUVATE
     ┌────────────┬─────────────┬────────────┼────────────┬──────────────┬─────────────┐
 Lactate       Ethanol + CO₂   Mixed acids    2,3-Butanediol  Propionate +   Butyrate,
 (homolactic;  (alcoholic;    (lactate,      + CO₂ (butane-  acetate + CO₂  butanol,
 Lactobacillus,Saccharomyces, acetate,       diol; Entero-  (Propioni-     acetone
 Streptococcus) Zymomonas)    succinate,     bacter,        bacterium)     (Clostridium)
                              ethanol, CO₂,  Klebsiella)
                              H₂; E. coli)
```

#### 1. Homolactic acid fermentation
- **Pyruvate + NADH + H⁺ → Lactate + NAD⁺** (enzyme: **lactate dehydrogenase**)
- Overall: **Glucose → 2 Lactate + 2 ATP**
- Organisms: ***Lactobacillus*** (homofermentative: *L. delbrueckii*, *L. acidophilus*, *L. casei*), ***Streptococcus***, ***Lactococcus lactis***, *Enterococcus*, *Pediococcus*; also human muscle (anaerobic exercise).
- Uses: **yoghurt/curd (dahi)**, cheese, pickles, silage, sauerkraut; lactic acid industry. Causes **dental caries** (*S. mutans*).

#### 2. Heterolactic fermentation
- Via the **phosphoketolase pathway** (7.7): Glucose → Lactate + Ethanol + CO₂ + 1 ATP.
- *Leuconostoc*, *L. brevis*.

#### 3. Alcoholic fermentation
- **Pyruvate → Acetaldehyde + CO₂** (enzyme: **pyruvate decarboxylase**, needs TPP)
- **Acetaldehyde + NADH + H⁺ → Ethanol + NAD⁺** (enzyme: **alcohol dehydrogenase**)
- Overall: **Glucose → 2 Ethanol + 2 CO₂ + 2 ATP**
- Organisms: **yeasts** (*Saccharomyces cerevisiae*), ***Zymomonas mobilis*** (via ED pathway), some moulds (*Mucor*).
- Uses: **beer, wine, jaand, raksi, bread** (CO₂ makes dough rise), fuel ethanol.

#### 4. Mixed acid fermentation
- Characteristic of the **family Enterobacteriaceae**: ***E. coli***, ***Salmonella***, *Shigella*, *Proteus*.
- Products: **lactate, acetate, succinate, formate, ethanol, CO₂ and H₂** (formate → CO₂ + H₂ by **formic hydrogen lyase**; *Shigella* and *S.* Typhi lack this enzyme, so they produce **no gas**).
- Produces **large amounts of acid** → pH < 4.4 → basis of the **Methyl Red (MR) test (positive)**.

#### 5. Butanediol fermentation
- Organisms: ***Enterobacter aerogenes***, ***Klebsiella pneumoniae***, *Serratia*, *Bacillus*.
- 2 Pyruvate → α-acetolactate → **acetoin** (acetylmethylcarbinol) → **2,3-butanediol** (+ CO₂, ethanol, less acid).
- Less acid → **MR negative**; acetoin detected by the **Voges–Proskauer (VP) test (positive)**.
- Ratio of CO₂:H₂ is high (5:1) compared to mixed acid (1:1).

#### 6. Propionic acid fermentation
- Organisms: ***Propionibacterium*** (*P. freudenreichii*), *Veillonella*.
- 3 Lactate → 2 **Propionate** + 1 **Acetate** + **CO₂** + H₂O (via succinate–propionate / methylmalonyl-CoA pathway; needs **vitamin B₁₂**).
- Use: **Swiss (Emmental) cheese** – CO₂ forms the **"eyes" (holes)**, propionate gives nutty flavour; vitamin B₁₂ production.

#### 7. Butyric acid and butanol–acetone fermentation
- Organisms: ***Clostridium*** (*C. butyricum*, ***C. acetobutylicum***).
- Products: **butyrate, acetate, CO₂, H₂**; later (solventogenic phase) **butanol, acetone, isopropanol, ethanol**.
- Use: **Weizmann process** (acetone production during World War I); butanol biofuel. Causes **spoilage** (butyric odour of rancid butter, gas in cheese).

#### 8. Others (📘)
- **Methanogenic** (anaerobic respiration actually; archaea), **Stickland reaction** (amino acid fermentation by *Clostridium*: one amino acid oxidized, another reduced), **acetogenesis**.

### Summary table of fermentations ⭐
| Fermentation | Main products | Organisms | Application / test |
|---|---|---|---|
| Homolactic | Lactic acid | *Lactobacillus*, *Streptococcus*, *Lactococcus* | Curd, cheese, pickles |
| Heterolactic | Lactate, ethanol, CO₂ | *Leuconostoc*, *L. brevis* | Sauerkraut, gundruk, sourdough |
| Alcoholic | Ethanol, CO₂ | *Saccharomyces*, *Zymomonas* | Beer, wine, bread, raksi |
| Mixed acid | Lactate, acetate, succinate, formate, ethanol, CO₂, H₂ | *E. coli*, *Salmonella* | **MR positive** |
| Butanediol | 2,3-butanediol, acetoin, CO₂, ethanol | *Enterobacter*, *Klebsiella* | **VP positive** |
| Propionic | Propionate, acetate, CO₂ | *Propionibacterium* | Swiss cheese |
| Butyric / butanol–acetone | Butyrate, butanol, acetone, CO₂, H₂ | *Clostridium* | Solvents; spoilage |

### Fermentation vs Respiration ⭐
| Feature | Fermentation | Aerobic respiration | Anaerobic respiration |
|---|---|---|---|
| Final electron acceptor | **Organic** molecule (pyruvate, acetaldehyde) | **O₂** | **Inorganic** (NO₃⁻, SO₄²⁻, CO₂) or organic (fumarate) other than O₂ |
| ETS | **Absent** | Present | Present |
| ATP formation | **Substrate-level only** | SLP + **oxidative phosphorylation** | SLP + oxidative phosphorylation |
| ATP per glucose | **2** (EMP) | **38** (classical) | Between (less than aerobic) |
| TCA cycle | Not used | Complete | Usually used |
| Glucose oxidation | Incomplete | Complete to CO₂ + H₂O | Complete or nearly |
| End products | Organic (lactate, ethanol) | CO₂, H₂O | CO₂ + reduced acceptor (N₂, H₂S, CH₄) |
| Organisms | Lactic acid bacteria, yeast (anaerobic) | Aerobes, facultatives | *Pseudomonas* (nitrate), *Desulfovibrio* (sulfate), methanogens |

---

## 7.10 Electron Transport System (ETS) and Oxidative Phosphorylation ⭐⭐

### Definition
The **electron transport system (electron transport chain, ETC; respiratory chain)** is a series of **membrane-bound electron carriers** arranged in order of increasing redox potential, which pass electrons from **NADH and FADH₂** to a **final electron acceptor** (O₂ in aerobic respiration). The energy released is used to **pump protons (H⁺)** across the membrane, creating a **proton motive force (PMF)** that drives **ATP synthesis by ATP synthase**. This coupled process is **oxidative phosphorylation**.

### Location
- **Prokaryotes:** **plasma (cytoplasmic) membrane**; protons are pumped **out into the periplasm/exterior**.
- **Eukaryotes:** **inner mitochondrial membrane**; protons pumped into the intermembrane space.

### Components of the ETS (in order)
| Component | Description |
|---|---|
| **1. NADH dehydrogenase (Complex I)** | Flavoprotein containing **FMN** and **iron–sulfur (Fe–S) proteins**; accepts 2 e⁻ from NADH; **pumps protons** (4 H⁺) |
| **2. Succinate dehydrogenase (Complex II)** | Contains **FAD** and Fe–S; passes electrons from **succinate (FADH₂)** to quinone; **does not pump protons** (so FADH₂ gives fewer ATP) |
| **3. Quinones** | **Ubiquinone (coenzyme Q)** in mitochondria and many Gram-negatives; **menaquinone** in Gram-positives and anaerobic respiration. **Lipid-soluble, mobile** carriers of 2 e⁻ + 2 H⁺ |
| **4. Cytochrome bc₁ complex (Complex III)** | Cytochromes b and c₁ + Fe–S (Rieske) protein; **Q cycle** pumps protons (4 H⁺) |
| **5. Cytochrome c** | Small, mobile, water-soluble **haem protein** carrying 1 e⁻ to the terminal oxidase |
| **6. Cytochrome c oxidase (Complex IV, cytochrome aa₃)** | Contains haem a, a₃ and **copper**; transfers electrons to **O₂ → H₂O**; pumps protons (2 H⁺) |
| **7. ATP synthase (Complex V, F₀F₁-ATPase)** | **F₀** = membrane proton channel (rotor); **F₁** = catalytic head (makes ATP). Protons flowing back through F₀ rotate it → **ATP synthesis** |

- **Cytochromes:** proteins with **haem (iron porphyrin)** groups; iron changes between **Fe³⁺ (oxidized) and Fe²⁺ (reduced)**, carrying **one electron** at a time. Types (a, b, c, d, o) differ in their haem and absorption spectra.

```
Diagram: Electron transport chain (mitochondrial / Gram-negative type)
OUTSIDE (periplasm)      4H⁺            4H⁺           2H⁺                     H⁺ H⁺ H⁺
   ================= [Complex I] ── Q ── [Complex III] ── cyt c ── [Complex IV] ===== [ATP synthase F₀]
   membrane            ↑           ↑                                    ↓                 │ F₁
INSIDE (cytoplasm)  NADH → NAD⁺   [Complex II]                      ½O₂ + 2H⁺ → H₂O     ADP + Pi → ATP
                                  Succinate → Fumarate (FADH₂)
Electron flow:  NADH → FMN/Fe-S → Q → cyt b → cyt c₁ → cyt c → cyt a → cyt a₃ → O₂
Labels: Complexes I–IV, ubiquinone (Q), cytochrome c, ATP synthase (F₀, F₁),
proton pumping, direction of electron flow, O₂ → H₂O.
```

**Sequence of electron flow (redox potentials from −0.32 V to +0.82 V):**
**NADH → FMN → Fe–S → CoQ → cyt b → cyt c₁ → cyt c → cyt a → cyt a₃ → O₂**

### Chemiosmotic theory (Peter Mitchell, 1961; Nobel Prize 1978) ⭐
1. Electron transport carriers are arranged asymmetrically in the membrane.
2. As electrons flow, **protons are pumped out** across the membrane.
3. This creates a **proton motive force (PMF)** = **chemical gradient (ΔpH)** + **electrical gradient (membrane potential, Δψ)** – outside is acidic and positive.
4. The membrane is **impermeable to H⁺**, so protons can return only through **ATP synthase**.
5. Proton flow through ATP synthase drives **ADP + Pi → ATP**.
- About **3–4 H⁺** must flow through ATP synthase for each ATP.

**Uses of PMF in bacteria (other than ATP synthesis):** **flagellar rotation**, **active transport** (symport/antiport), reverse electron flow (in chemolithotrophs).

### P/O ratio
- Number of ATP formed per pair of electrons (per atom of O reduced).
- Classical: **NADH = 3**, **FADH₂ = 2**. Modern: **NADH ≈ 2.5**, **FADH₂ ≈ 1.5**.

### Special features of bacterial ETS ⭐
1. Located in the **plasma membrane**.
2. **Branched** chains with **different terminal oxidases** (cytochrome **bo₃, bd, aa₃, cbb₃**) used under different O₂ levels; e.g. *E. coli* uses cytochrome **bo₃** (high O₂) and **bd** (low O₂, high affinity).
3. Many bacteria **lack cytochrome c** (e.g. ***E. coli*** and Enterobacteriaceae) → **oxidase test negative**; bacteria with cytochrome c oxidase (*Pseudomonas*, *Vibrio*, *Neisseria*) are **oxidase positive**.
4. May use **different quinones** (ubiquinone or menaquinone).
5. Fewer protons pumped in some chains → lower P/O ratios.
6. Can use **final electron acceptors other than O₂** (anaerobic respiration).

### Anaerobic respiration (📘 important)
Uses the ETS but with a final electron acceptor **other than O₂**:
| Electron acceptor | Product | Process | Organisms |
|---|---|---|---|
| **Nitrate (NO₃⁻)** | NO₂⁻, N₂O, **N₂** | **Denitrification** (nitrate respiration) – loss of soil nitrogen | *Pseudomonas*, *Paracoccus*, *Bacillus*, *E. coli* (to nitrite only) |
| **Sulfate (SO₄²⁻)** | **H₂S** | Sulfate reduction – black sediments, rotten-egg smell, corrosion | ***Desulfovibrio***, *Desulfotomaculum* |
| **Carbon dioxide (CO₂)** | **CH₄** | **Methanogenesis** – biogas | **Methanogenic archaea** (*Methanobacterium*, *Methanococcus*) |
| **Fumarate** | Succinate | Fumarate respiration | *E. coli*, *Wolinella* |
| **Ferric iron (Fe³⁺)** | Fe²⁺ | Iron reduction | *Geobacter*, *Shewanella* |
| Sulfur (S⁰) | H₂S | Sulfur respiration | *Desulfuromonas* |

Energy yield is **less than aerobic respiration** because these acceptors have **less positive redox potentials** than O₂.

### Inhibitors of the ETS and oxidative phosphorylation
| Inhibitor | Site of action |
|---|---|
| **Rotenone**, amytal | Complex I |
| **Malonate** | Succinate dehydrogenase (competitive) |
| **Antimycin A** | Complex III |
| **Cyanide (CN⁻), azide (N₃⁻), carbon monoxide (CO), H₂S** | **Cytochrome c oxidase (Complex IV)** |
| **Oligomycin** | ATP synthase (F₀) |
| **Uncouplers: 2,4-dinitrophenol (DNP)**, gramicidin, thermogenin | Carry H⁺ across the membrane, destroying the PMF → electron transport continues but **no ATP is made** (energy lost as heat) |

### Significance of ETS
1. Produces most of the cell's **ATP** in aerobic/anaerobic respiration.
2. Regenerates **NAD⁺ and FAD** for glycolysis and TCA.
3. Generates **PMF** for motility and transport.
4. Anaerobic respiration drives **nitrogen and sulfur cycles** and **methane formation**.
5. Basis of the **oxidase test** in bacterial identification.

---

## 7.11 Regulation of Metabolism – General Principles (📘)
Cells avoid waste by controlling pathways at:
1. **Enzyme activity (fast, seconds):**
   - **Allosteric regulation** – effector binds a regulatory site (e.g. ATP inhibits PFK; F-1,6-bP activates pyruvate kinase).
   - **Feedback (end-product) inhibition** – the final product of a pathway inhibits the first committed enzyme (e.g. isoleucine inhibits threonine deaminase; CTP inhibits aspartate transcarbamoylase).
   - **Covalent modification** – phosphorylation/dephosphorylation (glycogen phosphorylase, isocitrate dehydrogenase in *E. coli*), adenylylation (glutamine synthetase).
2. **Enzyme amount (slow, minutes):**
   - **Induction** (lac operon induced by lactose) and **repression** (trp operon repressed by tryptophan).
   - **Catabolite repression** – glucose represses enzymes for other sugars (cAMP–CRP); explains **diauxic growth**.
3. **Compartmentation** (in eukaryotes) and **energy charge** (ATP/ADP/AMP ratio).

---

## 7.12 Revision Summary
- Metabolism = catabolism + anabolism; ATP by SLP, oxidative phosphorylation, photophosphorylation.
- **EMP:** glucose → 2 pyruvate; net **2 ATP + 2 NADH**; regulatory enzymes hexokinase, **PFK** (main), pyruvate kinase.
- **Glycogenesis:** G6P → G1P → **ADP-glucose (bacteria)/UDP-glucose (animals)** → glycogen synthase (α-1,4) + branching enzyme (α-1,6). **Glycogenolysis:** phosphorylase → G1P (+ debranching enzyme) → G6P.
- **TCA:** acetyl-CoA → 2 CO₂ + **3 NADH + 1 FADH₂ + 1 GTP** per turn; amphibolic.
- Aerobic glucose oxidation = **38 ATP** (prokaryotes, classical).
- **PPP:** NADPH + ribose-5-P; key enzyme G6PD.
- **ED:** KDPG; 6-PG dehydratase + KDPG aldolase; **1 ATP + 1 NADH + 1 NADPH**; *Pseudomonas*, *Zymomonas*.
- **Phosphoketolase:** lactate + ethanol + CO₂ + **1 ATP**; *Leuconostoc*.
- **Fermentations:** homolactic, heterolactic, alcoholic, mixed acid (MR+), butanediol (VP+), propionic, butyric.
- **ETS:** NADH → Complex I → Q → III → cyt c → IV → O₂; chemiosmosis (Mitchell), ATP synthase; bacterial ETS in plasma membrane, branched; anaerobic respiration uses NO₃⁻, SO₄²⁻, CO₂.

---

# Exam Preparation – Chapter 7

### A. Long-answer questions
1. Describe the EMP pathway with its energy yield and regulation.
2. Describe the TCA cycle. Explain why it is called an amphibolic pathway. Calculate the ATP yield from complete oxidation of glucose.
3. Describe the pentose phosphate pathway and its significance.
4. Describe the Entner–Doudoroff pathway and compare it with the EMP pathway.
5. What is fermentation? Describe the different types of microbial fermentation with examples.
6. Describe the electron transport system and the chemiosmotic theory of ATP synthesis.
7. Describe glycogenesis and glycogenolysis and their regulation.
8. Describe the phosphoketolase pathway.

#### Model answer outline – Q6 (ETS)
1. **Introduction/definition** of ETS and oxidative phosphorylation.
2. **Location** – plasma membrane (bacteria), inner mitochondrial membrane (eukaryotes).
3. **Components** – Complex I (FMN, Fe–S), Complex II (FAD), quinones, Complex III (cyt b, c₁), cyt c, Complex IV (cyt a, a₃, Cu), ATP synthase (F₀F₁).
4. **Sequence of electron flow** with diagram.
5. **Chemiosmotic theory** – proton pumping, PMF (ΔpH + Δψ), ATP synthase.
6. **P/O ratio and ATP yield** (NADH 3, FADH₂ 2; total 38).
7. **Bacterial ETS features** – branched, different oxidases, lack of cyt c in *E. coli*.
8. **Anaerobic respiration** – nitrate, sulfate, CO₂.
9. **Inhibitors** – rotenone, antimycin A, cyanide, oligomycin, DNP.
10. **Conclusion** – ETS is the main ATP source and provides PMF for transport and motility.

### B. Short-answer questions
1. Substrate-level vs oxidative phosphorylation. 2. Regulation of glycolysis. 3. Pyruvate dehydrogenase complex. 4. Glyoxylate cycle. 5. Mixed acid fermentation. 6. Butanediol fermentation. 7. Alcoholic fermentation. 8. Anaerobic respiration. 9. Chemiosmotic hypothesis. 10. ATP synthase. 11. Uncouplers. 12. Anaplerotic reactions. 13. Homolactic vs heterolactic fermentation.

### C. Very short-answer questions (with answers)
1. Net ATP from EMP? – **2.**
2. Key regulatory enzyme of glycolysis? – **Phosphofructokinase-1.**
3. Unique intermediate of ED pathway? – **KDPG (2-keto-3-deoxy-6-phosphogluconate).**
4. Key enzyme of phosphoketolase pathway? – **Phosphoketolase.**
5. Sugar nucleotide for bacterial glycogen synthesis? – **ADP-glucose.**
6. Enzyme breaking α-1,4 bonds in glycogenolysis? – **Glycogen phosphorylase.**
7. Number of CO₂ per turn of TCA? – **2.**
8. Who proposed the chemiosmotic theory? – **Peter Mitchell (1961).**
9. Main product of the PPP? – **NADPH and ribose-5-phosphate.**
10. Final electron acceptor in fermentation? – **Organic molecule (e.g. pyruvate/acetaldehyde).**
11. Inhibitor of cytochrome oxidase? – **Cyanide (also CO, azide).**
12. ATP from complete aerobic oxidation of glucose in prokaryotes (classical)? – **38.**
13. Organism using ED pathway for ethanol? – ***Zymomonas mobilis.***
14. Enzyme inhibited by fluoride? – **Enolase.**

### D. Definitions
Metabolism, catabolism, anabolism, amphibolic pathway, substrate-level phosphorylation, oxidative phosphorylation, fermentation, aerobic respiration, anaerobic respiration, proton motive force, P/O ratio, uncoupler, anaplerotic reaction, feedback inhibition, glycogenesis, glycogenolysis.

### E. Differentiate between
1. Fermentation and respiration (table 7.9).
2. Aerobic and anaerobic respiration.
3. EMP and ED pathways.
4. Glycolysis and PPP.
5. Glycogenesis and glycogenolysis (table 7.3).
6. Homolactic and heterolactic fermentation:

| Homolactic | Heterolactic |
|---|---|
| EMP pathway | Phosphoketolase pathway |
| Product: lactate only (2 per glucose) | Lactate + ethanol (or acetate) + CO₂ |
| 2 ATP/glucose | 1 ATP/glucose |
| Has aldolase | Lacks aldolase; has phosphoketolase |
| *Lactobacillus delbrueckii*, *Streptococcus* | *Leuconostoc*, *L. brevis* |

7. Mixed acid and butanediol fermentation:

| Mixed acid | Butanediol |
|---|---|
| *E. coli*, *Salmonella* | *Enterobacter*, *Klebsiella* |
| Large amounts of acids | Mainly neutral 2,3-butanediol |
| MR +, VP − | MR −, VP + |
| CO₂:H₂ = 1:1 | CO₂:H₂ ≈ 5:1 |

8. NADH and NADPH. 9. Substrate-level and oxidative phosphorylation.

### F. Diagram-based questions
1. EMP pathway. 2. TCA cycle. 3. ED pathway. 4. PPP. 5. Phosphoketolase pathway. 6. ETS with ATP synthase. 7. Fermentation products from pyruvate.

### G. MCQs
1. The number of NADH produced per turn of the TCA cycle is: (a) 1 (b) 2 (c) 3 (d) 4
   **Answer: (c).**
2. Which pathway lacks phosphofructokinase? (a) EMP (b) ED (c) TCA (d) Glycogenesis
   **Answer: (b)** – ED is used by organisms lacking PFK.
3. Succinate dehydrogenase is part of complex: (a) I (b) II (c) III (d) IV
   **Answer: (b).**
4. Methyl red positive organisms carry out: (a) butanediol fermentation (b) mixed acid fermentation (c) alcoholic fermentation (d) propionic fermentation
   **Answer: (b).**
5. Swiss cheese holes are produced by: (a) *Lactobacillus* (b) *Propionibacterium* (c) *Clostridium* (d) *Saccharomyces*
   **Answer: (b).**
6. Uncouplers like DNP: (a) block electron flow (b) dissipate the proton gradient (c) inhibit ATP synthase directly (d) inhibit glycolysis
   **Answer: (b).**
7. The ETS of bacteria is located in: (a) mitochondria (b) cell wall (c) plasma membrane (d) ribosome
   **Answer: (c).**
8. In glycogenolysis the product of phosphorylase is: (a) glucose (b) glucose-6-P (c) glucose-1-P (d) UDP-glucose
   **Answer: (c).**
9. Final electron acceptor in methanogenesis: (a) O₂ (b) NO₃⁻ (c) SO₄²⁻ (d) CO₂
   **Answer: (d).**
10. Net ATP yield of the phosphoketolase pathway per glucose: (a) 1 (b) 2 (c) 3 (d) 38
   **Answer: (a).**

### H. Commonly confused concepts
- **Fermentation** has **no ETS**; **anaerobic respiration** has an ETS without O₂.
- **NADH** → energy (catabolism); **NADPH** → biosynthesis.
- **ADP-glucose** in bacterial glycogen synthesis; **UDP-glucose** in animals.
- **38 ATP** (prokaryotes) vs **36** (eukaryotes, classical); modern 30–32.
- *E. coli* is **oxidase negative** (no cytochrome c oxidase) but has an ETS.

### I. Terms to memorize
ATP, NAD⁺, NADP⁺, FAD, CoA, TPP, PFK, aldolase, enolase, pyruvate kinase, PDH complex, citrate synthase, isocitrate dehydrogenase, α-KG dehydrogenase, succinate dehydrogenase, G6PD, transketolase, transaldolase, KDPG aldolase, phosphoketolase, lactate dehydrogenase, pyruvate decarboxylase, alcohol dehydrogenase, formic hydrogen lyase, acetoin, cytochrome, quinone, ATP synthase, PMF, chemiosmosis, denitrification, methanogenesis.
