# Chapter 9: Microscopy and Techniques of Handling Microorganisms

> **Syllabus (✅ official, 8 hrs):** Microscopes (light, stereo, dark field, phase contrast, electron, fluorescence); types of staining and nature of dyes/stains; different types of staining methods for microorganisms; aseptic techniques in microbiology.
> 📘 Reference: Prescott's Microbiology, Ch. "Microscopy"; Pelczar, Ch. "Microscopy and Staining"; Tortora, Ch. 3 "Observing Microorganisms Through a Microscope"; Cappuccino & Sherman (staining exercises).

---

## 9.1 Introduction – Basic Principles of Microscopy

**Microscope:** an instrument that produces **enlarged images** of objects too small to be seen with the naked eye (resolving power of the human eye ≈ **0.1–0.2 mm**).

### Units of measurement
| Unit | Value | Used for |
|---|---|---|
| Millimetre (mm) | 10⁻³ m | Helminth eggs (large), colonies |
| **Micrometre (µm)** | 10⁻⁶ m | **Bacteria (0.2–2 µm)**, fungi, protozoa |
| **Nanometre (nm)** | 10⁻⁹ m | **Viruses (20–300 nm)**, cell structures |
| Ångström (Å) | 10⁻¹⁰ m | Molecules |

### Key optical terms ⭐
| Term | Definition |
|---|---|
| **Magnification** | How many times the image is **larger** than the object. **Total magnification = objective magnification × eyepiece (ocular) magnification** (e.g. 100× × 10× = **1000×**). |
| **Resolution (resolving power)** | The ability to **distinguish two close points as separate**. The **limit of resolution (d)** is the smallest distance between two points that can still be seen as separate. **Smaller d = better resolution.** |
| **Numerical aperture (NA)** | Measure of the light-gathering ability of a lens: **NA = n sin θ**, where n = refractive index of the medium between specimen and lens and θ = half the angle of the cone of light entering the lens. |
| **Refractive index (n)** | Measure of how much a medium bends light (air = 1.00, water = 1.33, glass and **immersion oil = 1.515**). |
| **Working distance** | Distance between the objective and the specimen when in focus (shorter at higher magnification). |
| **Contrast** | Difference in light intensity between the object and background. |
| **Parfocal** | Objectives remain nearly in focus when changed. |

### Abbe's equation (limit of resolution) ⭐
**d = 0.5 λ / NA** (also written d = 0.61 λ / NA)
- λ = wavelength of light used; NA = numerical aperture.
- **Resolution improves** with **shorter wavelength** and **higher NA**.
- With visible light (λ ≈ 500–550 nm) and an oil immersion lens (NA 1.25–1.4), **d ≈ 0.2 µm** → the **practical limit of the light microscope is about 0.2 µm**, so bacteria can be seen, but viruses (mostly <0.2 µm) cannot.
- **Maximum useful magnification** of the light microscope ≈ 1000–1500×; beyond this, "**empty magnification**" (bigger but no more detail).

### Why use immersion oil? ⭐
- When light passes from glass (n = 1.515) into **air** (n = 1.0) it is **refracted (bent)** and scattered; much light is lost and does not enter the small 100× objective → poor image.
- **Immersion oil has the same refractive index as glass (1.515)**, so light passes straight from slide to lens **without refraction**.
- This **increases NA (up to ~1.4) and therefore resolution**, and makes the image brighter.

```
Diagram: Oil immersion
 Without oil:            With oil:
   Objective lens          Objective lens
       │   ╲  light           │││  light rays enter
   (air) ╲  refracted     (oil, n=1.515) straight
 ═════════════ slide    ═════════════ slide (n=1.515)
Labels: objective, oil, slide, light rays, refraction lost without oil.
```

---

## 9.2 Types of Microscopes

```
Classification of microscopes
Microscopes
├── Light (optical) microscopes – use visible/UV light, glass lenses
│   ├── Simple microscope (single lens – Leeuwenhoek; hand lens)
│   ├── Compound microscope
│   │   ├── Bright-field
│   │   ├── Dark-field
│   │   ├── Phase-contrast (and DIC – differential interference contrast)
│   │   ├── Fluorescence (and confocal)
│   └── Stereo (dissecting) microscope
└── Electron microscopes – use electron beam, electromagnetic lenses
    ├── Transmission electron microscope (TEM)
    └── Scanning electron microscope (SEM)
(Also: scanning probe microscopes – atomic force, scanning tunnelling)
```

---

## 9.3 Light (Bright-Field) Compound Microscope ⭐⭐

### Principle
Light from a source passes through the **condenser**, then through the **specimen**, and is collected by the **objective lens**, which forms a magnified **real, inverted image**; the **eyepiece (ocular)** further magnifies it into a **virtual, inverted, magnified image** seen by the eye. Specimens appear **dark on a bright background** because they absorb or scatter some light. Most bacteria are colourless and transparent, so they must usually be **stained**.

### Parts and functions
| Part | Function |
|---|---|
| **A. Mechanical parts** | |
| Base (foot) | Supports the microscope |
| Arm (limb) | Holds the body tube; used to carry the microscope |
| Body tube | Holds eyepiece at top and nosepiece at bottom (160 mm tube length in older microscopes) |
| Revolving nosepiece | Holds 3–4 objectives; rotates to change magnification |
| Stage | Platform for the slide; has a central hole for light |
| Mechanical stage / stage clips | Holds and moves the slide precisely |
| Coarse adjustment knob | Large movement to bring the specimen into focus (used with low power) |
| Fine adjustment knob | Small movement for sharp focus (used with high power and oil immersion) |
| **B. Optical parts** | |
| **Eyepiece (ocular lens)** | Magnifies the image formed by the objective, usually **10×** (may contain an **ocular micrometer**) |
| **Objective lenses** | Main magnifying lenses: **scanner 4×**, **low power 10×** (NA 0.25), **high power (high dry) 40–45×** (NA 0.65–0.75), **oil immersion 100×** (NA 1.25–1.4) |
| **Condenser** (Abbe condenser) | **Focuses light** onto the specimen; increases resolution; can be raised/lowered |
| **Iris diaphragm** | Controls the **amount of light** (and contrast) entering the condenser |
| **Light source / mirror** | Electric lamp (tungsten/halogen/LED) or concave mirror |
| Filters | Adjust colour/intensity of light |

```
Diagram: Compound light microscope
            ┌─┐  ← Eyepiece (ocular, 10×)
            │ │
            │ │  ← Body tube
       ┌────┴─┴────┐
       │  Revolving │ ← Nosepiece
       └──┬──┬──┬──┘
          │  │  │   ← Objectives (4×, 10×, 40×, 100×)
   ═══════════════════  ← Stage (with clips/mechanical stage)
           [▼]         ← Condenser + iris diaphragm
           (●)         ← Light source / mirror
  Arm ─┤  (◎) coarse adjustment, (○) fine adjustment
   ─────────────────── ← Base
Labels: eyepiece, body tube, nosepiece, objectives, stage, stage clips,
condenser, iris diaphragm, light source, coarse and fine adjustment, arm, base.
```

### Uses
Observation of **stained** bacteria (Gram stain), fungi, protozoa, blood smears, helminth eggs; cell counting; micrometry.

### Care of the microscope (📘 practical)
Carry with both hands; clean lenses with lens paper only; wipe oil from the 100× objective after use; never use coarse adjustment with the oil objective; store with low-power objective in position and covered.

---

## 9.4 Stereo (Dissecting) Microscope ⭐

### Principle
A **stereo microscope** uses **two separate optical paths (two objectives and two eyepieces)**, one for each eye, viewing the specimen from slightly different angles. The brain combines the two images into a **three-dimensional (3D) image**.

### Features
- **Low magnification**: usually **5× to 50×** (up to ~100×).
- **Large working distance** – allows manipulation/dissection under the microscope.
- **Upright, non-inverted image** (uses prisms).
- Uses **reflected (incident) light** from above, and/or transmitted light from below.
- Large **depth of field**; the specimen does not need to be thin or on a slide.

### Uses
- Studying **colony morphology** of bacteria and fungi on plates.
- Observing **fungal fruiting bodies**, sporangia, conidia on agar.
- **Helminths** (adult worms), insects, ticks, mites.
- Picking colonies, dissection, micromanipulation.
- Examining plant tissues and seeds (plant pathology).

### Compound vs Stereo microscope
| Compound microscope | Stereo microscope |
|---|---|
| High magnification (40–1000×) | Low magnification (5–50×) |
| 2D image | **3D image** |
| Inverted image | Upright image |
| Transmitted light through thin specimen | Mostly reflected light; thick/opaque specimens |
| Short working distance | Long working distance |
| One objective at a time | Two optical paths |
| Bacteria, cells, stained smears | Colonies, insects, fungi, dissection |

---

## 9.5 Dark-Field Microscope ⭐

### Principle
- A special **dark-field condenser** with an **opaque central disc (stop)** blocks the central light rays; only a **hollow cone of oblique light** reaches the specimen.
- These oblique rays do **not enter the objective directly**. Only light **scattered or reflected by the specimen** enters the objective.
- Result: **bright (illuminated) objects on a dark (black) background** – like dust particles seen in a sunbeam in a dark room.

```
Diagram: Dark-field microscopy
         Objective
            │   ← only scattered light enters
            ✦   specimen (bright)
       ╱         ╲   oblique hollow cone of light (misses objective)
 ═══ [ ● opaque disc ] ═══  dark-field condenser
           light source
Labels: objective, specimen, hollow cone of light, opaque central stop,
dark-field condenser, light source; image = bright object on dark background.
```

### Uses
1. Observing **living, unstained** organisms and their **motility**.
2. Especially for **very thin bacteria** that are hard to stain and below the resolution of bright-field: **spirochaetes** – ***Treponema pallidum*** (syphilis), ***Leptospira*** (leptospirosis), *Borrelia*.
3. Examining flagellar movement.

**Advantages:** no staining (living cells, no distortion), good contrast for thin organisms. **Disadvantages:** internal structures not seen; dust and air bubbles also shine; needs intense light; specimen must be thin.

---

## 9.6 Phase-Contrast Microscope ⭐

### Principle
- Developed by **Frits Zernike (1930s; Nobel Prize in Physics 1953)**.
- Living, unstained cells are **transparent**: light passing through them is **not absorbed** but slightly **slowed down (phase shifted)** because cell structures have a higher **refractive index** than the surrounding medium. The eye cannot detect phase differences.
- The phase-contrast microscope **converts these small phase differences into differences in brightness (amplitude)** that the eye can see.
- **Components:**
  1. **Annular diaphragm (annulus/ring)** in the condenser – produces a hollow cone of light.
  2. **Phase plate (phase ring)** in the objective – retards or advances the direct (undeviated) light by **¼ wavelength**.
- Direct light and light diffracted by the specimen **interfere**: destructive interference makes dense structures look **dark against a bright background** (**dark/positive phase contrast**) or bright on a dark background (bright/negative phase contrast).

```
Diagram: Phase-contrast microscope (light path)
      Eyepiece
      Objective with PHASE PLATE (¼ λ shift of direct light)
         ↑ direct light + diffracted light → interference → contrast
      Specimen (transparent, living)
      Condenser with ANNULAR DIAPHRAGM (ring of light)
      Light source
Labels: annular diaphragm, condenser, specimen, objective, phase plate,
direct and diffracted rays, eyepiece.
```

### Uses
1. Observing **living, unstained cells** and their **internal structures**: **endospores** (bright/refractile), **inclusion bodies** (PHB, sulfur granules), vacuoles, nuclei of eukaryotic cells.
2. Studying **motility, cell division, sporulation**, and cell cycle in real time.
3. Examining **protozoa, yeasts, cell cultures** (viral cytopathic effect).

**Advantages:** no staining or fixing needed; internal details seen in living cells. **Disadvantages:** "halo" artefacts around objects; not suitable for thick specimens; expensive.

**DIC (Nomarski) microscope (📘):** uses polarized light and prisms to give a **3D-like, shadowed image** of living cells.

---

## 9.7 Fluorescence Microscope ⭐

### Principle
- **Fluorescence:** some substances (**fluorochromes**) **absorb light of a short wavelength (UV or blue)** and immediately **emit light of a longer wavelength (visible)**.
- The fluorescence microscope uses a **UV/blue light source** (mercury vapour lamp, xenon lamp, LEDs or lasers). Specimens are stained with **fluorescent dyes** or tagged with **fluorescent antibodies**.
- **Filters:**
  1. **Exciter (excitation) filter** – allows only the exciting wavelength (e.g. blue/UV) to reach the specimen.
  2. **Dichroic mirror** (in epifluorescence microscopes) – reflects excitation light to the specimen and passes emitted light to the eyepiece.
  3. **Barrier (emission) filter** – blocks the excitation (UV) light (protecting the eyes) and allows only the emitted fluorescent light through.
- Fluorescing objects appear **bright (coloured) against a dark background**.

```
Diagram: Epifluorescence microscope
     Eyepiece
       ↑ emitted light (longer λ, e.g. green)
   [Barrier filter]
   [Dichroic mirror] ←── [Exciter filter] ←── UV/blue lamp (mercury/xenon)
       ↓ excitation light
     Objective
     Specimen stained with fluorochrome → fluoresces
Labels: light source, exciter filter, dichroic mirror, objective, specimen,
barrier filter, eyepiece.
```

### Common fluorochromes
| Fluorochrome | Use / colour |
|---|---|
| **Auramine O (auramine–rhodamine)** | Stains **mycolic acids** – **acid-fast bacilli (*M. tuberculosis*)** appear **yellow-green**; faster screening of sputum than ZN (LED fluorescence microscopy recommended by WHO) |
| **Acridine orange** | Stains nucleic acids – DNA **green**, RNA/ssDNA **orange-red**; detects bacteria in blood cultures |
| **DAPI** | Binds DNA – **blue** fluorescence; total cell counts |
| **Fluorescein isothiocyanate (FITC)** | Conjugated to antibodies – **apple-green** fluorescence (immunofluorescence) |
| **Rhodamine** | Red-orange fluorescence |
| **Calcofluor white** | Binds **chitin and cellulose** – fungal cell walls fluoresce **blue-white** |
| **GFP (green fluorescent protein)** | Genetically encoded marker in research |

### Uses
1. **Diagnosis of tuberculosis** (auramine staining).
2. **Immunofluorescence** (fluorescent antibody technique, FAT): **direct** (labelled antibody against the antigen – e.g. rabies virus detection in brain tissue, *Legionella*, *Treponema*) and **indirect** (labelled anti-antibody – detection of antibodies in serum, e.g. syphilis FTA-ABS test).
3. Detecting fungi (calcofluor white), microbial ecology (counting cells with DAPI/acridine orange), live/dead staining.
4. **Confocal laser scanning microscope (CLSM)** (📘): uses a laser and pinhole to give sharp optical sections and **3D images** of thick specimens (biofilms).

**Advantages:** very sensitive and specific; detects small numbers of organisms; rapid. **Disadvantages:** expensive; fluorescence fades (**photobleaching**); needs dark room and special dyes.

---

## 9.8 Electron Microscope ⭐⭐

### Principle
- Uses a **beam of electrons** instead of light, and **electromagnetic lenses** (coils) instead of glass lenses.
- The **wavelength of electrons is extremely short** (about **0.005 nm** at 50–100 kV; about 100,000 times shorter than visible light), so the **resolution is very high** (**~0.1–0.5 nm** for TEM).
- Magnification: up to **100,000× – 1,000,000×** or more.
- Invented by **Ernst Ruska and Max Knoll (1931)** (Ruska: Nobel Prize 1986).
- The whole system is kept under **high vacuum** (electrons are scattered by air molecules), so **living specimens cannot be observed**.
- The image is seen on a **fluorescent screen** or recorded by a **camera/detector** (black and white; colour is added artificially).

### Two main types

#### (a) Transmission Electron Microscope (TEM)
- **Principle:** electrons **pass through (transmit)** a **very thin specimen** (ultrathin sections, 20–100 nm). Dense regions scatter electrons (appear dark); less dense regions let electrons through (appear light).
- **Components:** **electron gun** (heated **tungsten filament** cathode emits electrons) → **anode** accelerates them (high voltage, 50–100 kV or more) → **condenser lens** (electromagnet) focuses the beam → **specimen** (on a copper grid) → **objective lens** → **projector lens** → **fluorescent screen / photographic plate / CCD camera**. All inside a **vacuum column**.
- **Specimen preparation:**
  1. **Fixation** – glutaraldehyde and **osmium tetroxide**.
  2. **Dehydration** – ethanol or acetone series.
  3. **Embedding** – in plastic resin (epoxy, Epon).
  4. **Ultrathin sectioning** – with an **ultramicrotome** (glass or diamond knife).
  5. **Staining** – with **heavy metals** (**uranyl acetate, lead citrate**) to increase electron scattering (contrast).
- **Special techniques:**
  - **Negative staining** (phosphotungstic acid, uranyl acetate) – for **viruses**, flagella, pili: background dark, specimen light.
  - **Shadow casting** – coating with heavy metal (platinum) at an angle gives a 3D shadow.
  - **Freeze-fracture / freeze-etching** – frozen cells fractured along membranes to study **internal membrane structure**.
  - **Cryo-electron microscopy (cryo-EM)** – rapidly frozen unstained samples; near-atomic structures of proteins and viruses (Nobel 2017).
- **Uses:** **internal ultrastructure** of cells (cell wall layers, membranes, ribosomes, nucleoid, organelles), **viruses** (structure, capsid symmetry), flagella and pili.
- **Resolution:** ~**0.2 nm** (practical ~0.5 nm for biological specimens).

#### (b) Scanning Electron Microscope (SEM)
- **Principle:** a **fine electron beam scans** (moves back and forth across) the **surface** of the specimen. The beam knocks out **secondary electrons** from the surface, which are collected by a **detector** and converted into an image on a screen. The number of secondary electrons depends on the surface shape.
- Produces a **three-dimensional image of the surface** with great depth of field.
- **Specimen preparation:** fixation, dehydration, **critical point drying**, and **coating with a thin layer of gold or gold-palladium** (sputter coating) to conduct electrons.
- **Resolution:** **~1–10 nm** (lower than TEM).
- **Magnification:** up to ~**100,000–300,000×**.
- **Uses:** **surface features** of cells – shapes, arrangement, **flagella and pili on the surface, biofilms**, spores, fungal hyphae and spores, virus–cell attachment.

```
Diagram: TEM and SEM (simplified)
 TEM                                  SEM
 Electron gun (tungsten filament)     Electron gun
 Anode                                Condenser (electromagnetic) lenses
 Condenser lens                       Scanning coils (move beam)
 Specimen (ultrathin section)         Objective lens
 Objective lens                       Specimen surface (gold-coated)
 Projector lens                         ↑ secondary electrons → Detector
 Fluorescent screen / camera          → Monitor (3D surface image)
 (whole column under vacuum)          (vacuum)
```

### TEM vs SEM ⭐
| Feature | TEM | SEM |
|---|---|---|
| Electrons | **Pass through** the specimen | **Scan the surface**; secondary electrons detected |
| Image | **2D, internal structure** | **3D, surface** structure |
| Specimen | **Ultrathin sections** (20–100 nm) | Whole specimen; surface coated with gold |
| Staining | Heavy metals (uranyl acetate, lead citrate) | Metal coating (gold) |
| Resolution | **Higher (~0.2 nm)** | Lower (~1–10 nm) |
| Magnification | Up to 1,000,000× | Up to ~300,000× |
| Uses | Viruses, organelles, internal ultrastructure | Cell surface, shape, biofilms, spores |

### Light microscope vs Electron microscope ⭐
| Feature | Light microscope | Electron microscope |
|---|---|---|
| Source | **Visible (or UV) light** | **Electron beam** |
| Wavelength | 400–700 nm | ~0.005 nm |
| Lenses | **Glass** | **Electromagnetic** |
| Resolution | ~**0.2 µm** | ~**0.2 nm** (about 1000× better) |
| Useful magnification | Up to ~1000–1500× | Up to 1,000,000× and more |
| Medium | Air | **Vacuum** |
| Living specimens | **Can be observed** | **Cannot** (dead, fixed specimens) |
| Image | Natural/stained colours | Black and white (false colour added) |
| Image seen | Directly through eyepiece | On fluorescent screen/monitor |
| Specimen preparation | Simple, quick | Complex, time-consuming |
| Cost | Cheap | Very expensive |
| Viruses | Not visible (most) | **Visible** |

### Comparison of light microscopes (summary) ⭐
| Microscope | Image appearance | Specimen | Main uses |
|---|---|---|---|
| Bright-field | Dark object on bright background | Usually **stained**, killed | Gram stain, morphology |
| Dark-field | **Bright object on dark background** | **Living, unstained** | Spirochaetes (*Treponema*), motility |
| Phase-contrast | Dark (or bright) object with different internal densities | **Living, unstained** | Internal structures, spores, inclusions |
| Fluorescence | **Bright fluorescent object on dark background** | Stained with **fluorochromes** | TB (auramine), immunofluorescence |
| Stereo | 3D, upright, low magnification | Whole, thick specimens | Colonies, fungi, helminths |

---

## 9.9 Staining – Nature of Dyes and Stains ⭐⭐

### Why stain?
Most microorganisms are **colourless and transparent**; they have about the same refractive index as water, so they show **little contrast**. Staining:
1. **Increases contrast** so cells can be seen clearly.
2. Shows **size, shape and arrangement**.
3. **Differentiates** organisms into groups (Gram-positive vs Gram-negative; acid-fast vs non-acid-fast).
4. Shows **special structures** (capsule, spores, flagella, granules, nucleus).
5. Helps rapid **diagnosis** of infections (e.g. Gram stain of CSF in meningitis; ZN stain of sputum in TB).

### Dyes – chemical nature
- A **dye** (stain) is an **organic compound containing a coloured part**. Most are **salts** made of a **positive ion (cation)** and a **negative ion (anion)**; one of these is coloured – the **chromophore**.
- **Chromophore:** the chemical group that gives **colour** (has conjugated double bonds, e.g. –N=N– azo, quinoid ring, –NO₂). A compound with a chromophore is a **chromogen** (coloured but not necessarily a dye).
- **Auxochrome:** a group (e.g. –NH₂, –OH, –COOH, –SO₃H) that **ionizes** and allows the dye to **bind to cells** (salt formation) and can intensify colour.
- **Chromogen + auxochrome = dye.**

### Classification of dyes ⭐
| Type | Coloured ion | Binds to | Examples | Use |
|---|---|---|---|---|
| **Basic (cationic) dyes** | **Positive** (cation) | **Negatively charged** cell components – **nucleic acids, cell wall teichoic acids, acidic proteins**. Bacterial cells are **negatively charged** at neutral pH | **Crystal violet, methylene blue, safranin, basic fuchsin, malachite green** | **Most commonly used** for staining bacteria (simple, Gram, spore stains) |
| **Acidic (anionic) dyes** | **Negative** (anion) | **Positively charged** components (basic proteins); **repelled by the negatively charged bacterial surface** | **Eosin, nigrosin, India ink, Congo red, acid fuchsin, picric acid** | **Negative staining** (background stained, cells unstained); counterstain for cytoplasm in tissues |
| **Neutral dyes** | Both ions coloured (complex salts of acidic and basic dyes) | Both acidic and basic components | **Giemsa, Leishman's, Wright's stain** (eosin + methylene blue derivatives) | **Blood smears**, malaria parasites, protozoa |
| Fat-soluble (lipid) dyes | – | Dissolve in lipids | **Sudan black B**, Sudan III | PHB granules, fat |
| Fluorescent dyes | – | Specific targets | Auramine, acridine orange | Fluorescence microscopy |

**Memory trick:** "**B**asic dyes stain **B**acteria (both B's); **A**cidic dyes stain the **A**round (background)."

### Other important terms
| Term | Definition / example |
|---|---|
| **Mordant** | A substance that **increases the affinity** of a dye for the cell, forming an insoluble complex (**dye–mordant–cell**). E.g. **Gram's iodine** (Gram stain), **tannic acid** (flagella stain), **potassium alum**, phenol (in carbol fuchsin). |
| **Decolourizer** | Removes stain from some cells: **alcohol/acetone** (Gram), **acid-alcohol** (ZN). |
| **Counterstain** | A second stain of a contrasting colour applied after decolourization, to stain the decolourized cells: **safranin** (Gram), **methylene blue** (ZN), safranin (spore stain). |
| **Primary stain** | The first stain applied (crystal violet in Gram; carbol fuchsin in ZN). |
| **Intensifier** | Increases staining, e.g. **heat** (steaming in ZN and spore staining) and **phenol**. |
| **Metachromasia** | When a dye stains a structure a **different colour** from the dye itself (e.g. **volutin granules stain red-purple with blue methylene blue/toluidine blue**). |
| **Orthochromatic** | Stains the same colour as the dye. |
| **Progressive staining** | Stain applied until the desired intensity. **Regressive staining** – overstain and then decolourize. |

### Preparation of a bacterial smear (before staining) ⭐
1. **Clean slide:** grease-free (wipe with alcohol).
2. **Smear:** place a small drop of water/saline on the slide and **mix a small amount of culture** with a sterile loop (from broth, use a loopful directly); spread into a **thin, even film** about 1–2 cm.
3. **Air-dry** completely (do not heat to dry quickly).
4. **Heat fixation:** pass the slide (smear side up) **2–3 times through the flame**. (Alternatively, **chemical fixation** with methanol.)
   - **Purposes of fixation:** (a) **kills** the organisms (safety); (b) makes cells **stick (adhere)** to the slide; (c) **preserves** morphology; (d) makes cells **more permeable** to stain.
   - Overheating distorts cells.

---

## 9.10 Types of Staining Methods ⭐⭐

```
Classification of staining methods
Staining
├── Simple staining (one basic dye) – e.g. methylene blue, crystal violet
├── Negative staining (acidic dye; background) – India ink, nigrosin
├── Differential staining (two or more dyes; separates groups)
│   ├── Gram staining
│   └── Acid-fast staining (Ziehl–Neelsen; Kinyoun; auramine)
└── Special (structural) staining
    ├── Capsule staining (Anthony's, Hiss, India ink/negative)
    ├── Endospore staining (Schaeffer–Fulton; Dorner)
    ├── Flagella staining (Leifson's, Gray's)
    ├── Metachromatic granule staining (Albert's, Neisser's)
    ├── Nuclear staining (Feulgen)
    ├── Cell wall staining (Dyar's)
    └── Lipid staining (Sudan black – PHB)
```

### 9.10.1 Simple staining
- **Definition:** staining with a **single basic dye**.
- **Principle:** the positively charged chromophore of the basic dye binds to the **negatively charged** bacterial cell → **all cells stain the same colour**.
- **Stains:** **methylene blue** (1–2 min), **crystal violet** (30–60 s), **basic fuchsin / dilute carbol fuchsin** (15–30 s), safranin.
- **Procedure:** prepare and heat-fix smear → flood with stain for the required time → wash with water → blot dry → examine under oil immersion.
- **Result:** cells stained the colour of the dye (e.g. blue).
- **Uses:** shows **shape, size and arrangement**; Loeffler's methylene blue shows granules in *C. diphtheriae*.
- **Limitation:** does not differentiate between organisms.

### 9.10.2 Negative staining (indirect staining)
- **Principle:** an **acidic dye** (negatively charged chromophore) is **repelled** by the negatively charged bacterial surface, so it stains the **background**; **cells remain unstained (clear)** and stand out against a dark background.
- **Dyes:** **India ink, nigrosin, Congo red, eosin.**
- **Procedure:** mix a loopful of culture with a drop of nigrosin/India ink at one end of a slide → spread with the edge of a second slide (like a blood smear) to make a thin film → **air-dry; NO heat fixation** → examine.
- **Advantages:**
  1. **No heat fixation** and no harsh chemicals → **cell shape and size are not distorted** (more accurate size measurement).
  2. Demonstrates **capsules** (clear halo around cells), e.g. ***Cryptococcus neoformans*** in CSF (India ink).
  3. Shows bacteria that are hard to stain (spirochaetes).
- **Result:** colourless cells on a dark background.

### 9.10.3 Gram staining ⭐⭐⭐ (most important)
- **Developed by:** **Hans Christian Gram** (Danish physician), **1884**.
- **Definition:** a **differential staining** technique that divides bacteria into **Gram-positive** (retain crystal violet, purple) and **Gram-negative** (lose crystal violet, take the counterstain, pink/red).

**Reagents:**
| Step | Reagent | Role |
|---|---|---|
| 1 | **Crystal violet** (or gentian violet) | **Primary stain** |
| 2 | **Gram's iodine** (iodine + KI) | **Mordant** – forms **crystal violet–iodine (CV–I) complex** |
| 3 | **95% ethyl alcohol or acetone–alcohol** | **Decolourizer** (critical step) |
| 4 | **Safranin** (or dilute carbol fuchsin) | **Counterstain** |

**Procedure:**
1. Prepare a thin smear; air-dry; heat-fix.
2. Flood with **crystal violet** for **1 min**; rinse with water.
3. Flood with **Gram's iodine** for **1 min**; rinse.
4. **Decolourize** with **95% alcohol** (drop by drop) for **~10–30 seconds** until no more violet runs off; **rinse immediately** with water.
5. Counterstain with **safranin** for **30 s – 1 min**; rinse; blot dry.
6. Examine under **oil immersion (100×)**.

**Results:**
| | After crystal violet | After iodine | After alcohol | After safranin |
|---|---|---|---|---|
| **Gram-positive** | Purple | Purple (CV–I complex) | **Purple (retained)** | **Purple/violet** |
| **Gram-negative** | Purple | Purple | **Colourless** | **Pink/red** |

- Gram-positive: *Staphylococcus aureus* (purple cocci in clusters), *Bacillus*, *Streptococcus*.
- Gram-negative: *E. coli* (pink rods), *Salmonella*, *Pseudomonas*, *Neisseria*.

```
Flowchart: Gram staining
Smear → heat fix → Crystal violet (1 min) → wash → Gram's iodine (1 min) → wash
→ 95% alcohol (10–30 s) → wash → Safranin (30–60 s) → wash → dry → oil immersion
Result: Gram +ve = purple; Gram −ve = pink/red
```

**Mechanism (why the difference?) ⭐**
- Crystal violet enters both types of cells; iodine forms a **large CV–I complex** inside.
- **Gram-positive cells:** have a **thick, highly cross-linked peptidoglycan** layer and little lipid. **Alcohol dehydrates** the peptidoglycan, **shrinking the pores**, so the large CV–I complex is **trapped** inside → cells stay purple.
- **Gram-negative cells:** have a **thin peptidoglycan** and an **outer membrane rich in lipids (LPS)**. Alcohol **dissolves the lipid outer membrane** and the thin peptidoglycan cannot retain the complex → **CV–I is washed out** → cells become colourless and then take up **safranin** (pink).
- (Salton's cell wall theory; earlier "Mg-ribonucleate" theory is outdated.)

**Factors affecting Gram staining (sources of error):**
1. **Over-decolourization** → Gram-positive cells look Gram-negative (false negative). **Under-decolourization** → Gram-negative cells look Gram-positive.
2. **Age of culture:** old cultures (stationary/death phase) of Gram-positives may stain **Gram-variable or negative** (damaged walls) → use **18–24 h young cultures**.
3. **Thick smears** decolourize unevenly.
4. **Antibiotic-treated or damaged cells** (penicillin damages walls).
5. **Excessive heat fixation.**
6. Old/precipitated reagents (iodine loses strength).

**Gram-variable organisms:** *Mycobacterium* (weakly Gram-positive/unstained), *Actinomyces*, *Gardnerella vaginalis*, *Clostridium* (old cultures).
**Organisms that do not stain well by Gram:** *Mycobacterium* (waxy wall), *Mycoplasma* (no wall), *Treponema* (too thin), *Chlamydia* and *Rickettsia* (intracellular, small).

**Applications/significance:**
1. **First step** in identification of bacteria.
2. **Rapid presumptive diagnosis** (e.g. Gram-negative diplococci in CSF → *N. meningitidis*; Gram-positive diplococci → *S. pneumoniae*).
3. **Guides initial antibiotic therapy** (Gram-positives generally more sensitive to penicillin; Gram-negatives more resistant).
4. Selects culture media and tests.
5. Reflects **cell wall structure** (taxonomic importance).

### 9.10.4 Acid-fast staining (Ziehl–Neelsen staining) ⭐⭐
- **Developed by:** **Franz Ziehl (1882)** and **Friedrich Neelsen (1883)** (modification of Ehrlich's method, 1882).
- **Principle:** organisms with **high mycolic acid (waxy lipid)** content in their cell walls (*Mycobacterium*, *Nocardia* partially) resist ordinary staining. With **heat and phenol**, **carbol fuchsin** penetrates the waxy wall; once stained, these cells **resist decolourization by acid-alcohol** (they are "**acid-fast**"). Non-acid-fast cells lose the red stain and take the **blue counterstain**.

**Reagents:**
| Reagent | Role |
|---|---|
| **Carbol fuchsin** (basic fuchsin + **phenol**) | **Primary stain**; phenol is a mordant/intensifier (dissolves lipids) |
| **Heat** (steaming) | Helps the dye **penetrate the waxy wall** |
| **Acid-alcohol** (3% HCl in 95% ethanol) or **20–25% H₂SO₄** | **Decolourizer** |
| **Methylene blue** (or malachite green) | **Counterstain** |

**Procedure (hot method):**
1. Prepare smear (e.g. sputum); air-dry; heat-fix.
2. Flood with **carbol fuchsin**; **heat gently until steam rises** (do not boil or let dry) for **5 minutes**, adding more stain as needed.
3. Cool and wash with water.
4. **Decolourize** with **20% H₂SO₄** or **acid-alcohol** until the smear is faintly pink (repeat as needed).
5. Wash with water.
6. Counterstain with **methylene blue** for **1–2 min**; wash; dry.
7. Examine under **oil immersion**.

**Result:**
- **Acid-fast bacilli (AFB):** **bright red/pink**, slender, slightly curved rods (*Mycobacterium tuberculosis*, *M. leprae*), against a blue background.
- **Non-acid-fast** organisms and cells: **blue**.
- Sputum reporting (WHO/IUATLD grading): no AFB in 100 fields = negative; 1–9 AFB/100 fields = scanty; 10–99/100 fields = 1+; 1–10/field = 2+; >10/field = 3+.

**Degree of acid-fastness:**
| Organism | Decolourizer |
|---|---|
| *M. tuberculosis* | 20% H₂SO₄ / 3% acid-alcohol (strongly acid-fast) |
| *M. leprae* | **5% H₂SO₄** (less acid-fast) |
| *Nocardia* | 0.5–1% H₂SO₄ (weakly/partially acid-fast) |
| Bacterial spores | 0.25–0.5% H₂SO₄ |
| *Cryptosporidium*, *Isospora* oocysts | Modified acid-fast (1% H₂SO₄) |

**Other acid-fast methods:**
- **Kinyoun method (cold method):** higher concentration of phenol and fuchsin; **no heating**.
- **Auramine–rhodamine fluorescent staining:** AFB fluoresce yellow-green (screening).

**Applications:** diagnosis of **tuberculosis and leprosy** (sputum, skin slit smears), *Nocardia*, coccidian parasites (*Cryptosporidium*).

### Gram stain vs ZN stain
| Feature | Gram stain | Ziehl–Neelsen stain |
|---|---|---|
| Discoverer | H.C. Gram (1884) | Ziehl and Neelsen (1882–83) |
| Primary stain | Crystal violet | Carbol fuchsin |
| Mordant/intensifier | Gram's iodine | Phenol + heat |
| Decolourizer | Alcohol/acetone | Acid-alcohol or 20% H₂SO₄ |
| Counterstain | Safranin | Methylene blue |
| Positive result | Purple (Gram +ve) | Red (acid-fast) |
| Negative result | Pink (Gram −ve) | Blue (non-acid-fast) |
| Basis | Peptidoglycan/outer membrane | Mycolic acid (waxy wall) |
| Used for | Most bacteria | *Mycobacterium*, *Nocardia* |

### 9.10.5 Special staining techniques ⭐

#### (a) Capsule staining
- **Problem:** capsules are **non-ionic and water-soluble**, so they do not stain easily with ordinary dyes, and heat fixation shrinks/destroys them. **No heat fixation is used.**
- **Methods:**
  1. **Negative staining with India ink / nigrosin** – capsule appears as a **clear halo** around the cell against a dark background (e.g. *Cryptococcus*, *Klebsiella*).
  2. **Anthony's capsule stain:** smear air-dried (not heat-fixed) → **1% crystal violet** for 2 min → wash with **20% copper sulfate** (decolourizer and counterstain). **Result: cells deep purple; capsule pale blue/light violet halo.**
  3. **Hiss's method:** crystal violet/fuchsin with heat, washed with copper sulfate.
  4. **Maneval's method / Leifson's** – combination of negative and positive staining (Congo red + acid fuchsin).
- Examples: *S. pneumoniae*, *K. pneumoniae*, *B. anthracis* (McFadyean's polychrome methylene blue reaction – purple capsule), *C. neoformans*.

#### (b) Endospore staining
- **Problem:** spores have a **tough, impermeable coat** that resists ordinary stains (they appear as **unstained refractile bodies** in Gram stain). **Heat** is needed to drive the dye in; once stained, spores retain it.
- **Schaeffer–Fulton method:**
  1. Heat-fixed smear covered with blotting paper; flood with **5% malachite green**.
  2. **Steam** over a water bath for **5 min** (keep moist).
  3. Wash with water (**water is the decolourizer** – removes malachite green from vegetative cells, but not from spores).
  4. Counterstain with **0.5% safranin** for 30 s–1 min; wash; dry.
  - **Result: endospores green; vegetative cells pink/red.**
- **Dorner's method:** carbol fuchsin with heat, decolourize with acid-alcohol, counterstain with nigrosin → **spores red**, cells colourless on a dark background.
- Examples: *Bacillus subtilis* (central spores), *Clostridium tetani* (terminal, drumstick).

#### (c) Flagella staining
- **Problem:** flagella are **very thin (~20 nm)**, below the resolving power of the light microscope.
- **Principle:** a **mordant (tannic acid, potassium alum)** with the dye forms a **precipitate around the flagella**, increasing their thickness so they become visible.
- **Methods:**
  - **Leifson's method:** tannic acid + basic fuchsin + NaCl (in alcohol) → flagella red.
  - **Gray's method**, **Ryu's method** (crystal violet + tannic acid + alum), silver impregnation (Fontana) method.
- **Precautions:** use **young cultures** (motile, 16–18 h), **very clean slides**, handle gently (flagella break easily), do **not heat fix**.
- **Result:** flagella and cells stained, showing **arrangement** (monotrichous, peritrichous, etc.).

#### (d) Metachromatic (volutin) granule staining
- **Albert's stain** (toluidine blue + malachite green, followed by Albert's iodine): **granules blue-black**, cytoplasm **green**. Used for ***Corynebacterium diphtheriae*** (Babes–Ernst granules).
- **Neisser's stain**: granules blue-black, cytoplasm yellow-brown.
- **Loeffler's methylene blue:** granules red-purple (metachromatic).

#### (e) Nuclear staining
- **Feulgen staining:** mild **HCl hydrolysis** exposes aldehyde groups in deoxyribose → reacts with **Schiff's reagent** → **DNA stains magenta/red**. Specific for DNA; shows the nucleoid.
- **Giemsa stain** after HCl treatment also shows bacterial nucleoids.

#### (f) Other special stains
- **Cell wall stain (Dyar's method)** – cetylpyridinium chloride + Congo red.
- **Lipid (PHB) granules:** **Sudan black B** – granules blue-black, cytoplasm pink (safranin).
- **Spirochaetes:** **Fontana's silver impregnation** (brown-black); dark-field.
- **Fungi:** **lactophenol cotton blue (LPCB)** (see Ch. 14).
- **Blood parasites:** **Giemsa, Leishman, Field's stain** (see Ch. 13).

### Summary table – staining reactions ⭐
| Stain | Primary | Mordant | Decolourizer | Counterstain | Result |
|---|---|---|---|---|---|
| Gram | Crystal violet | Gram's iodine | Alcohol/acetone | Safranin | G+ purple; G− pink |
| Ziehl–Neelsen | Carbol fuchsin (heat) | Phenol | Acid-alcohol / 20% H₂SO₄ | Methylene blue | AFB red; others blue |
| Schaeffer–Fulton (spore) | Malachite green (heat) | Heat | Water | Safranin | Spores green; cells red |
| Anthony's (capsule) | Crystal violet | – | 20% CuSO₄ | (CuSO₄) | Cells purple; capsule pale blue |
| Negative | Nigrosin/India ink | – | – | – | Clear cells, dark background |
| Albert's | Toluidine blue + malachite green | Albert's iodine | – | – | Granules blue-black; cell green |
| Leifson's flagella | Basic fuchsin | Tannic acid | – | – | Flagella red |

---

## 9.11 Aseptic Techniques in Microbiology ⭐⭐

### Definitions
| Term | Meaning |
|---|---|
| **Asepsis** | Absence of pathogenic (or any) microorganisms; state of being free from contamination. |
| **Aseptic technique** | A set of **procedures used to prevent contamination** of cultures, sterile media and equipment **by unwanted microorganisms**, and to **prevent infection** of the worker and environment by the cultures being handled. |
| **Contamination** | Unwanted introduction of microbes into a culture, medium or sample. |

### Purposes of aseptic technique
1. **Maintain pure cultures** (prevent contamination by environmental microbes).
2. **Prevent contamination of sterile media**, samples and reagents.
3. **Protect the laboratory worker** and others from infection (biosafety).
4. **Prevent release** of microorganisms into the environment.
5. Ensure **reliable, reproducible results**.

### Sources of contamination
Air (dust, droplets), the worker's hands/breath/hair/clothing, non-sterile equipment, work surfaces, water, and other cultures.

### Rules / procedures of aseptic technique ⭐
**A. Work area and personal hygiene**
1. **Wash hands** with soap before and after work; wear a **lab coat**, **gloves** and, if needed, mask and goggles; tie back long hair.
2. **Disinfect the work bench** with **70% ethanol**, 1% Lysol/phenolic or hypochlorite **before and after** work.
3. **No eating, drinking, smoking, applying cosmetics** in the lab; **no mouth pipetting** (use pipette bulbs/pumps).
4. Keep doors and windows closed to reduce air currents; minimize talking over open cultures.
5. Work near a **Bunsen burner flame** (the updraft creates a sterile zone ~15–20 cm around it) or inside a **laminar air flow (LAF) cabinet / biological safety cabinet (BSC)** with **HEPA filters** and UV light.

**B. Sterilization of tools and materials**
6. **Sterilize** all media, glassware and instruments before use (autoclave, hot air oven).
7. **Flame the inoculating loop/needle** until **red hot** before and after each use (incinerate from base to tip to avoid spattering); **cool** before touching the culture (or touch sterile agar).
8. **Flame the mouths of tubes and flasks** after removing and before replacing caps/cotton plugs (kills microbes at the mouth and creates outward convection currents).
9. Use sterile pipettes, spreaders (dip in alcohol and flame).

**C. Handling cultures**
10. **Hold caps/cotton plugs** in the little finger of the hand holding the loop – **never place them on the bench**.
11. Hold tubes at an **angle (about 45°)** to reduce entry of airborne particles.
12. **Open Petri plates minimally** – lift the lid only partly (like a clam shell); keep it over the plate.
13. **Incubate plates inverted** (prevents condensation dripping onto colonies and contamination).
14. **Label** all cultures properly (name, date, organism, medium).

**D. Disposal and accidents**
15. Discard contaminated materials in **designated containers**: used pipettes/slides into **disinfectant (e.g. 5% phenol, 1% hypochlorite)**; cultures **autoclaved before disposal or washing**.
16. **Spills:** cover with disinfectant-soaked paper towels for 10–20 min, then clean; report accidents.
17. **Sharps** in puncture-proof containers.

```
Diagram/Flowchart: Aseptic transfer from broth to broth
Wash hands, disinfect bench → light burner → flame loop red-hot → cool →
remove cap (hold in little finger) → flame tube mouth → take loopful → flame
mouth → replace cap → open recipient tube, flame mouth → inoculate → flame mouth →
replace cap → flame loop → label → incubate
```

### Laminar air flow cabinet and biosafety cabinets (📘)
- **Laminar air flow (LAF) hood:** HEPA-filtered air flows in a uniform direction (horizontal or vertical) over the work surface, protecting the **product** from contamination (not the worker) – used for media preparation, plating.
- **Biological safety cabinets (BSC):**
  - **Class I:** protects worker and environment, not product.
  - **Class II** (most common in microbiology labs): protects **worker, product and environment** – vertical laminar flow + inward airflow + HEPA-filtered exhaust.
  - **Class III:** totally enclosed, gas-tight glove box – for the most dangerous pathogens (BSL-4).
- **HEPA filter:** High-Efficiency Particulate Air filter – removes **≥99.97% of particles of 0.3 µm**.
- **Biosafety levels (BSL-1 to BSL-4)** describe lab practices and containment according to the risk of organisms (BSL-1: *B. subtilis*; BSL-2: *S. aureus*, *Salmonella*; BSL-3: *M. tuberculosis*; BSL-4: Ebola virus).

---

## 9.12 Revision Summary
- Magnification = objective × eyepiece; resolution d = 0.5λ/NA; light microscope limit ~0.2 µm; oil (n = 1.515) increases NA.
- Bright-field: stained cells; stereo: 3D, low magnification, colonies; dark-field: bright objects on dark background, *Treponema*; phase-contrast: living unstained internal structures (Zernike); fluorescence: fluorochromes, auramine (TB), FITC (immunofluorescence); electron: TEM (internal, thin sections) and SEM (surface, 3D), resolution ~0.2 nm.
- Dyes: chromophore + auxochrome; basic (crystal violet, methylene blue, safranin) stain bacteria; acidic (nigrosin, India ink, eosin) for negative staining; mordant, decolourizer, counterstain.
- Stains: simple, negative, Gram (CV–iodine–alcohol–safranin), ZN (carbol fuchsin–heat–acid alcohol–methylene blue), capsule (Anthony's, India ink), spore (Schaeffer–Fulton: malachite green–water–safranin), flagella (Leifson), granules (Albert's).
- Aseptic technique: hand hygiene, disinfect bench, flame loops and tube mouths, work near flame/BSC, incubate plates inverted, proper disposal.

---

# Exam Preparation – Chapter 9

### A. Long-answer questions
1. Describe the principle, parts and uses of a compound light microscope. Define resolving power and numerical aperture.
2. Describe the principles and applications of dark-field, phase-contrast and fluorescence microscopy.
3. Describe the electron microscope. Differentiate between TEM and SEM, and between light and electron microscopes.
4. What are dyes? Classify stains and describe the different staining methods used in microbiology.
5. Describe the principle, procedure and mechanism of Gram staining. Mention the factors affecting it.
6. Describe acid-fast staining with its principle and application.
7. What is aseptic technique? Describe the procedures followed in a microbiology laboratory.

#### Model answer – Q5 (Gram staining)
**Introduction:** Gram staining is a differential stain developed by Hans Christian Gram in 1884. It divides bacteria into Gram-positive and Gram-negative groups based on cell wall structure.
**Principle:** crystal violet stains all cells; iodine forms a CV–I complex; alcohol decolourizes Gram-negative cells (dissolves lipid outer membrane; thin peptidoglycan cannot retain the complex) but not Gram-positive cells (thick peptidoglycan dehydrated, pores shrink, complex trapped); safranin stains decolourized cells pink.
**Reagents and roles:** table of crystal violet, iodine, alcohol, safranin.
**Procedure:** smear → heat fix → CV 1 min → iodine 1 min → alcohol 10–30 s → safranin 1 min → oil immersion. [Flowchart]
**Results:** Gram +ve purple (*S. aureus*), Gram −ve pink (*E. coli*).
**Factors affecting:** decolourization time, age of culture, smear thickness, antibiotic damage, reagent quality.
**Significance:** first step in identification, rapid diagnosis, guides therapy, taxonomic importance.
**Conclusion:** Gram staining remains the most important and widely used staining technique in microbiology.

### B. Short-answer questions
1. Resolving power and Abbe's equation. 2. Oil immersion lens. 3. Stereo microscope. 4. Dark-field microscopy. 5. Phase-contrast microscopy. 6. Fluorescence microscopy and fluorochromes. 7. TEM specimen preparation. 8. SEM. 9. Basic and acidic dyes. 10. Mordant. 11. Negative staining. 12. Endospore staining. 13. Capsule staining. 14. Flagella staining. 15. Albert's staining. 16. Heat fixation. 17. Laminar air flow and biosafety cabinets.

### C. Very short-answer questions (with answers)
1. Who developed Gram stain? – **Hans Christian Gram, 1884.**
2. Mordant in Gram stain? – **Gram's iodine.**
3. Counterstain in ZN stain? – **Methylene blue.**
4. Refractive index of immersion oil? – **1.515.**
5. Resolution limit of light microscope? – **~0.2 µm.**
6. Who invented phase-contrast microscope? – **Frits Zernike.**
7. Who built the first electron microscope? – **Ernst Ruska and Max Knoll (1931).**
8. Microscope for *Treponema pallidum*? – **Dark-field.**
9. Fluorochrome for *M. tuberculosis*? – **Auramine O.**
10. Spore stain primary dye? – **Malachite green.**
11. Example of acidic dye? – **Nigrosin / eosin / India ink.**
12. HEPA filters remove particles of? – **0.3 µm (≥99.97%).**
13. Metal used to coat SEM specimens? – **Gold (or gold–palladium).**
14. Decolourizer in spore stain? – **Water.**

### D. Definitions
Magnification, resolution, numerical aperture, refractive index, working distance, parfocal, empty magnification, fluorescence, dye, chromophore, auxochrome, mordant, decolourizer, counterstain, metachromasia, fixation, differential stain, asepsis, aseptic technique, contamination.

### E. Differentiate between
1. Light and electron microscope (table 9.8).
2. TEM and SEM.
3. Bright-field and dark-field microscopy:

| Bright-field | Dark-field |
|---|---|
| Ordinary condenser | Dark-field condenser with opaque central stop |
| Direct light enters objective | Only scattered light enters objective |
| Dark object on bright background | Bright object on dark background |
| Usually stained, dead cells | Living, unstained cells |
| General morphology | Spirochaetes, motility |

4. Phase-contrast and fluorescence microscopy.
5. Compound and stereo microscope.
6. Basic and acidic dyes:

| Basic dye | Acidic dye |
|---|---|
| Chromophore is positive (cation) | Chromophore is negative (anion) |
| Binds negatively charged cell components | Repelled by negatively charged cells |
| Stains the cells | Stains the background |
| Crystal violet, methylene blue, safranin | Nigrosin, eosin, India ink, Congo red |
| Simple, Gram, spore stains | Negative staining |

7. Simple and differential staining.
8. Gram stain and ZN stain.
9. Positive and negative staining.

### F. Diagram-based questions
1. Compound microscope. 2. Light path in dark-field. 3. Phase-contrast microscope. 4. Fluorescence microscope. 5. TEM. 6. Oil immersion principle. 7. Flowchart of Gram staining. 8. Spore stain and capsule stain appearances.

### G. MCQs
1. Resolution improves when: (a) wavelength increases (b) NA decreases (c) wavelength decreases (d) magnification increases only
   **Answer: (c).**
2. Living spirochaetes are best seen with: (a) bright-field (b) dark-field (c) TEM (d) SEM
   **Answer: (b).**
3. The phase plate is located in the: (a) condenser (b) objective (c) eyepiece (d) stage
   **Answer: (b).**
4. Which microscope gives 3D surface images? (a) TEM (b) SEM (c) phase contrast (d) dark field
   **Answer: (b).**
5. Gram-negative bacteria appear: (a) purple (b) pink/red (c) green (d) blue
   **Answer: (b).**
6. The decolourizer in Gram staining is: (a) iodine (b) alcohol (c) safranin (d) water
   **Answer: (b).**
7. In negative staining, heat fixation is: (a) essential (b) not done (c) done twice (d) replaced by acid
   **Answer: (b).**
8. Acid-fastness is due to: (a) teichoic acid (b) LPS (c) mycolic acid (d) peptidoglycan
   **Answer: (c).**
9. In Schaeffer–Fulton staining, vegetative cells appear: (a) green (b) red (c) blue (d) colourless
   **Answer: (b).**
10. Which is a basic dye? (a) Nigrosin (b) Eosin (c) Crystal violet (d) Congo red
   **Answer: (c).**
11. Mordant used in flagella staining: (a) iodine (b) tannic acid (c) phenol (d) copper sulfate
   **Answer: (b).**
12. Biological safety cabinet protecting worker, product and environment: (a) Class I (b) Class II (c) laminar flow hood (d) fume hood
   **Answer: (b).**

### H. Commonly confused concepts
- **Magnification ≠ resolution** – bigger is not always clearer.
- Dark-field: object **bright**; bright-field: object **dark**.
- Acidic dyes stain the **background** (negative stain), not acidic structures in bacteria.
- In spore staining, **water** is the decolourizer.
- **Laminar flow hood** protects the product; **BSC Class II** protects worker + product + environment.
- TEM = **inside**; SEM = **surface**.

### I. Terms to memorize
NA, Abbe's equation, immersion oil, condenser, iris diaphragm, annular diaphragm, phase plate, dichroic mirror, exciter and barrier filters, fluorochrome, FITC, auramine, ultramicrotome, uranyl acetate, osmium tetroxide, negative staining (EM), shadow casting, freeze-fracture, chromophore, auxochrome, mordant, CV–I complex, carbol fuchsin, acid-alcohol, AFB, malachite green, nigrosin, Anthony's stain, Leifson's stain, Albert's stain, Feulgen stain, HEPA, BSC, BSL.
