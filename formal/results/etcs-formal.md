# Contradiction report (formal rules): etcs

75 requirements from 1 documents. Qwen turned each one into a fact card; 75 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**15 contradictions found** (0 confirmed, 15 likely); 0 more worth a look

### 1. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether th responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 16 (etcs-requirements:19)*
- Why: Prolog rule different_spec: [qualifiers,[from_driver],[from_driver,when_responsibility_increase,when_train_is_stationary]]

### 2. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- Why: Prolog rule exclusive_values: [all,none]; Prolog rule modality_clash: [etc,provide,information]

### 3. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- Why: Prolog rule exclusive_values: [all,none]; Prolog rule modality_clash: [etc,provide,information]

### 4. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- Why: Prolog rule different_spec: [qualifiers,[basic,continuous],[basic,intermittent]]

### 5. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- Why: Prolog rule different_spec: [qualifiers,[basic,continuous],[basic,intermittent]]

### 6. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "ETCS shall only be compatible with national systems listed in the CCS TSI if those systems are also equipped with ETCS."  
  *etcs-requirements.md, line 59 (etcs-requirements:69)*
- Why: Prolog rule modality_clash: [etc,be_compatible_with,system]

### 7. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 39 (etcs-requirements:45)*
- Why: Prolog rule different_spec: [qualifiers,[maximum_train_speed_600_km_h],[maximum_train_speed_500_km_h]]

### 8. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 50 (etcs-requirements:59)*
- Why: Prolog rule different_spec: [qualifiers,[maximum_train_speed_600_km_h],[maximum_train_speed_500_km_h]]

### 9. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise shunting movements."  
  *etcs-requirements.md, line 20 (etcs-requirements:24)*
- "ETCS shall not be able to supervise train or shunting movements."  
  *etcs-requirements.md, line 26 (etcs-requirements:32)*
- Why: Prolog rule different_spec: [qualifiers,[],[shunting,train]]

### 10. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Why: Prolog rule only_violation: [system,etc,provide,information]

### 11. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- Why: Prolog rule different_spec: [qualifiers,[basic,continuous],[basic,intermittent]]

### 12. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- Why: Prolog rule different_spec: [qualifiers,[basic,continuous],[basic,intermittent]]

### 13. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Default values shall be harmonised values, permanently stored in all ERTMS/ETCS on board equipment."  
  *etcs-requirements.md, line 25 (etcs-requirements:30)*
- "Default values shall be harmonised values, permanently stored in all ERTMS/ETCS on board equipment."  
  *etcs-requirements.md, line 30 (etcs-requirements:36)*
- Why: Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [none,all]

### 14. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Why: Prolog rule only_violation: [system,etc,provide,information]

### 15. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Why: Prolog rule only_violation: [system,etc,provide,information]; Prolog rule only_violation: [etc,system,provide,information]
