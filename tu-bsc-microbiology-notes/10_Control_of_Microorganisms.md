# Chapter 10: Techniques in Control of Microorganisms

> **Syllabus (✅ official, 12 hrs):** Principles, procedures and applications of disinfection and sterilization – temperature, irradiation, ultrasonication, filtration, chemicals, antibiotics and chemotherapeutic agents.
> 📘 Reference: Prescott's Microbiology, Ch. "Control of Microorganisms in the Environment" and "Antimicrobial Chemotherapy"; Pelczar, Ch. "Control of Microorganisms: Physical Agents", "Chemical Agents" and "Antibiotics and Other Chemotherapeutic Agents"; Tortora, Ch. 7 and Ch. 20; Ananthanarayan & Paniker, Ch. "Sterilisation and Disinfection".

---

## 10.1 Introduction and Definitions ⭐⭐

**Control of microorganisms** means **killing, removing or inhibiting the growth** of microorganisms, to prevent **infection, contamination, food spoilage and deterioration** of materials.

| Term | Definition | Example |
|---|---|---|
| **Sterilization** | The process of **killing or removing all forms of microbial life, including bacterial endospores** (and viruses), from an object or medium. It is **absolute** – an object is either sterile or not. | Autoclaving, hot air oven, ethylene oxide, gamma radiation, filtration |
| **Disinfection** | Destruction or removal of **pathogenic microorganisms (vegetative forms)** from **inanimate (non-living) objects**; does **not necessarily kill spores**. | Phenol on floors, hypochlorite on benches |
| **Disinfectant** | A chemical agent used for disinfection of **inanimate objects** (usually too toxic for living tissue). | Phenol, Lysol, formaldehyde, bleach |
| **Antisepsis** | Destruction or inhibition of microorganisms on **living tissues (skin, mucous membranes, wounds)**. | Swabbing skin with 70% alcohol before injection |
| **Antiseptic** | A chemical agent safe enough to apply to **living tissue**. | Povidone-iodine, chlorhexidine, 70% alcohol, Dettol |
| **Sanitization** | Reduction of microbial numbers to **safe public health levels** (usually on food-handling equipment, utensils). | Washing dishes in restaurants with hot water and detergent |
| **Degerming** | **Mechanical removal** of microbes from a limited area. | Hand washing with soap; alcohol swab |
| **Decontamination** | Making an object **safe to handle** by removing/inactivating microorganisms. | Autoclaving used cultures before disposal |
| **Asepsis** | Absence of significant contamination; aseptic techniques prevent contamination. | Surgery, microbiology lab work |
| **-cide / -cidal** (Latin *caedere* = to kill) | Agent that **kills**: **bactericide, fungicide, virucide, sporicide, germicide** (kills pathogens). | Phenol (bactericidal) |
| **-stat / -static** (Greek *statikos* = stopping) | Agent that **inhibits growth** without killing; growth resumes when it is removed: **bacteriostatic, fungistatic**. | Refrigeration; sulfonamides, tetracycline |
| **Preservation** | Delaying spoilage of food or other products. | Salting, pickling, canning |
| **Pasteurization** | Mild heating to kill **pathogens and reduce spoilage organisms** in milk/beverages (not sterilization). | 63 °C for 30 min (LTH) |

### Bactericidal vs Bacteriostatic
| Bactericidal | Bacteriostatic |
|---|---|
| **Kills** bacteria | **Inhibits growth/multiplication** |
| Irreversible | Reversible – growth resumes when agent is removed |
| Viable count **decreases** | Viable count stays **constant** |
| Penicillin, aminoglycosides, phenol, heat | Tetracycline, chloramphenicol, sulfonamides, refrigeration |

### Disinfectant vs Antiseptic
| Disinfectant | Antiseptic |
|---|---|
| Used on **non-living** objects | Used on **living** tissues |
| Usually more toxic/stronger | Less toxic, safe for skin |
| Phenol (5%), formaldehyde, bleach, glutaraldehyde | 70% alcohol, povidone-iodine, chlorhexidine, H₂O₂ (3%) |
- Some chemicals are both, at different concentrations (e.g. alcohols, iodine, phenolics).

### Sterilization vs Disinfection
| Sterilization | Disinfection |
|---|---|
| Kills **all** microbes **including spores** | Kills **pathogenic vegetative** forms; spores may survive |
| Absolute | Relative (reduces numbers) |
| Autoclave, hot air oven, radiation, ethylene oxide, filtration | Chemicals (phenol, hypochlorite), boiling, UV |
| Surgical instruments, media, injectables | Floors, benches, utensils |

---

## 10.2 Principles of Microbial Death (📘 important for understanding)

### Microbial death
- A microbe is **dead** when it has **permanently lost the ability to reproduce** (it cannot form a colony even under ideal conditions).

### Death curve (pattern of microbial death)
- When a microbial population is exposed to a lethal agent, cells **do not all die at once**; they die at a **constant rate** (a constant fraction dies per unit time) → **exponential (logarithmic) death**.
- A plot of **log number of survivors vs time** gives a **straight line** (first-order kinetics).
- Example: if 90% die each minute: 10⁶ → 10⁵ → 10⁴ → 10³ …

```
Diagram: Microbial death curve
log survivors │ 10⁶ ●
              │ 10⁵    ●         slope gives the death rate
              │ 10⁴       ●      D-value = time for 1 log (90%) reduction
              │ 10³          ●
              │ 10²             ●
              │________________________ Time (min)
```

### Measures of killing efficiency
| Term | Definition |
|---|---|
| **D-value (decimal reduction time)** | Time (minutes) required at a given temperature to **kill 90% of the population** (reduce it by one log₁₀ cycle). E.g. *C. botulinum* spores D₁₂₁ ≈ 0.2 min. |
| **Z-value** | The **increase in temperature (°C)** needed to **reduce the D-value to one-tenth (by 90%)**. E.g. z ≈ 10 °C for *C. botulinum* spores. |
| **F-value** | The **time (min) at a specific temperature (usually 121.1 °C)** needed to kill a given population of microorganisms or spores. Used in canning (**12-D concept**: heat process sufficient to reduce *C. botulinum* spores by 12 log cycles, F₀ ≈ 2.5–3 min). |
| **Thermal death point (TDP)** | **Lowest temperature** at which **all** microbes in a liquid suspension are killed in **10 minutes**. |
| **Thermal death time (TDT)** | **Shortest time** needed to kill **all** microbes in a suspension at a **specific temperature**. |

### Factors influencing the effectiveness of antimicrobial agents ⭐
1. **Number of microorganisms (microbial load):** larger populations take longer to kill.
2. **Type of microorganism:** resistance order (most resistant first) – **prions > bacterial endospores > mycobacteria > protozoan cysts > non-enveloped (naked) viruses > fungi (spores) > vegetative Gram-negative bacteria > vegetative Gram-positive bacteria > enveloped viruses** (approximate).
3. **Physiological state:** **actively growing (log-phase)** cells are more sensitive than old/stationary cells and spores.
4. **Concentration (intensity) of the agent:** usually higher concentration = faster killing (exception: **70% alcohol is more effective than 100%**).
5. **Time of exposure (contact time):** longer exposure kills more.
6. **Temperature:** higher temperature usually increases the effectiveness of chemicals.
7. **pH** of the medium.
8. **Presence of organic matter** (blood, pus, faeces, serum) – **protects microbes** and **inactivates** many disinfectants (especially hypochlorite, QACs).
9. **Biofilms** – protect microbes.
10. **Nature of the material** being treated (porous, heat-sensitive).

### Modes of action of antimicrobial agents (targets) ⭐
1. **Damage to the cell wall** (lysozyme, penicillin).
2. **Damage to the cell membrane** (alcohols, phenolics, detergents/QACs, polymyxin) → leakage of cell contents.
3. **Denaturation/coagulation of proteins and enzymes** (heat, alcohols, acids, aldehydes, heavy metals).
4. **Oxidation** of cell components (halogens, H₂O₂, ozone).
5. **Damage to nucleic acids** (radiation, alkylating agents, ethylene oxide).
6. **Inhibition of metabolism** (antimetabolites like sulfonamides).

---

## 10.3 Physical Methods of Control

```
Physical methods
├── Heat
│   ├── Dry heat: flaming, incineration, hot air oven
│   └── Moist heat: below 100 °C (pasteurization, inspissation, vaccine bath),
│                   at 100 °C (boiling, tyndallization, steaming),
│                   above 100 °C (autoclave)
├── Low temperature: refrigeration, freezing (static)
├── Radiation: non-ionizing (UV), ionizing (gamma, X-rays, electron beams)
├── Filtration: membrane, HEPA, depth filters
├── Ultrasonication (sonic vibrations)
├── Desiccation (drying), lyophilization
└── Osmotic pressure (salt, sugar)
```

### 10.3.1 Heat (Temperature) ⭐⭐
Heat is the **most widely used, cheapest and most reliable** method of sterilization.

#### Moist heat vs dry heat
| Moist heat | Dry heat |
|---|---|
| Kills by **coagulation and denaturation of proteins** (and enzymes) | Kills by **oxidation** of cell components, **dehydration** and protein denaturation |
| **More effective** – water conducts heat better; steam releases **latent heat** on condensation and penetrates well | Less effective – needs **higher temperature and longer time** |
| Autoclave: **121 °C for 15 min** | Hot air oven: **160 °C for 2 h** or 170 °C for 1 h or 180 °C for 30 min |
| Not for oils, powders, moisture-sensitive materials | Suitable for **glassware, oils, powders, metal instruments** |
| Can corrode/blunt sharp instruments | Does not corrode sharp instruments |

**Why is moist heat more effective?** (1) Proteins coagulate much more easily in the presence of water (egg white example); (2) steam has high **latent heat** (2,260 J/g) released when it condenses on cooler objects; (3) steam **penetrates** porous materials; (4) condensation creates a **vacuum** that draws in more steam.

#### A. Dry heat methods

**1. Red heat / flaming**
- **Inoculating loops, needles, forceps tips** held in a **Bunsen flame until red hot**.
- **Flaming** – passing glass slides, mouths of tubes/flasks, scalpels through the flame (not sterilizing; reduces contamination).

**2. Incineration**
- **Burning to ashes** at high temperature (800–1,200 °C) in an **incinerator**.
- For **hospital waste**: contaminated dressings, bedding, pathological material, animal carcasses, plastics (single-use).
- Destroys all microorganisms including prions; but causes **air pollution** (dioxins) if not controlled.

**3. Hot air oven** ⭐
- **Principle:** sterilization by **dry heat (hot air)**, transmitted by **conduction**; kills by **oxidation** and protein denaturation. A fan ensures uniform circulation.
- **Holding time and temperature:** **160 °C for 2 hours** (standard), 170 °C for 1 h, 180 °C for 30 min.
- **Construction:** double-walled metal chamber with insulation, heating elements, **thermostat**, **fan**, thermometer, perforated shelves.
- **Uses:** **glassware** (Petri dishes, pipettes, test tubes, flasks), **metal instruments** (forceps, scissors, scalpels), **powders** (talc, sulfonamide powder), **oils, greases, petroleum jelly (Vaseline), paraffin**, glycerol, swabs.
- **Precautions:** glassware must be **dry**; do not overload (allow air circulation); allow to **cool before opening** (to avoid cracking glass and contamination); cotton plugs and paper may char above 180 °C; **not for rubber, plastics, culture media or liquids**.
- **Sterilization control (biological indicator):** spores of ***Bacillus atrophaeus*** (formerly *B. subtilis* var. *niger*); chemical indicators (Browne's tubes – green spot); thermocouples.

#### B. Moist heat methods

**(i) Below 100 °C**

**1. Pasteurization** ⭐
- Developed by Louis Pasteur (for wine). **Not sterilization** – kills **pathogens** (e.g. *Mycobacterium bovis/tuberculosis*, *Brucella*, *Salmonella*, *Coxiella burnetii* – the most heat-resistant non-spore pathogen in milk) and **reduces spoilage organisms**, extending shelf life. Thermoduric organisms and spores survive.
- **Methods:**
  - **Holder (LTH – low temperature holding / batch) method:** **63 °C (62.8 °C) for 30 minutes**.
  - **Flash / HTST (high temperature short time) method:** **72 °C (71.7 °C) for 15 seconds**, followed by rapid cooling to <10 °C.
  - **UHT (ultra-high temperature) treatment:** **135–150 °C for 1–5 seconds** (often 140 °C for 2–4 s) – almost sterile ("long-life" milk; stored without refrigeration in aseptic packs).
- **Efficiency tests:** **phosphatase test** (alkaline phosphatase is destroyed by proper pasteurization – a positive test means inadequate heating) and **methylene blue reduction test**.
- **Uses:** milk, fruit juices, beer, wine, egg products.

**2. Inspissation**
- Heating at **80–85 °C for 30 min on 3 successive days** in an **inspissator**. Coagulates (solidifies) protein media without destroying them; also sterilizes by the tyndallization principle.
- Used for **egg- and serum-containing media**: **Löwenstein–Jensen (LJ) medium**, **Loeffler's serum slope**.

**3. Vaccine bath**
- Bacterial vaccines heated at **60 °C for 1 hour** in a water bath to kill vegetative bacteria.

**4. Serum bath**
- Serum heated at **56 °C for 1 h on several successive days** (inactivates complement and kills contaminants).

**(ii) At 100 °C**

**5. Boiling**
- **Boiling water (100 °C) for 10–30 minutes** kills **vegetative bacteria, fungi, most viruses** (including HIV) but **not all spores** (some spores survive hours of boiling) – so it is **disinfection, not sterilization**.
- Adding 2% sodium bicarbonate increases efficiency.
- Uses: drinking water, syringes and utensils (in emergencies), feeding bottles.
- Note: at high altitudes (e.g. Kathmandu ~1,400 m; Everest base camp ~5,300 m) water boils below 100 °C, so boiling is less effective – boil longer.

**6. Steaming at 100 °C (free steam) – Koch's or Arnold's steamer**
- Free steam for 90 min sterilizes media that cannot withstand autoclaving.

**7. Tyndallization (intermittent / fractional sterilization)** ⭐
- Introduced by **John Tyndall**.
- **Procedure:** expose the material to **steam at 100 °C for 20–30 minutes on three consecutive days**, with **incubation at 37 °C (or room temperature) in between**.
- **Principle:** the first heating kills **vegetative cells**; during incubation, surviving **spores germinate** into vegetative cells (which are heat-sensitive); these are killed by the next heating. Repeating 3 times kills all spores.
- **Uses:** sterilization of **heat-sensitive media containing sugars, gelatin, eggs or serum** that would be damaged by autoclaving.
- **Limitation:** spores of **anaerobes and thermophiles** may not germinate under the conditions → not completely reliable.

**(iii) Above 100 °C – Autoclave (steam under pressure)** ⭐⭐⭐

**Principle:**
- Water boils at 100 °C at normal atmospheric pressure. **When pressure is increased, the boiling point of water increases**, so steam reaches temperatures above 100 °C.
- At **15 lb/in² (psi) above atmospheric pressure (≈ 1.05 kg/cm², ~103 kPa)**, steam reaches **121 °C**.
- **Saturated steam** at this temperature kills all microorganisms, **including the most heat-resistant spores**, in **15–20 minutes** by **coagulating and denaturing proteins**. Steam condensing on cooler objects releases latent heat and penetrates materials.
- **It is the temperature, not the pressure, that kills.** Pressure is only a means of raising the temperature.

**Standard conditions:**
| Pressure (above atmospheric) | Temperature | Time |
|---|---|---|
| **15 psi (lb/in²)** | **121 °C** | **15–20 min** (standard) |
| 10 psi | 115 °C | 30–35 min (for sugar media) |
| 20 psi | 126 °C | 10 min |
| 30 psi | 134 °C | 3 min (flash/high-speed sterilizers for instruments) |

**Construction (laboratory vertical/horizontal autoclave):**
| Part | Function |
|---|---|
| **Chamber** (stainless steel, double-walled cylinder) | Holds water at the bottom and the materials on a perforated tray/basket |
| **Lid** with screw clamps and **rubber gasket** | Airtight sealing |
| **Pressure gauge** | Shows pressure inside |
| **Safety valve** | Releases excess pressure (prevents explosion) |
| **Discharge tap / air outlet (steam release valve)** | Removes air from the chamber and releases steam |
| **Heating element** (electric) | Heats water to produce steam |
| **Thermometer** (in modern autoclaves, digital control) | Shows temperature |
| Water level indicator | – |

```
Diagram: Laboratory autoclave
           Pressure gauge   Safety valve   Discharge tap
                 (◔)            ┴              ┬
        ┌─────────┴──────────────┴──────────────┴──┐ ← Lid with screw clamps & gasket
        │                                           │
        │   [ perforated tray with materials ]      │ ← Chamber (stainless steel)
        │                                           │
        │~~~~~~~~~~~~~~~~ water ~~~~~~~~~~~~~~~~~~~~│
        │════════ heating element ══════════════════│
        └───────────────────────────────────────────┘
Labels: lid, screw clamps, gasket, pressure gauge, safety valve, discharge
tap, chamber, perforated tray, water, heating element.
```

**Procedure:**
1. Put sufficient **water** in the bottom of the chamber.
2. Load the materials (loosely, allowing steam to circulate; caps loosened; cotton plugs covered with paper/foil).
3. Close the lid tightly, with the **discharge tap open**.
4. Switch on heating; when water boils, steam drives **air out** through the discharge tap.
5. **Remove all air:** when a **continuous jet of steam** comes out (air fully expelled), **close the discharge tap**.
   - **Why remove air?** Air–steam mixtures have a **lower temperature** than pure steam at the same pressure; trapped air prevents steam penetration → sterilization fails.
6. Allow pressure to rise to **15 psi** (121 °C); start timing; maintain for **15–20 minutes** (the **holding time**).
7. Switch off; let the autoclave **cool until the pressure gauge reads zero**.
8. Open the discharge tap slowly, then open the lid; remove materials.
   - Opening too early causes **boiling over** of liquids (sudden pressure drop) and burns.

**Uses:**
- **Culture media** (nutrient agar, broth, MacConkey agar), water, saline, solutions.
- **Surgical dressings, gowns, linen, gloves**, rubber and some plastic items.
- **Instruments** and glassware.
- **Decontamination of used cultures and infectious waste** before disposal.
- Not suitable for oils, powders, heat-labile substances (vitamins, antibiotics, serum).

**Sterilization controls (monitoring autoclave efficiency):**
1. **Biological indicator:** spores of ***Geobacillus stearothermophilus*** (formerly *Bacillus stearothermophilus*) – very heat-resistant thermophile. After autoclaving, the spore strip/ampoule is incubated at **55–60 °C**; **no growth = sterilization successful**.
2. **Chemical indicators:** **Browne's tubes** (red → green), **autoclave tape (Bowie–Dick tape)** – diagonal stripes turn **black** when exposed to steam; chemical integrators.
3. **Physical:** thermocouple, pressure gauge, temperature recorders.

**Types of autoclaves (📘):** simple (pressure cooker type), vertical laboratory autoclave, horizontal, **steam-jacketed with vacuum (pre-vacuum) autoclaves** for hospitals, flash autoclaves.

**Advantages:** most reliable and effective; kills spores; rapid; non-toxic; inexpensive; good penetration. **Disadvantages:** not for heat-sensitive or moisture-sensitive materials (plastics may melt, oils/powders not penetrated); sharp instruments may blunt/corrode.

### Comparison: Autoclave vs Hot air oven ⭐
| Feature | Autoclave | Hot air oven |
|---|---|---|
| Type of heat | **Moist heat (steam under pressure)** | **Dry heat** |
| Temperature / time | **121 °C, 15 min (15 psi)** | **160 °C, 2 h** |
| Mechanism | Coagulation/denaturation of proteins | Oxidation, protein denaturation |
| Penetration | High | Low |
| Materials | Media, solutions, dressings, rubber, gloves, infectious waste | Glassware, metal instruments, oils, powders |
| Not suitable for | Oils, powders | Media, liquids, rubber, plastics |
| Biological indicator | *Geobacillus stearothermophilus* | *Bacillus atrophaeus* |

### 10.3.2 Low temperature (cold)
- **Refrigeration (0–7 °C, usually 4 °C)** and **freezing (−20 °C, −70 °C)** are **bacteriostatic** – they slow or stop growth but **do not reliably kill** microorganisms.
- Slow freezing forms ice crystals that damage some cells; rapid freezing with cryoprotectants preserves cultures.
- **Uses:** food preservation, storage of cultures, vaccines, sera, blood.
- **Psychrotrophs** (*Listeria*, *Pseudomonas*, *Yersinia*) can grow slowly in refrigerators.

### 10.3.3 Desiccation and osmotic pressure
- **Desiccation (drying):** absence of water stops metabolism (static); microbes may remain viable (*M. tuberculosis* survives months in dried sputum; spores for years). Used in dried foods; **lyophilization** preserves cultures.
- **Osmotic pressure:** high concentration of **salt or sugar** causes **plasmolysis** → growth inhibited (salted meat/fish, jams, jellies, honey, pickles). Fungi tolerate high osmotic pressure better than bacteria.

### 10.3.4 Radiation ⭐⭐
Radiation is energy transmitted through space. Its effect depends on **wavelength, intensity and duration**.

#### A. Non-ionizing radiation – Ultraviolet (UV) light
- **Wavelength:** 100–400 nm; the **most germicidal range is 260–265 nm** (the absorption maximum of DNA). UV lamps (low-pressure mercury vapour lamps) emit mainly **254 nm**.
- **Mechanism:** UV is absorbed by **DNA**, causing **thymine dimers** (covalent bonds between adjacent pyrimidines on the same strand) → **blocks DNA replication and transcription** → mutation or death. Also forms some ROS.
- **Characteristics:**
  - **Poor penetrating power** – does **not penetrate** glass, paper, plastic, dirt, thick liquids or opaque materials; acts only on **exposed surfaces** and air.
  - **Photoreactivation:** cells exposed to visible light after UV may **repair** thymine dimers using the enzyme **photolyase**.
  - Harmful to human skin and eyes (burns, conjunctivitis, skin cancer) – never look directly at UV lamps.
- **Uses:**
  1. **Disinfection of air** and surfaces in **operation theatres, hospital wards, laboratories, biosafety cabinets/inoculation hoods**.
  2. **Drinking water** treatment (thin layers) and wastewater disinfection.
  3. Surfaces in food and pharmaceutical industries.
  4. **Sunlight** (natural UV + heat + drying) has a sterilizing/disinfecting effect – e.g. **SODIS** (solar water disinfection in PET bottles).
  5. Induction of mutations in research.

#### B. Ionizing radiation
- **Types:** **gamma rays** (from **cobalt-60** or caesium-137), **X-rays**, **high-energy electron beams** (from accelerators).
- **Wavelength:** very short (<1 nm); **high energy and high penetrating power**.
- **Mechanism:** ionizes water and other molecules, producing **highly reactive free radicals (hydroxyl radicals, OH•)** that break **DNA strands** (single- and double-strand breaks) and damage proteins and lipids.
- **"Cold sterilization":** does not raise the temperature significantly → suitable for **heat-sensitive materials**.
- **Uses:**
  1. Sterilization of **pre-packed disposable medical items**: **plastic syringes, catheters, IV sets, surgical gloves, sutures, Petri dishes**.
  2. Sterilization of **pharmaceuticals**, tissue grafts, bone grafts.
  3. **Food irradiation** (spices, meat, poultry – to kill *Salmonella*, insects; delay sprouting of potatoes/onions). Irradiated foods carry the **Radura symbol**.
- **Resistant organism:** *Deinococcus radiodurans*. Biological indicator: spores of ***Bacillus pumilus***.
- **Disadvantages:** expensive facilities; safety hazards; may affect some materials (plastics become brittle).

#### UV vs Ionizing radiation ⭐
| Feature | UV radiation | Ionizing radiation |
|---|---|---|
| Wavelength | 100–400 nm (germicidal 260 nm) | <1 nm (gamma, X-rays) |
| Energy | Lower | Very high |
| Penetration | **Very poor** (surfaces only) | **High** (penetrates packages) |
| Mechanism | **Thymine dimers** | **Free radicals → DNA breaks** |
| Type of control | Disinfection (surfaces, air) | **Sterilization** ("cold sterilization") |
| Source | Mercury vapour lamp | Cobalt-60, electron beam, X-ray machine |
| Uses | OT, labs, BSC, water | Disposable plastics, sutures, food |
| Cost | Cheap | Expensive |

### 10.3.5 Ultrasonication (sonication) ⭐
- **Principle:** **high-frequency sound waves (ultrasonic, >20 kHz; often 20–40 kHz)** passed through a liquid produce rapid pressure changes that form and collapse tiny bubbles – **cavitation**. The collapse of the bubbles produces **intense local pressure, shear forces, heat and free radicals** that **disrupt cell walls and membranes**, causing cell lysis.
- **Effectiveness:** **Gram-negative bacteria (thin wall) are more sensitive** than Gram-positive bacteria; **spores and viruses are relatively resistant**. Sonication alone is **not a reliable sterilization method**.
- **Uses:**
  1. **Cleaning of instruments** (ultrasonic cleaners remove organic debris, blood and tissue from surgical/dental instruments) **before** sterilization.
  2. **Cell disruption** in research – to release intracellular enzymes, proteins and nucleic acids (preparing cell extracts).
  3. Breaking up **bacterial clumps and biofilms** (e.g. dislodging biofilms from implants for culture).
  4. Combined with heat/chemicals in food processing.

### 10.3.6 Filtration ⭐⭐
- **Principle:** liquids or gases are passed through a **filter with pores small enough to retain microorganisms** (physical removal – not killing). Used for **heat-sensitive liquids and gases**.
- **Pore size:** **0.22 µm (0.2 µm)** for **sterilizing filtration** (removes bacteria); **0.45 µm** for counting bacteria in water (MF technique). **Viruses, mycoplasmas** and some very small bacteria may pass 0.22 µm filters; **ultrafilters** (0.01 µm) remove viruses.

**Types of filters:**
| Filter | Material | Notes |
|---|---|---|
| **Earthenware candle filters** | **Chamberland** (unglazed porcelain), **Berkefeld** (diatomaceous earth/kieselguhr), Doulton candle | Old type; used in water purification ("candle" water filters) |
| **Asbestos (Seitz) filters** | Asbestos pads | Old; discontinued due to carcinogenicity |
| **Sintered glass filters** | Finely ground fused glass | Reusable; low absorption |
| **Membrane filters** ⭐ | **Cellulose esters (cellulose nitrate/acetate), polycarbonate, polyvinylidene fluoride (PVDF), nylon** | **Most widely used**; thin (~0.1 mm), defined pore size (0.015–12 µm); disposable; used in syringe filters and filtration units |
| **Depth filters** | Fibrous/granular material (glass fibre, cellulose) | Trap particles within the depth; used as pre-filters |
| **HEPA filters** | Glass fibre sheets | **High-Efficiency Particulate Air filters** – remove **99.97% of particles ≥0.3 µm** from air; used in **laminar flow hoods, BSCs, operation theatres, clean rooms, burn units** |

**Uses of filtration:**
1. Sterilization of **heat-sensitive liquids**: **serum, plasma, antibiotic solutions, vitamin solutions, sugar solutions, enzymes, toxins, vaccines, culture media components (e.g. urea for urea agar)**, IV fluids, ophthalmic solutions.
2. **Sterilization of air** (HEPA) in BSCs and OTs.
3. **Bacteriological analysis of water** (MF technique) and **sterility testing** of pharmaceuticals.
4. **Separation of viruses/toxins** from bacteria (historically – discovery of viruses: they passed through Chamberland filters).
5. Purification of drinking water.

**Advantages:** no heat → suitable for heat-labile materials; rapid; removes dead cells too. **Disadvantages:** viruses and mycoplasma may pass; filters can clog; not for viscous/particulate liquids; aseptic handling needed after filtration.

---

## 10.4 Chemical Methods of Control (Disinfectants and Antiseptics) ⭐⭐

### Properties of an ideal disinfectant ⭐
1. **Broad spectrum** – kills all microbes (bacteria, spores, fungi, viruses).
2. **Fast-acting**, even at low concentration.
3. **Not inactivated by organic matter** (blood, pus, faeces).
4. **Non-toxic** to humans and animals; non-allergenic.
5. **Non-corrosive** to metals; does not stain or damage materials.
6. **Stable** (long shelf life); **soluble** in water.
7. **Penetrating** ability; wets surfaces (low surface tension).
8. **Residual action** (keeps acting after application).
9. **Odourless or pleasant smell**.
10. **Inexpensive** and easily available.
11. Environmentally friendly (biodegradable).
- No disinfectant has all these properties.

### Classification of chemical agents
| Group | Examples | Mechanism | Uses | Notes |
|---|---|---|---|---|
| **1. Alcohols** | **Ethyl alcohol (ethanol)**, **isopropyl alcohol** – used at **60–90% (best 70%)** | **Denature proteins** and dissolve membrane lipids | **Skin antiseptic** (before injections, venepuncture), hand rubs (sanitizers), thermometers, bench disinfection | **70% is better than 100%** – water is needed for protein denaturation, and absolute alcohol dehydrates/coagulates surface proteins quickly, forming a protective layer and evaporating too fast. **Not sporicidal**; poor against naked viruses |
| **2. Aldehydes** | **Formaldehyde** (gas; **40% aqueous solution = formalin**), **glutaraldehyde (2% alkaline, "Cidex")**, ortho-phthalaldehyde | **Alkylating agents** – react with **amino, carboxyl, hydroxyl and sulfhydryl groups** of proteins and nucleic acids, cross-linking them | Formalin: preservation of tissue specimens, fumigation of rooms/OTs/incubators/safety cabinets, toxoid preparation (inactivating toxins and viruses in vaccines). Glutaraldehyde: **"cold sterilant" / high-level disinfectant** for heat-sensitive **endoscopes, cystoscopes, anaesthetic equipment** (10 h for sterilization; 20 min for disinfection) | **Sporicidal**; toxic, irritant; formaldehyde is a carcinogen |
| **3. Phenol and phenolics** | **Phenol (carbolic acid)**, **cresols (Lysol)**, **chloroxylenol (Dettol)**, **hexachlorophene**, **triclosan**, orthophenylphenol | **Damage cell membranes** (leakage) and **denature proteins** | Phenol: **standard for comparing disinfectants (phenol coefficient)**; Lister's antiseptic surgery. Lysol: floors, discarded cultures, sputum. Dettol: skin, wounds. Hexachlorophene: surgical scrubs (effective on Gram +ves, e.g. *S. aureus*). Triclosan: soaps, toothpaste | Active in presence of organic matter; phenol is toxic and corrosive; **not sporicidal** (most) |
| **4. Halogens** | **Chlorine**: chlorine gas, **sodium hypochlorite (bleach)**, calcium hypochlorite (bleaching powder), chloramines; **Iodine**: **tincture of iodine** (iodine in alcohol), **iodophors (povidone-iodine, Betadine)** | **Oxidizing agents** – oxidize sulfhydryl (–SH) groups of enzymes and proteins. Chlorine forms **hypochlorous acid (HOCl)** in water, a strong oxidant. Iodine **iodinates** tyrosine residues | Chlorine: **water purification** (0.2–0.5 ppm residual chlorine), swimming pools, dairy/food industry, **disinfection of blood spills (1% hypochlorite)**, hospital surfaces. Iodine: **skin antiseptic** before surgery, wounds, catheter sites | Hypochlorite is **inactivated by organic matter**; corrosive; sporicidal at high concentration. Iodophors less irritating, slow release |
| **5. Heavy metals** | **Mercury** (mercuric chloride, **merbromin/mercurochrome**, **thiomersal/thimerosal**), **silver** (**silver nitrate**, **silver sulfadiazine**, silver nanoparticles), **copper** (copper sulfate) | **Oligodynamic action** – tiny amounts bind **sulfhydryl groups** of proteins → denaturation | Silver nitrate (1%): eye drops to prevent **ophthalmia neonatorum** (gonococcal) – largely replaced by antibiotics; silver sulfadiazine: **burn wounds**; thiomersal: preservative in some vaccines; copper sulfate: **algicide** in water tanks, fungicide (Bordeaux mixture) | Toxic; mostly bacteriostatic; mercury use restricted |
| **6. Surface-active agents (surfactants / detergents)** | **Anionic:** soaps; **Cationic:** **quaternary ammonium compounds (QACs/quats)** – **benzalkonium chloride, cetrimide**, cetylpyridinium chloride | Reduce surface tension; **disrupt cell membranes** (cationic head binds negatively charged phospholipids) → leakage | Soaps: **degerming** (mechanical removal) of hands. QACs: **skin antiseptics**, disinfection of food utensils, **Savlon (cetrimide + chlorhexidine)**, mouthwashes, preservatives in eye drops | QACs more active on **Gram-positives**; **inactivated by soaps and organic matter**; *Pseudomonas* may grow in QAC solutions; not sporicidal |
| **7. Biguanides** | **Chlorhexidine** (Hibitane) | Damage **cell membrane** | **Surgical hand scrub, skin preparation**, mouthwash, wound cleaning, Savlon, umbilical cord care | Persistent (residual) action; low toxicity; not sporicidal |
| **8. Oxidizing agents (peroxygens)** | **Hydrogen peroxide (3% antiseptic; 6–30% disinfectant/sterilant; vaporized H₂O₂)**, **peracetic acid**, **ozone**, potassium permanganate, benzoyl peroxide | Produce **free radicals (hydroxyl radicals)** that **oxidize** proteins, lipids and DNA | H₂O₂: cleaning wounds (effervescence due to catalase), contact lens disinfection; **vaporized H₂O₂** – sterilizes rooms, isolators; peracetic acid: **sterilant** for medical equipment, food industry; ozone: water treatment; KMnO₄: wound cleaning, water | Peracetic acid and high-strength H₂O₂ are **sporicidal**; eco-friendly (break down to water/oxygen) |
| **9. Gaseous sterilants** ⭐ | **Ethylene oxide (EtO)**, **formaldehyde gas**, **β-propiolactone**, chlorine dioxide, vaporized H₂O₂ | **Alkylating agents** – replace hydrogen atoms in –COOH, –NH₂, –SH, –OH groups of proteins and nucleic acids | **Ethylene oxide**: sterilization of **heat-sensitive materials** – **plastic syringes, catheters, heart–lung machine parts, sutures, rubber, plastic Petri dishes, disposable items, spacecraft**. Formaldehyde: fumigation of rooms. β-propiolactone: inactivating viruses in vaccines (e.g. rabies vaccine) | EtO: **highly penetrating, sporicidal (sterilant)**; but **toxic, carcinogenic, explosive/flammable** (mixed with CO₂ or N₂); needs **aeration** afterwards; slow (4–18 h). Biological indicator: *B. atrophaeus* spores |
| **10. Dyes** | **Acridine dyes** (proflavine, acriflavine), **triphenylmethane dyes** (**crystal violet/gentian violet, malachite green, brilliant green**) | Acridines bind nucleic acids (intercalate); triphenylmethane dyes interfere with cell wall synthesis/cellular oxidation | Gentian violet: skin and mucous infections (oral thrush, wounds); brilliant green, malachite green, crystal violet: **selective agents in culture media** (e.g. LJ medium, MacConkey) | More active against **Gram-positives** |
| **11. Acids and alkalis** | Organic acids: **benzoic acid, sorbic acid, propionic acid, lactic acid, acetic acid (vinegar)**; strong alkalis (NaOH, lime) | Lower pH; organic acids interfere with membrane and metabolism | **Food preservatives** (benzoate in soft drinks/sauces, sorbate in cheese, propionate in bread – antifungal); lime for disinfection of excreta/animal sheds | – |

### Spectrum/levels of disinfection (📘 Spaulding classification)
| Level | Kills | Agents | Items |
|---|---|---|---|
| **Sterilization** | Everything including spores | Autoclave, EtO, glutaraldehyde (long exposure), peracetic acid | **Critical items** – enter sterile tissue (surgical instruments, implants, needles) |
| **High-level disinfection** | All microbes except high numbers of spores | Glutaraldehyde (20 min), OPA, H₂O₂, peracetic acid | **Semi-critical items** – contact mucous membranes (endoscopes) |
| **Intermediate-level** | Vegetative bacteria, mycobacteria, most viruses, fungi; not spores | Alcohols, phenolics, hypochlorite, iodophors | **Non-critical** (thermometers, stethoscopes) |
| **Low-level** | Most vegetative bacteria, some viruses and fungi; not mycobacteria or spores | QACs, some phenolics | Floors, furniture, BP cuffs |

### Chemical agents – summary of spectrum ⭐
| Agent | Bacteria | Spores | Mycobacteria | Viruses | Fungi |
|---|---|---|---|---|---|
| Alcohol (70%) | + | − | + | ± (enveloped) | + |
| Phenolics | + | − | + | ± | + |
| Hypochlorite | + | + (high conc.) | + | + | + |
| Iodine | + | ± | + | + | + |
| Glutaraldehyde | + | **+** | + | + | + |
| Ethylene oxide | + | **+** | + | + | + |
| QACs | + (Gram +ve > Gram −ve) | − | − | ± | ± |
| Chlorhexidine | + | − | − | ± | ± |
| H₂O₂ / peracetic acid | + | **+** | + | + | + |

### 10.4.1 Evaluation (testing) of disinfectants ⭐
**1. Phenol coefficient test (Rideal–Walker test, 1903)**
- **Principle:** compares the **killing power** of a disinfectant with that of **phenol** under identical conditions against a standard test organism (***Salmonella* Typhi**; *S. aureus* and *P. aeruginosa* in the US AOAC version).
- **Procedure:** serial dilutions of the test disinfectant and of phenol are each inoculated with the test organism; subcultures are taken at **2.5, 5, 7.5 and 10 minutes** into broth and incubated. Growth/no growth is recorded.
- **Phenol coefficient (PC) = dilution of test disinfectant that kills the organism in 7.5 (or 10) min but not in 5 min ÷ dilution of phenol that does the same.**
- **PC > 1** → disinfectant is **more effective** than phenol; PC < 1 → less effective.
- Example: disinfectant kills at 1:300, phenol at 1:100 → PC = 300/100 = **3**.
- **Limitations:** done **without organic matter**; uses only one organism; applies only to phenol-like agents; does not reflect practical conditions.

**2. Chick–Martin test (1908)**
- Modification of Rideal–Walker in which the disinfectant acts in the **presence of organic matter** (dried **yeast suspension** or faeces) to simulate practical conditions; contact time 30 min; test organisms *S.* Typhi and *S. aureus*.

**3. Use-dilution test (AOAC)**
- Stainless steel **carriers (cylinders)** contaminated with test organisms (*S. aureus*, *S. choleraesuis*, *P. aeruginosa*) are dried and placed in the recommended dilution of disinfectant for 10 min, then transferred to broth. The dilution that kills organisms on **59 of 60 carriers** (95% confidence) is acceptable – tests the **practical use concentration**.

**4. Kelsey–Sykes capacity test**
- Tests the **capacity** of a disinfectant to retain activity when **repeatedly challenged** with bacteria (added at intervals), in clean and dirty (yeast-containing) conditions. Determines the **use-dilution** for hospitals (UK).

**5. In-use test** – samples of disinfectant in actual use are cultured to check that it is still effective (detects contamination of disinfectant solutions).

**6. Filter paper (disc diffusion) method** – zones of inhibition around discs soaked in disinfectant (rough screening).

---

## 10.5 Antibiotics and Chemotherapeutic Agents ⭐⭐⭐

### 10.5.1 Definitions
| Term | Definition |
|---|---|
| **Chemotherapy** | The use of **chemicals (drugs)** to treat disease, especially to **kill or inhibit microbes inside the body** without harming the host. Term coined by **Paul Ehrlich**. |
| **Chemotherapeutic agent** | Any chemical used to treat disease. Antimicrobial chemotherapeutic agents include **synthetic drugs** (sulfonamides, quinolones) and **antibiotics**. |
| **Antibiotic** | A **chemical substance produced by a microorganism** that, in **small amounts**, **inhibits or kills other microorganisms** (Waksman, 1942). Today, semi-synthetic and synthetic derivatives are also commonly called antibiotics. |
| **Antimicrobial agent** | Any agent (natural, semi-synthetic or synthetic) that kills or inhibits microbes (antibacterial, antifungal, antiviral, antiprotozoal). |
| **Selective toxicity** | Ability of a drug to **harm the microbe without harming the host** – the basis of chemotherapy (Ehrlich's "**magic bullet**"). Achieved by targeting structures **present in microbes but absent in humans** (peptidoglycan, 70S ribosomes, folic acid synthesis). |
| **Therapeutic index (TI)** | Ratio of the **toxic dose** to the **therapeutic (effective) dose**. **Higher TI = safer drug** (penicillin has a high TI). |
| **Spectrum of activity** | Range of microorganisms affected. **Narrow spectrum** (e.g. penicillin G – mainly Gram +ves; isoniazid – mycobacteria) vs **broad spectrum** (tetracycline, chloramphenicol, carbapenems – Gram +ve and Gram −ve). |
| **MIC (Minimum Inhibitory Concentration)** | **Lowest concentration** of a drug that **prevents visible growth** of an organism. |
| **MBC (Minimum Bactericidal Concentration)** | **Lowest concentration** that **kills** ≥99.9% of the organisms. |
| **Superinfection** | Overgrowth of resistant organisms (e.g. *Candida*, *Clostridioides difficile*) when normal flora is destroyed by (broad-spectrum) antibiotics. |
| **Synergism / antagonism** | Combined effect greater than (synergism, e.g. penicillin + gentamicin; sulfamethoxazole + trimethoprim) or less than (antagonism, e.g. bactericidal + bacteriostatic drug) the sum of individual effects. |

### 10.5.2 History (brief)
- **Paul Ehrlich (1910):** **Salvarsan** (arsenical) for syphilis – first synthetic chemotherapeutic agent ("magic bullet").
- **Alexander Fleming (1928):** discovered **penicillin** (*Penicillium notatum* inhibited *S. aureus*); **Florey and Chain (1940)** purified it.
- **Gerhard Domagk (1935):** **Prontosil** – first sulfonamide.
- **Selman Waksman (1943–44):** **streptomycin** from *Streptomyces griseus* – first effective drug against TB; coined "antibiotic".
- 1940s–60s: "Golden age of antibiotics" – chloramphenicol, tetracyclines, erythromycin, vancomycin, cephalosporins.

### 10.5.3 Sources of antibiotics
| Source | Antibiotic | Producer |
|---|---|---|
| **Fungi** | Penicillin | *Penicillium notatum*, *P. chrysogenum* |
| | Cephalosporin | *Acremonium (Cephalosporium) chrysogenum* |
| | Griseofulvin (antifungal) | *Penicillium griseofulvum* |
| **Actinomycetes** (*Streptomyces* – produce ~2/3 of natural antibiotics) | Streptomycin | *Streptomyces griseus* |
| | Tetracycline / chlortetracycline | *S. aureofaciens* |
| | Chloramphenicol | *S. venezuelae* |
| | Erythromycin | *Saccharopolyspora erythraea* (formerly *S. erythreus*) |
| | Neomycin | *S. fradiae* |
| | Nystatin, amphotericin B (antifungals) | *S. noursei*, *S. nodosus* |
| | Vancomycin | *Amycolatopsis orientalis* |
| | Gentamicin | *Micromonospora purpurea* |
| | Rifamycin | *Amycolatopsis rifamycinica* |
| **Bacteria** | Bacitracin | *Bacillus licheniformis* (*B. subtilis*) |
| | Polymyxin | *Paenibacillus (Bacillus) polymyxa* |

### 10.5.4 Classification of antibiotics/antimicrobials
**(a) By effect:** bactericidal (penicillins, cephalosporins, aminoglycosides, quinolones, vancomycin, metronidazole, rifampicin) vs bacteriostatic (tetracyclines, chloramphenicol, macrolides, sulfonamides, clindamycin, linezolid).
**(b) By spectrum:** narrow vs broad (above).
**(c) By chemical structure:** β-lactams, aminoglycosides, tetracyclines, macrolides, glycopeptides, polypeptides, quinolones, sulfonamides, etc.
**(d) By target organism:** antibacterial, antifungal, antiviral, antiprotozoal, anthelminthic.
**(e) By mechanism of action** (most important for exams) ⭐ – below.

### 10.5.5 Mechanisms of action of antibacterial drugs ⭐⭐⭐

```
Diagram: Targets of antibacterial drugs
                       ┌──────────── Bacterial cell ────────────┐
 1. CELL WALL synthesis│  β-lactams (penicillins, cephalosporins,│
    inhibitors         │  carbapenems), vancomycin, bacitracin   │
 2. CELL MEMBRANE      │  Polymyxin B, colistin, daptomycin      │
    damage             │                                         │
 3. PROTEIN SYNTHESIS  │  30S: aminoglycosides, tetracyclines    │
    (70S ribosome)     │  50S: chloramphenicol, macrolides,      │
                       │       clindamycin, linezolid            │
 4. NUCLEIC ACID       │  DNA gyrase: quinolones; RNA polymerase:│
    synthesis          │  rifampicin; DNA damage: metronidazole  │
 5. METABOLIC (folic   │  Sulfonamides, trimethoprim             │
    acid) antagonists  │                                         │
                       └─────────────────────────────────────────┘
```

#### 1. Inhibitors of cell wall synthesis
| Drug | Mechanism | Spectrum / notes |
|---|---|---|
| **β-lactams** – **penicillins** (penicillin G, ampicillin, amoxicillin, methicillin, cloxacillin, piperacillin), **cephalosporins** (cefalexin, ceftriaxone, cefepime), **carbapenems** (imipenem, meropenem), **monobactams** (aztreonam) | Contain a **β-lactam ring**; bind **penicillin-binding proteins (PBPs) = transpeptidases** → block **cross-linking (transpeptidation)** of peptidoglycan → weak wall → **osmotic lysis** of **growing** cells (autolysins also activated) | **Bactericidal**; most active on **Gram-positives** (penicillin G); extended-spectrum derivatives act on Gram-negatives. Selective toxicity: humans have no peptidoglycan. Side effect: allergy (anaphylaxis) |
| **Glycopeptides** – **vancomycin**, teicoplanin | Bind the **D-alanyl-D-alanine** end of peptidoglycan precursors → block transglycosylation and transpeptidation | Gram-positives incl. **MRSA**; *C. difficile* (oral) |
| **Bacitracin** | Blocks recycling of the lipid carrier **bactoprenol (undecaprenyl pyrophosphate)** that carries peptidoglycan precursors across the membrane | Topical; Gram +ve; identification of *S. pyogenes* (bacitracin-sensitive) |
| **Cycloserine**, **fosfomycin** | Inhibit early cytoplasmic steps (D-Ala synthesis; MurA) | Cycloserine – TB (second-line); fosfomycin – UTI |
| **Isoniazid (INH)**, **ethambutol** | Inhibit **mycolic acid** (INH) and **arabinogalactan** (ethambutol) synthesis in mycobacterial walls | Anti-TB drugs |

#### 2. Drugs damaging the cell membrane
| Drug | Mechanism | Notes |
|---|---|---|
| **Polymyxin B, colistin (polymyxin E)** | Cationic detergent-like peptides; bind **LPS and phospholipids** → disrupt outer and cytoplasmic membranes → leakage | **Gram-negatives** (incl. MDR *Pseudomonas*, *Acinetobacter*); nephrotoxic, neurotoxic |
| **Daptomycin** | Inserts into Gram +ve membranes → depolarization | MRSA, VRE |
| **Polyene antifungals** (amphotericin B, nystatin) | Bind **ergosterol** in fungal membranes → pores | Antifungal (see below) |

#### 3. Inhibitors of protein synthesis (act on 70S ribosomes) ⭐
| Drug | Target | Mechanism | Effect / notes |
|---|---|---|---|
| **Aminoglycosides** – **streptomycin**, gentamicin, amikacin, kanamycin, neomycin, tobramycin | **30S** subunit | Bind 30S → **misreading of mRNA** (wrong amino acids), block initiation | **Bactericidal**; Gram-negatives, TB (streptomycin); **ototoxic and nephrotoxic**; inactive against anaerobes (need O₂-dependent uptake) |
| **Tetracyclines** – tetracycline, doxycycline, minocycline | **30S** | Block **binding of aminoacyl-tRNA to the A site** | **Bacteriostatic**; **broad spectrum** (incl. *Rickettsia*, *Chlamydia*, *Mycoplasma*); stains teeth in children; not in pregnancy |
| **Chloramphenicol** | **50S** | Inhibits **peptidyl transferase** (peptide bond formation) | **Bacteriostatic**, broad spectrum; typhoid (historically), meningitis; toxic – **aplastic anaemia**, "**grey baby syndrome**" |
| **Macrolides** – **erythromycin**, azithromycin, clarithromycin | **50S** | Block **translocation** (exit tunnel) | **Bacteriostatic**; Gram +ves, atypical pneumonia (*Mycoplasma*, *Legionella*), penicillin-allergic patients; azithromycin for typhoid |
| **Lincosamides** – clindamycin | **50S** | Inhibits peptidyl transferase/translocation | Anaerobes, Gram +ves; may cause *C. difficile* colitis |
| **Oxazolidinones** – linezolid | **50S** | Prevents formation of **initiation complex** | MRSA, VRE |
| **Fusidic acid** | EF-G | Blocks translocation | Staphylococcal skin infections |
- Selective toxicity: human cytoplasmic ribosomes are **80S**; however mitochondrial ribosomes (70S) explain some toxicity (chloramphenicol).

#### 4. Inhibitors of nucleic acid synthesis
| Drug | Mechanism | Notes |
|---|---|---|
| **Quinolones / fluoroquinolones** – nalidixic acid, **ciprofloxacin**, ofloxacin, levofloxacin, moxifloxacin | Inhibit **DNA gyrase (topoisomerase II)** and **topoisomerase IV** → DNA cannot be supercoiled/separated → replication stops, DNA breaks | **Bactericidal**; broad spectrum; UTI, typhoid, TB (second line); resistance common in *S.* Typhi in South Asia |
| **Rifamycins** – **rifampicin (rifampin)** | Bind the **β subunit of bacterial RNA polymerase** → block **transcription** | **Bactericidal**; **TB, leprosy**; turns urine/tears orange-red; resistance by *rpoB* mutation |
| **Metronidazole** (nitroimidazoles) | Reduced inside **anaerobes** to toxic radicals → **DNA strand breakage** | **Anaerobic bacteria** and protozoa (*Entamoeba*, *Giardia*, *Trichomonas*) |
| **Nitrofurantoin** | Reactive intermediates damage DNA | Urinary tract infections |

#### 5. Antimetabolites – inhibitors of folic acid synthesis ⭐
- Bacteria must **synthesize folic acid** (they cannot take it up); humans obtain folic acid from the diet → **selective toxicity**.
- **Pathway:** PABA (para-aminobenzoic acid) → (dihydropteroate synthase) → dihydrofolic acid → (**dihydrofolate reductase**) → tetrahydrofolic acid (THF) → needed for synthesis of **purines, thymidine and some amino acids**.
| Drug | Mechanism |
|---|---|
| **Sulfonamides** (sulfamethoxazole, sulfadiazine) | **Structural analogues of PABA** → **competitive inhibition** of **dihydropteroate synthase**. **Bacteriostatic** |
| **Trimethoprim** | Inhibits bacterial **dihydrofolate reductase** |
| **Co-trimoxazole** (sulfamethoxazole + trimethoprim, 5:1) | **Sequential blockade** of two steps → **synergistic**, often bactericidal; used for UTI, *Pneumocystis* pneumonia |
| **Dapsone** | PABA antagonist – **leprosy** |
| **Para-aminosalicylic acid (PAS)** | PABA analogue – TB |

```
Flowchart: Folic acid pathway and drug targets
PABA + pteridine ──(dihydropteroate synthase)──→ Dihydrofolic acid ──(dihydrofolate reductase)──→ Tetrahydrofolic acid → purines, thymidine
                   ✖ Sulfonamides (PABA analogues)                   ✖ Trimethoprim
```

### Summary table – mechanisms of action ⭐
| Target | Drugs | Effect |
|---|---|---|
| Cell wall | Penicillins, cephalosporins, carbapenems, vancomycin, bacitracin | Cidal |
| Cell membrane | Polymyxin B, colistin, daptomycin | Cidal |
| Protein synthesis – 30S | Aminoglycosides (cidal), tetracyclines (static) | – |
| Protein synthesis – 50S | Chloramphenicol, macrolides, clindamycin, linezolid | Static |
| DNA gyrase | Quinolones | Cidal |
| RNA polymerase | Rifampicin | Cidal |
| DNA damage | Metronidazole | Cidal |
| Folic acid synthesis | Sulfonamides, trimethoprim | Static (combination cidal) |

**Memory trick (50S vs 30S):** "**Buy AT 30, CELL at 50**" → **A**minoglycosides and **T**etracyclines on **30S**; **C**hloramphenicol, **E**rythromycin (macrolides), **L**incosamides (clindamycin), **L**inezolid on **50S**.

### 10.5.6 Other chemotherapeutic agents (📘 brief)
**Antifungal agents** (fungi are eukaryotes → fewer selective targets):
| Drug | Mechanism | Uses |
|---|---|---|
| **Polyenes** – **amphotericin B**, **nystatin** | Bind **ergosterol** → membrane pores | Systemic mycoses (amphotericin B); oral/vaginal candidiasis (nystatin, topical) |
| **Azoles** – fluconazole, ketoconazole, itraconazole, voriconazole, clotrimazole, miconazole | Inhibit **ergosterol synthesis** (lanosterol 14α-demethylase) | Candidiasis, dermatophytosis, systemic mycoses |
| **Allylamines** – terbinafine | Inhibit squalene epoxidase (ergosterol synthesis) | Dermatophytes (nail infections) |
| **Echinocandins** – caspofungin | Inhibit **β-1,3-glucan synthesis** (fungal cell wall) | Invasive candidiasis, aspergillosis |
| **Griseofulvin** | Binds tubulin → inhibits mitosis | Dermatophytosis |
| **Flucytosine (5-FC)** | Converted to 5-FU → inhibits DNA/RNA synthesis | With amphotericin B for cryptococcal meningitis |

**Antiviral agents** (viruses use host machinery → difficult):
| Drug | Mechanism | Use |
|---|---|---|
| **Acyclovir** (guanosine analogue) | Activated by viral thymidine kinase → inhibits viral DNA polymerase | Herpes simplex, varicella-zoster |
| **Zidovudine (AZT)**, tenofovir, lamivudine | Nucleoside reverse transcriptase inhibitors | HIV, HBV (tenofovir, lamivudine) |
| Protease inhibitors (lopinavir, ritonavir); integrase inhibitors (dolutegravir) | Block viral protease / integration | HIV (ART) |
| **Oseltamivir (Tamiflu)** | Neuraminidase inhibitor | Influenza |
| Amantadine | Blocks M2 ion channel (uncoating) | Influenza A (resistance common) |
| Interferons | Induce antiviral state | Hepatitis B and C |
| Remdesivir, nirmatrelvir (Paxlovid) | RNA polymerase / protease inhibitors | COVID-19 |

**Antiprotozoal and anthelminthic agents:** chloroquine, artemisinin (malaria); metronidazole (amoebiasis, giardiasis); albendazole, mebendazole (helminths); ivermectin; praziquantel (tapeworms, flukes).

### 10.5.7 Antimicrobial resistance (📘 very important today)
**Definition:** the ability of a microorganism to **survive and multiply in the presence of an antimicrobial drug** that would normally kill or inhibit it.

**Origin of resistance:**
- **Intrinsic (natural):** e.g. Gram-negatives resist vancomycin (outer membrane); *Mycoplasma* resists penicillin (no wall).
- **Acquired:** by **mutation** (chromosomal; e.g. *rpoB* in TB) or by **acquiring resistance genes** via **plasmids, transposons, integrons** (conjugation, transformation, transduction).

**Mechanisms of resistance:**
1. **Enzymatic inactivation of the drug** – **β-lactamases** (penicillinase, ESBLs, carbapenemases like NDM-1) hydrolyse the β-lactam ring; aminoglycoside-modifying enzymes; chloramphenicol acetyltransferase.
2. **Alteration of the target site** – altered PBPs (**PBP2a** in **MRSA**, *mecA* gene); altered ribosomes (methylation → macrolide resistance); altered DNA gyrase (quinolones); altered peptidoglycan precursor D-Ala-D-Lac (VRE).
3. **Decreased permeability** – loss of porins in Gram-negatives.
4. **Active efflux** – efflux pumps expel tetracyclines, quinolones, macrolides.
5. **Bypass of metabolic pathway** – alternative enzymes (resistant dihydropteroate synthase/DHFR) or using preformed folic acid.
6. **Biofilm formation.**

**Causes of spread:** overuse and misuse of antibiotics (self-medication, incomplete courses, use without prescription – common in Nepal), use in animal feed/agriculture, poor infection control, inadequate sanitation, global travel.

**Examples:** MRSA, VRE, ESBL-producing *E. coli/Klebsiella*, carbapenem-resistant Enterobacterales (CRE), MDR-TB and XDR-TB, multidrug-resistant *S.* Typhi.

**Prevention:** rational prescribing (**antimicrobial stewardship**), completing courses, infection control and hand hygiene, vaccination, surveillance, ban on growth-promoter antibiotics, public awareness, new drug development.

### 10.5.8 Antimicrobial susceptibility testing (AST) ⭐
**Purpose:** to find which antibiotic will be effective against the isolate from a patient.

**1. Disc diffusion method (Kirby–Bauer method)** – see Practical notes for full procedure.
- A standardized inoculum (**0.5 McFarland**) is swabbed uniformly on **Mueller–Hinton agar**; **antibiotic-impregnated paper discs** are placed; the antibiotic **diffuses** outward forming a concentration gradient; after 16–18 h at 35–37 °C, the **diameter of the zone of inhibition** is measured (mm) and interpreted as **Susceptible (S), Intermediate (I) or Resistant (R)** using **CLSI/EUCAST** tables.
- Zone size is inversely related to MIC.

**2. Dilution methods (determine MIC)**
- **Broth dilution (macro- or micro-dilution):** two-fold serial dilutions of antibiotic in broth inoculated with the organism; the **lowest concentration with no visible growth = MIC**. Subculturing clear tubes onto agar → **MBC**.
- **Agar dilution:** antibiotic incorporated into agar plates at different concentrations.

**3. E-test (epsilometer test):** a plastic strip with a **gradient of antibiotic**; an elliptical zone forms; the MIC is read where the ellipse meets the strip.

**4. Automated systems:** VITEK 2, BD Phoenix. **Molecular tests:** GeneXpert MTB/RIF (detects rifampicin resistance), PCR for *mecA*.

### 10.5.9 Characteristics of an ideal antimicrobial agent
Selective toxicity; bactericidal rather than static (in serious infections); broad or appropriate spectrum; does not induce resistance easily; reaches the site of infection (good distribution); long half-life; no allergy or side effects; does not disturb normal flora; stable; cheap; can be given orally.

---

## 10.6 Revision Summary
- Sterilization kills all, including spores; disinfection (inanimate) and antisepsis (living tissue) kill pathogens.
- Death is exponential; D-value (90% kill time), Z-value, F-value, TDP, TDT.
- Factors: number, type, state, concentration, time, temperature, organic matter.
- Heat: dry (flaming, incineration, hot air oven 160 °C/2 h) and moist (pasteurization 63 °C/30 min, 72 °C/15 s; boiling; tyndallization 100 °C × 3 days; **autoclave 121 °C/15 psi/15 min**). Indicators: *G. stearothermophilus* (autoclave), *B. atrophaeus* (oven, EtO), *B. pumilus* (radiation).
- Radiation: UV (260 nm, thymine dimers, surfaces/air) and ionizing (gamma, free radicals, cold sterilization of disposables).
- Ultrasonication: cavitation, cell disruption, instrument cleaning.
- Filtration: 0.22 µm membrane filters for heat-labile liquids; HEPA for air.
- Chemicals: alcohols (70%), aldehydes, phenolics, halogens, heavy metals, QACs, chlorhexidine, peroxides, ethylene oxide, dyes; evaluated by phenol coefficient (Rideal–Walker), Chick–Martin, use-dilution, Kelsey–Sykes.
- Antibiotics: microbial products; selective toxicity; targets – cell wall, membrane, protein synthesis (30S/50S), nucleic acids, folate; resistance mechanisms; AST (Kirby–Bauer, MIC).

---

# Exam Preparation – Chapter 10

### A. Long-answer questions
1. Define sterilization and disinfection. Describe the physical methods of sterilization.
2. Describe the principle, construction, working and uses of an autoclave. How is its efficiency checked?
3. Describe the use of heat in the control of microorganisms (dry heat and moist heat).
4. Discuss radiation, filtration and ultrasonication as methods of microbial control.
5. Describe the chemical agents used as disinfectants and antiseptics with their mode of action.
6. What are antibiotics? Describe their mechanisms of action with examples.
7. Discuss antimicrobial resistance – mechanisms and prevention.
8. Describe the methods of evaluating disinfectants.

#### Model answer – Q6 (Mechanisms of action of antibiotics)
**Introduction:** Antibiotics are substances produced by microorganisms that kill or inhibit other microorganisms in small amounts. Their usefulness depends on selective toxicity – attacking targets present in bacteria but absent or different in humans.
**1. Inhibition of cell wall synthesis:** β-lactams bind PBPs and block transpeptidation (penicillin, cephalosporins, carbapenems); vancomycin binds D-Ala-D-Ala; bacitracin blocks bactoprenol recycling → osmotic lysis; bactericidal.
**2. Damage to cell membrane:** polymyxin B/colistin disrupt LPS and membranes of Gram-negatives.
**3. Inhibition of protein synthesis:** 30S – aminoglycosides (misreading), tetracyclines (block tRNA binding); 50S – chloramphenicol (peptidyl transferase), macrolides (translocation), clindamycin, linezolid.
**4. Inhibition of nucleic acid synthesis:** quinolones (DNA gyrase), rifampicin (RNA polymerase), metronidazole (DNA damage).
**5. Antimetabolites:** sulfonamides (PABA analogues, dihydropteroate synthase), trimethoprim (DHFR); co-trimoxazole synergistic.
[Diagram of targets + summary table.]
**Conclusion:** knowing mechanisms helps in choosing drugs, using combinations and understanding resistance.

### B. Short-answer questions
1. Tyndallization. 2. Pasteurization. 3. Hot air oven. 4. Sterilization controls (biological indicators). 5. D-value and Z-value. 6. UV radiation. 7. Ionizing radiation (cold sterilization). 8. Membrane filters and HEPA filters. 9. Ultrasonication. 10. Alcohols as disinfectants (why 70%?). 11. Halogens. 12. Ethylene oxide. 13. QACs. 14. Phenol coefficient. 15. Selective toxicity. 16. MIC and MBC. 17. Sulfonamides. 18. β-lactam antibiotics. 19. Kirby–Bauer method. 20. Ideal disinfectant.

### C. Very short-answer questions (with answers)
1. Autoclave conditions? – **121 °C, 15 psi, 15 min.**
2. Hot air oven conditions? – **160 °C for 2 hours.**
3. Biological indicator for autoclave? – ***Geobacillus stearothermophilus* spores.**
4. HTST pasteurization? – **72 °C for 15 seconds.**
5. Germicidal wavelength of UV? – **260 nm (lamps emit 254 nm).**
6. Lesion caused by UV? – **Thymine dimers.**
7. Pore size of sterilizing filter? – **0.22 µm.**
8. Gas used to sterilize plastic syringes? – **Ethylene oxide** (or gamma rays).
9. Standard organism in Rideal–Walker test? – ***Salmonella* Typhi.**
10. Who discovered penicillin? – **Alexander Fleming (1928).**
11. Target of quinolones? – **DNA gyrase.**
12. Drug inhibiting RNA polymerase? – **Rifampicin.**
13. Antibiotic causing grey baby syndrome? – **Chloramphenicol.**
14. Mechanism of MRSA resistance? – **Altered PBP (PBP2a; *mecA* gene).**
15. Test to check pasteurization? – **Phosphatase test.**
16. Oligodynamic action is shown by? – **Heavy metals (silver, copper).**

### D. Definitions
Sterilization, disinfection, antisepsis, sanitization, degerming, decontamination, bactericidal, bacteriostatic, D-value, Z-value, F-value, TDP, TDT, pasteurization, tyndallization, cold sterilization, cavitation, phenol coefficient, chemotherapy, antibiotic, selective toxicity, therapeutic index, spectrum of activity, MIC, MBC, superinfection, antimicrobial resistance.

### E. Differentiate between
1. Sterilization and disinfection. 2. Disinfectant and antiseptic. 3. Bactericidal and bacteriostatic. 4. Moist heat and dry heat. 5. Autoclave and hot air oven. 6. UV and ionizing radiation. 7. Pasteurization and sterilization. 8. Tyndallization and autoclaving. 9. Narrow- and broad-spectrum antibiotics. 10. Antibiotic and chemotherapeutic agent:

| Antibiotic | Synthetic chemotherapeutic agent |
|---|---|
| Produced by microorganisms (or semi-synthetic derivatives) | Synthesized chemically in the lab |
| Penicillin, streptomycin, tetracycline | Sulfonamides, quinolones, isoniazid, metronidazole |

11. MIC and MBC.

### F. Diagram-based questions
1. Autoclave (labelled). 2. Hot air oven. 3. Microbial death curve. 4. Targets of antibiotics in a bacterial cell. 5. Folic acid pathway with drug targets. 6. Membrane filtration unit. 7. Kirby–Bauer plate showing zones of inhibition.

### G. MCQs
1. Which kills spores? (a) Boiling (b) Pasteurization (c) Autoclaving (d) 70% alcohol
   **Answer: (c).**
2. Tyndallization is used for: (a) glassware (b) sugar/egg media (c) oils (d) plastics
   **Answer: (b).**
3. The killing agent in an autoclave is: (a) pressure (b) moist heat (temperature) (c) dry heat (d) steam pressure alone
   **Answer: (b).**
4. Glassware is best sterilized by: (a) autoclave (b) hot air oven (c) UV (d) filtration
   **Answer: (b)** (autoclave can also be used, but hot air oven keeps glassware dry).
5. Serum is sterilized by: (a) autoclaving (b) hot air oven (c) membrane filtration (d) incineration
   **Answer: (c).**
6. UV light has: (a) high penetration (b) poor penetration (c) no effect on DNA (d) causes free radicals mainly
   **Answer: (b).**
7. Phenol coefficient of 2 means the disinfectant is: (a) half as effective as phenol (b) twice as effective as phenol (c) equal to phenol (d) inactive
   **Answer: (b).**
8. Sulfonamides are analogues of: (a) NAG (b) PABA (c) folic acid (d) D-alanine
   **Answer: (b).**
9. Tetracyclines act on: (a) 50S (b) 30S (c) cell wall (d) DNA gyrase
   **Answer: (b).**
10. Penicillin acts by inhibiting: (a) protein synthesis (b) transpeptidation of peptidoglycan (c) DNA replication (d) membrane function
   **Answer: (b).**
11. Biological indicator for ionizing radiation: (a) *B. pumilus* (b) *G. stearothermophilus* (c) *E. coli* (d) *C. tetani*
   **Answer: (a).**
12. Polymyxin B acts on: (a) cell wall (b) cell membrane (c) ribosome (d) DNA
   **Answer: (b).**

### H. Commonly confused concepts
- **Pasteurization is not sterilization**; boiling is disinfection, not sterilization.
- In the autoclave, **temperature kills**, not pressure; **air must be removed**.
- **70% alcohol > 100%** alcohol.
- **UV = thymine dimers**; **ionizing = free radicals/strand breaks**.
- Membrane filters **remove** (do not kill) microbes; 0.22 µm (sterilization) vs 0.45 µm (counting).
- Tetracycline = 30S **bacteriostatic**; aminoglycosides = 30S **bactericidal**.
- **Antibiotic** originally = **microbial product**; sulfonamides are **synthetic** chemotherapeutic agents.

### I. Terms to memorize
Sterilant, disinfectant, antiseptic, germicide, sporicide, bacteriostatic, D-value, Z-value, F₀, 12-D concept, holding time, latent heat, Browne's tube, Bowie–Dick tape, *G. stearothermophilus*, *B. atrophaeus*, *B. pumilus*, inspissator, tyndallization, HTST, UHT, phosphatase test, thymine dimer, photoreactivation, cobalt-60, Radura, cavitation, HEPA, membrane filter, formalin, glutaraldehyde, Lysol, Dettol, hypochlorous acid, povidone-iodine, oligodynamic action, QAC, chlorhexidine, peracetic acid, ethylene oxide, phenol coefficient, Rideal–Walker, Chick–Martin, Kelsey–Sykes, selective toxicity, therapeutic index, PBP, β-lactamase, MRSA, MIC, MBC, Kirby–Bauer, E-test.
