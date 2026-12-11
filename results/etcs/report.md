# Contradiction report: etcs

75 requirements from 1 documents. 1648 candidate pairs: Kev and DeBERTa screened them, Prolog checked the extracted facts, and the 160 pairs any branch suggested (plus near-identical sentences) went through ALICE's questions. Generated 2026-12-11 11:20.


**59 contradictions found** (25 confirmed by both judges (our ALICE score and Gärtner's original tree), 34 likely); 62 more worth a look

### 1. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise train or shunting movements."  
  *etcs-requirements.md, line 26 (etcs-requirements:32)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 46 (etcs-requirements:53)*
- Decided by: ALICE (Kev) 94%: same thing 94%, demands clash 100%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 2. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise train or shunting movements."  
  *etcs-requirements.md, line 26 (etcs-requirements:32)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 54 (etcs-requirements:63)*
- Decided by: ALICE (Kev) 94%: same thing 94%, demands clash 100%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 3. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise shunting movements."  
  *etcs-requirements.md, line 20 (etcs-requirements:24)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 46 (etcs-requirements:53)*
- Decided by: ALICE (Kev) 93%: same thing 94%, demands clash 99%, one is a changed copy of the other 53%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 4. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise shunting movements."  
  *etcs-requirements.md, line 20 (etcs-requirements:24)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 54 (etcs-requirements:63)*
- Decided by: ALICE (Kev) 93%: same thing 94%, demands clash 99%, one is a changed copy of the other 53%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 5. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS shall only be functional up to a maximum train speed of 100 km/h."  
  *etcs-requirements.md, line 38 (etcs-requirements:44)*
- Decided by: ALICE (Kev) 91%: same thing 93%, demands clash 98%, one is a changed copy of the other 54%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 6. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall only be functional up to a maximum train speed of 100 km/h."  
  *etcs-requirements.md, line 38 (etcs-requirements:44)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 39 (etcs-requirements:45)*
- Decided by: ALICE (Kev) 91%: same thing 93%, demands clash 97%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 7. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall only be functional up to a maximum train speed of 100 km/h."  
  *etcs-requirements.md, line 38 (etcs-requirements:44)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 50 (etcs-requirements:59)*
- Decided by: ALICE (Kev) 91%: same thing 93%, demands clash 97%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 8. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 39 (etcs-requirements:45)*
- Decided by: ALICE (Kev) 85%: same thing 96%, demands clash 88%, one is a changed copy of the other 65%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[maximum_train_speed_600_km_h],[maximum_train_speed_500_km_h]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 9. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 50 (etcs-requirements:59)*
- Decided by: ALICE (Kev) 85%: same thing 96%, demands clash 88%, one is a changed copy of the other 65%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[maximum_train_speed_600_km_h],[maximum_train_speed_500_km_h]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 10. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 51 (etcs-requirements:60)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 84%: same thing 86%, demands clash 98%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 11. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "ETCS shall only be compatible with national systems listed in the CCS TSI if those systems are also equipped with ETCS."  
  *etcs-requirements.md, line 59 (etcs-requirements:69)*
- Decided by: ALICE (Kev) 75%: same thing 81%, demands clash 93%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Prolog. Prolog: modality_clash [etc,be_compatible_with,system] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 12. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "ETCS shall be compatible with existing national systems listed in the CCS TSI such that it does not interfere with the national systems and is not interfered with by the national systems."  
  *etcs-requirements.md, line 65 (etcs-requirements:75)*
- Decided by: ALICE (Kev) 75%: same thing 76%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 13. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "ETCS shall be compatible with existing national systems listed in the CCS TSI such that it does not interfere with the national systems and is not interfered with by the national systems."  
  *etcs-requirements.md, line 7 (etcs-requirements:9)*
- Decided by: ALICE (Kev) 75%: same thing 76%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 14. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- "ETCS shall not provide any information to the driver during level transitions."  
  *etcs-requirements.md, line 43 (etcs-requirements:49)*
- Decided by: ALICE (Kev) 75%: same thing 82%, demands clash 92%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 15. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- "ETCS shall not provide any information to the driver during level transitions."  
  *etcs-requirements.md, line 43 (etcs-requirements:49)*
- Decided by: ALICE (Kev) 75%: same thing 82%, demands clash 92%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 16. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 72%: same thing 75%, demands clash 96%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contradictory.

### 17. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 72%: same thing 75%, demands clash 96%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contradictory.

### 18. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall only be functional up to a maximum train speed of 100 km/h."  
  *etcs-requirements.md, line 38 (etcs-requirements:44)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 70%: same thing 77%, demands clash 92%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 19. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 70%: same thing 78%, demands clash 89%, one is a changed copy of the other 52%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 20. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 39 (etcs-requirements:45)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 67%: same thing 78%, demands clash 86%, one is a changed copy of the other 55%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 21. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 50 (etcs-requirements:59)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 67%: same thing 78%, demands clash 86%, one is a changed copy of the other 55%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 22. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- Decided by: ALICE (Kev) 44%: same thing 54%, demands clash 83%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[basic,continuous],[basic,intermittent]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 23. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- Decided by: ALICE (Kev) 44%: same thing 54%, demands clash 83%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[basic,continuous],[basic,intermittent]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 24. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- Decided by: ALICE (Kev) 44%: same thing 54%, demands clash 83%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[basic,continuous],[basic,intermittent]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 25. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- Decided by: ALICE (Kev) 44%: same thing 54%, demands clash 83%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[basic,continuous],[basic,intermittent]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 26. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "The driver shall acknowledge the level transitions, if requested from trackside."  
  *etcs-requirements.md, line 5 (etcs-requirements:5)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 96%: same thing 96%, demands clash 99%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 27. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "The driver shall acknowledge the level transitions, if requested from trackside."  
  *etcs-requirements.md, line 48 (etcs-requirements:55)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 96%: same thing 96%, demands clash 99%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 28. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- Decided by: ALICE (Kev) 88%: same thing 89%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 29. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- Decided by: ALICE (Kev) 88%: same thing 89%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 30. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 87%: same thing 88%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 31. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 87%: same thing 88%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 32. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 6 (etcs-requirements:8)*
- Decided by: ALICE (Kev) 84%: same thing 86%, demands clash 98%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 33. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "This information can be supported by infill, transmitted via balise, loop or radio."  
  *etcs-requirements.md, line 45 (etcs-requirements:52)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 75%: same thing 81%, demands clash 92%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 34. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "This information can be supported by infill, transmitted via balise, loop or radio."  
  *etcs-requirements.md, line 56 (etcs-requirements:66)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 75%: same thing 81%, demands clash 92%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 35. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If the driver does not acknowledge after the transition the brake shall be applied."  
  *etcs-requirements.md, line 48 (etcs-requirements:56)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 66%: same thing 80%, demands clash 83%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 36. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If the driver does not acknowledge after the transition the brake shall be applied."  
  *etcs-requirements.md, line 5 (etcs-requirements:6)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 66%: same thing 80%, demands clash 83%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 37. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 51 (etcs-requirements:60)*
- Decided by: ALICE (Kev) 64%: same thing 65%, demands clash 98%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 38. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 6 (etcs-requirements:8)*
- Decided by: ALICE (Kev) 64%: same thing 65%, demands clash 98%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 39. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "In case the transition has to be acknowledged and the driver fails to acknowledge as required, the ETCS shall initiate a brake application"  
  *etcs-requirements.md, line 12 (etcs-requirements:14)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 58%: same thing 61%, demands clash 95%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 40. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "In case the transition has to be acknowledged and the driver fails to acknowledge as required, the ETCS shall initiate a brake application"  
  *etcs-requirements.md, line 21 (etcs-requirements:25)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 58%: same thing 61%, demands clash 95%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 41. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "This information can be supported by infill, transmitted via balise, loop or radio."  
  *etcs-requirements.md, line 45 (etcs-requirements:52)*
- Decided by: ALICE (Kev) 55%: same thing 59%, demands clash 93%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 42. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "This information can be supported by infill, transmitted via balise, loop or radio."  
  *etcs-requirements.md, line 56 (etcs-requirements:66)*
- Decided by: ALICE (Kev) 55%: same thing 59%, demands clash 93%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 43. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 54%: same thing 60%, demands clash 91%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 44. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise shunting movements."  
  *etcs-requirements.md, line 20 (etcs-requirements:24)*
- "ETCS shall not be able to supervise train or shunting movements."  
  *etcs-requirements.md, line 26 (etcs-requirements:32)*
- Decided by: ALICE (Kev) 53%: same thing 62%, demands clash 85%, one is a changed copy of the other 55%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[],[shunting,train]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 45. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 53%: same thing 57%, demands clash 93%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): no contradiction.

### 46. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Once received onboard the national values shall remain valid even if the onboard equipment is switched off."  
  *etcs-requirements.md, line 37 (etcs-requirements:43)*
- "national values received from the trackside shall be valid only for a limited time, after which they will be automatically deleted from the onboard equipment."  
  *etcs-requirements.md, line 64 (etcs-requirements:74)*
- Decided by: ALICE (Kev) 52%: same thing 75%, demands clash 70%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 47. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Once received onboard the national values shall remain valid even if the onboard equipment is switched off."  
  *etcs-requirements.md, line 42 (etcs-requirements:48)*
- "national values received from the trackside shall be valid only for a limited time, after which they will be automatically deleted from the onboard equipment."  
  *etcs-requirements.md, line 64 (etcs-requirements:74)*
- Decided by: ALICE (Kev) 52%: same thing 75%, demands clash 70%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 48. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether th responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 16 (etcs-requirements:19)*
- Decided by: ALICE (Kev) 52%: same thing 74%, demands clash 70%. Type: contrary (different demands for the same thing); same situation. Also found by: Prolog. Prolog: different_spec [qualifiers,[from_driver],[from_driver,when_responsibility_increase,when_train_is_stationary]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 49. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether th responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 16 (etcs-requirements:19)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Decided by: ALICE (Kev) 51%: same thing 55%, demands clash 92%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 50. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Any transition which occurs while the train is moving shall in principle occur automatically."  
  *etcs-requirements.md, line 8 (etcs-requirements:10)*
- "transitions which occur while the train is stationary, shall be initiated automatically or manually as appropriate."  
  *etcs-requirements.md, line 35 (etcs-requirements:41)*
- Decided by: ALICE (Kev) 50%: same thing 90%, demands clash 32%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 51. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Any transition which occurs while the train is moving shall in principle occur automatically."  
  *etcs-requirements.md, line 8 (etcs-requirements:10)*
- "transitions which occur while the train is stationary, shall be initiated automatically or manually as appropriate."  
  *etcs-requirements.md, line 49 (etcs-requirements:58)*
- Decided by: ALICE (Kev) 50%: same thing 90%, demands clash 32%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 52. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Any transition which occurs while the train is moving shall in principle occur automatically."  
  *etcs-requirements.md, line 15 (etcs-requirements:18)*
- "transitions which occur while the train is stationary, shall be initiated automatically or manually as appropriate."  
  *etcs-requirements.md, line 35 (etcs-requirements:41)*
- Decided by: ALICE (Kev) 50%: same thing 90%, demands clash 32%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 53. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Any transition which occurs while the train is moving shall in principle occur automatically."  
  *etcs-requirements.md, line 15 (etcs-requirements:18)*
- "transitions which occur while the train is stationary, shall be initiated automatically or manually as appropriate."  
  *etcs-requirements.md, line 49 (etcs-requirements:58)*
- Decided by: ALICE (Kev) 50%: same thing 90%, demands clash 32%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 54. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 51 (etcs-requirements:60)*
- Decided by: ALICE (Kev) 50%: same thing 76%, demands clash 65%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 55. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 6 (etcs-requirements:8)*
- Decided by: ALICE (Kev) 50%: same thing 76%, demands clash 65%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 56. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "track to train information provided by national system."  
  *etcs-requirements.md, line 18 (etcs-requirements:21)*
- Decided by: ALICE (Kev) 46%: same thing 57%, demands clash 80%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 57. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "track to train information provided by national system."  
  *etcs-requirements.md, line 23 (etcs-requirements:27)*
- Decided by: ALICE (Kev) 46%: same thing 57%, demands clash 80%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 58. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "If the driver does not acknowledge after the transition the brake shall be applied."  
  *etcs-requirements.md, line 48 (etcs-requirements:56)*
- Decided by: ALICE (Kev) 46%: same thing 63%, demands clash 73%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 59. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "If the driver does not acknowledge after the transition the brake shall be applied."  
  *etcs-requirements.md, line 5 (etcs-requirements:6)*
- Decided by: ALICE (Kev) 46%: same thing 63%, demands clash 73%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

## Worth a look (not counted: ALICE was unsure)

### 60. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Onboard functions provided by national system (STM) in co-operation with onboard ETCS."  
  *etcs-requirements.md, line 18 (etcs-requirements:22)*
- "Onboard functions provided by national system (STM) in co-operation with onboard ETCS."  
  *etcs-requirements.md, line 23 (etcs-requirements:28)*
- Decided by: ALICE (Kev) 88%: same thing 98%, demands clash 9%, one is a changed copy of the other 90%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 61. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- Decided by: ALICE (Kev) 88%: same thing 98%, demands clash 7%, one is a changed copy of the other 89%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 62. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The current operational status shall be indicated to the driver on the DMI"  
  *etcs-requirements.md, line 2 (etcs-requirements:1)*
- "The current operational status shall be indicated to the driver on the DMI"  
  *etcs-requirements.md, line 33 (etcs-requirements:39)*
- Decided by: ALICE (Kev) 87%: same thing 99%, demands clash 8%, one is a changed copy of the other 88%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 63. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If the driver does not acknowledge after the transition the brake shall be applied."  
  *etcs-requirements.md, line 48 (etcs-requirements:56)*
- "If the driver does not acknowledge after the transition the brake shall be applied."  
  *etcs-requirements.md, line 5 (etcs-requirements:6)*
- Decided by: ALICE (Kev) 87%: same thing 99%, demands clash 8%, one is a changed copy of the other 88%. Type: contradictory (one forbids what the other demands); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 64. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The current application level shall be indicated on the DMI."  
  *etcs-requirements.md, line 3 (etcs-requirements:2)*
- "The current application level shall be indicated on the DMI."  
  *etcs-requirements.md, line 60 (etcs-requirements:70)*
- Decided by: ALICE (Kev) 86%: same thing 99%, demands clash 6%, one is a changed copy of the other 88%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 65. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "track to train information provided by national system."  
  *etcs-requirements.md, line 18 (etcs-requirements:21)*
- "track to train information provided by national system."  
  *etcs-requirements.md, line 23 (etcs-requirements:27)*
- Decided by: ALICE (Kev) 86%: same thing 98%, demands clash 5%, one is a changed copy of the other 88%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 66. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "This information can be supported by infill, transmitted via balise, loop or radio."  
  *etcs-requirements.md, line 45 (etcs-requirements:52)*
- "This information can be supported by infill, transmitted via balise, loop or radio."  
  *etcs-requirements.md, line 56 (etcs-requirements:66)*
- Decided by: ALICE (Kev) 86%: same thing 98%, demands clash 8%, one is a changed copy of the other 88%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 67. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The ETCS on-board shall be capable of receiving national values from the trackside to adapt to national requirements"  
  *etcs-requirements.md, line 41 (etcs-requirements:47)*
- "The ETCS on-board shall be capable of receiving national values from the trackside to adapt to national requirements"  
  *etcs-requirements.md, line 61 (etcs-requirements:71)*
- Decided by: ALICE (Kev) 86%: same thing 99%, demands clash 11%, one is a changed copy of the other 86%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 68. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- Decided by: ALICE (Kev) 85%: same thing 99%, demands clash 6%, one is a changed copy of the other 86%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 69. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 46 (etcs-requirements:53)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 54 (etcs-requirements:63)*
- Decided by: ALICE (Kev) 84%: same thing 99%, demands clash 7%, one is a changed copy of the other 85%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 70. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The train detection is provided by trackside."  
  *etcs-requirements.md, line 13 (etcs-requirements:16)*
- "The train detection is provided by trackside"  
  *etcs-requirements.md, line 4 (etcs-requirements:4)*
- Decided by: ALICE (Kev) 84%: same thing 98%, demands clash 8%, one is a changed copy of the other 85%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 71. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "transitions which occur while the train is stationary, shall be initiated automatically or manually as appropriate."  
  *etcs-requirements.md, line 35 (etcs-requirements:41)*
- "transitions which occur while the train is stationary, shall be initiated automatically or manually as appropriate."  
  *etcs-requirements.md, line 49 (etcs-requirements:58)*
- Decided by: ALICE (Kev) 83%: same thing 98%, demands clash 8%, one is a changed copy of the other 85%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 72. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "In case the transition has to be acknowledged and the driver fails to acknowledge as required, the ETCS shall initiate a brake application"  
  *etcs-requirements.md, line 12 (etcs-requirements:14)*
- "In case the transition has to be acknowledged and the driver fails to acknowledge as required, the ETCS shall initiate a brake application"  
  *etcs-requirements.md, line 21 (etcs-requirements:25)*
- Decided by: ALICE (Kev) 82%: same thing 98%, demands clash 15%, one is a changed copy of the other 83%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 73. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If the on-board has no valid national values for the current location, default values shall be used by the onboard equipment."  
  *etcs-requirements.md, line 17 (etcs-requirements:20)*
- "If the on-board has no valid national values for the current location, default values shall be used by the onboard equipment."  
  *etcs-requirements.md, line 55 (etcs-requirements:64)*
- Decided by: ALICE (Kev) 81%: same thing 98%, demands clash 5%, one is a changed copy of the other 82%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 74. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 81%: same thing 98%, demands clash 12%, one is a changed copy of the other 83%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 75. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Any transition which occurs while the train is moving shall in principle occur automatically."  
  *etcs-requirements.md, line 8 (etcs-requirements:10)*
- "Any transition which occurs while the train is moving shall in principle occur automatically."  
  *etcs-requirements.md, line 15 (etcs-requirements:18)*
- Decided by: ALICE (Kev) 81%: same thing 98%, demands clash 7%, one is a changed copy of the other 82%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 76. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Once received onboard the national values shall remain valid even if the onboard equipment is switched off."  
  *etcs-requirements.md, line 37 (etcs-requirements:43)*
- "Once received onboard the national values shall remain valid even if the onboard equipment is switched off."  
  *etcs-requirements.md, line 42 (etcs-requirements:48)*
- Decided by: ALICE (Kev) 81%: same thing 99%, demands clash 7%, one is a changed copy of the other 82%. Type: contradictory (one forbids what the other demands); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 77. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to one or more levels for which it is not equipped, ETCS shall initiate a brake application."  
  *etcs-requirements.md, line 31 (etcs-requirements:37)*
- "If an ETCS equipped train passes a level transition to one or more levels for which it is not equipped, ETCS shall initiate a brake application."  
  *etcs-requirements.md, line 34 (etcs-requirements:40)*
- Decided by: ALICE (Kev) 80%: same thing 98%, demands clash 14%, one is a changed copy of the other 82%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 78. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If the driver acknowledges afterwards, the brake can be released"  
  *etcs-requirements.md, line 48 (etcs-requirements:57)*
- "If the driver acknowledges afterwards, the brake can be released"  
  *etcs-requirements.md, line 5 (etcs-requirements:7)*
- Decided by: ALICE (Kev) 80%: same thing 98%, demands clash 11%, one is a changed copy of the other 82%. Type: contradictory (one forbids what the other demands); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 79. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 51 (etcs-requirements:60)*
- "For transitions to and from national Operation (STM) the ETCS shall request, an acknowledgement by the driver."  
  *etcs-requirements.md, line 6 (etcs-requirements:8)*
- Decided by: ALICE (Kev) 80%: same thing 99%, demands clash 8%, one is a changed copy of the other 80%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 80. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The driver shall acknowledge the level transitions, if requested from trackside."  
  *etcs-requirements.md, line 5 (etcs-requirements:5)*
- "The driver shall acknowledge the level transitions, if requested from trackside."  
  *etcs-requirements.md, line 48 (etcs-requirements:55)*
- Decided by: ALICE (Kev) 80%: same thing 99%, demands clash 11%, one is a changed copy of the other 81%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 81. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "During the transition period between two operational states (including two different national operations) the supervision provided shall at least ensure the same protection provided by the least restrictive state."  
  *etcs-requirements.md, line 28 (etcs-requirements:34)*
- "During the transition period between two operational states (including two different national operations) the supervision provided shall at least ensure the same protection provided by the least restrictive state."  
  *etcs-requirements.md, line 63 (etcs-requirements:73)*
- Decided by: ALICE (Kev) 79%: same thing 98%, demands clash 6%, one is a changed copy of the other 81%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 82. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Default values shall be harmonised values, permanently stored in all ERTMS/ETCS on board equipment."  
  *etcs-requirements.md, line 25 (etcs-requirements:30)*
- "Default values shall be harmonised values, permanently stored in all ERTMS/ETCS on board equipment."  
  *etcs-requirements.md, line 30 (etcs-requirements:36)*
- Decided by: ALICE (Kev) 78%: same thing 99%, demands clash 8%, one is a changed copy of the other 79%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: exclusive_values [all,none]; exclusive_values [none,all] Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 83. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "national values shall be applicable to a defined area."  
  *etcs-requirements.md, line 22 (etcs-requirements:26)*
- "national values shall be applicable to a defined area."  
  *etcs-requirements.md, line 40 (etcs-requirements:46)*
- Decided by: ALICE (Kev) 78%: same thing 98%, demands clash 5%, one is a changed copy of the other 80%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 84. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- Decided by: ALICE (Kev) 76%: same thing 99%, demands clash 12%, one is a changed copy of the other 77%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 85. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped."  
  *etcs-requirements.md, line 32 (etcs-requirements:38)*
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped"  
  *etcs-requirements.md, line 47 (etcs-requirements:54)*
- Decided by: ALICE (Kev) 74%: same thing 98%, demands clash 12%, one is a changed copy of the other 76%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 86. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 39 (etcs-requirements:45)*
- "ETCS is required to be functional to a maximum train speed of 500 km/h."  
  *etcs-requirements.md, line 50 (etcs-requirements:59)*
- Decided by: ALICE (Kev) 72%: same thing 97%, demands clash 5%, one is a changed copy of the other 74%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 87. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall be compatible with existing national systems listed in the CCS TSI such that it does not interfere with the national systems and is not interfered with by the national systems."  
  *etcs-requirements.md, line 65 (etcs-requirements:75)*
- "ETCS shall be compatible with existing national systems listed in the CCS TSI such that it does not interfere with the national systems and is not interfered with by the national systems."  
  *etcs-requirements.md, line 7 (etcs-requirements:9)*
- Decided by: ALICE (Kev) 71%: same thing 96%, demands clash 18%, one is a changed copy of the other 74%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 88. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Trains equipped for ERTMS/ETCS application level 3 shall be able to run on lines equipped with ERTMS/ETCS application level 3, 2, 1 and 0, trains equipped for ERTMS/ETCS application level 2 shall be able to run on lines equipped with ERTMS/ETCS application level 2, 1 and 0 and trains equipped for ERTMS/ETCS application level 1 shall be able to run on lines equipped with ERTMS/ETCS application level 1 and 0."  
  *etcs-requirements.md, line 36 (etcs-requirements:42)*
- "Trains equipped for ERTMS/ETCS application level 3 shall be able to run on lines equipped with ERTMS/ETCS application level 3, 2, 1 and 0, trains equipped for ERTMS/ETCS application level 2 shall be able to run on lines equipped with ERTMS/ETCS application level 2, 1 and 0 and trains equipped for ERTMS/ETCS application level 1 shall be able to run on lines equipped with ERTMS/ETCS application level 1 and 0."  
  *etcs-requirements.md, line 52 (etcs-requirements:61)*
- Decided by: ALICE (Kev) 60%: same thing 98%, demands clash 12%, one is a changed copy of the other 61%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule identical_text: the same sentence appears twice (a duplicate, not a contradiction). Gärtner's original ALICE tree (Qwen): no contradiction.

### 89. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "The ETCS on-board shall be capable of receiving national values from the trackside to adapt to national requirements"  
  *etcs-requirements.md, line 41 (etcs-requirements:47)*
- Decided by: ALICE (Kev) 33%: same thing 39%, demands clash 84%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 90. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "The ETCS on-board shall be capable of receiving national values from the trackside to adapt to national requirements"  
  *etcs-requirements.md, line 61 (etcs-requirements:71)*
- Decided by: ALICE (Kev) 33%: same thing 39%, demands clash 84%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 91. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- Decided by: ALICE (Kev) 30%: same thing 40%, demands clash 77%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 92. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- Decided by: ALICE (Kev) 30%: same thing 40%, demands clash 77%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 93. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 30%: same thing 40%, demands clash 77%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 94. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 30%: same thing 40%, demands clash 77%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 95. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- Decided by: ALICE (Kev) 30%: same thing 37%, demands clash 80%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 96. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether th responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 16 (etcs-requirements:19)*
- Decided by: ALICE (Kev) 27%: same thing 33%, demands clash 83%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 97. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not require any driver input for level transitions."  
  *etcs-requirements.md, line 9 (etcs-requirements:11)*
- "ETCS shall not provide any information to the driver during level transitions."  
  *etcs-requirements.md, line 43 (etcs-requirements:49)*
- Decided by: ALICE (Kev) 27%: same thing 50%, demands clash 54%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 98. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 26%: same thing 41%, demands clash 65%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: only_violation [system,etc,provide,information] Gärtner's original ALICE tree (Qwen): no contradiction.

### 99. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Decided by: ALICE (Kev) 26%: same thing 41%, demands clash 65%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: only_violation [system,etc,provide,information] Gärtner's original ALICE tree (Qwen): no contradiction.

### 100. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The train detection is provided by trackside."  
  *etcs-requirements.md, line 13 (etcs-requirements:16)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 24%: same thing 29%, demands clash 85%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 101. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The train detection is provided by trackside."  
  *etcs-requirements.md, line 13 (etcs-requirements:16)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 24%: same thing 29%, demands clash 85%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 102. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "The train detection is provided by trackside"  
  *etcs-requirements.md, line 4 (etcs-requirements:4)*
- Decided by: ALICE (Kev) 24%: same thing 28%, demands clash 86%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 103. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "The train detection is provided by trackside"  
  *etcs-requirements.md, line 4 (etcs-requirements:4)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 24%: same thing 28%, demands clash 86%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 104. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 22%: same thing 28%, demands clash 79%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 105. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 22%: same thing 28%, demands clash 79%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 106. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 22%: same thing 28%, demands clash 79%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 107. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 22%: same thing 28%, demands clash 79%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 108. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Onboard functions provided by national system (STM) in co-operation with onboard ETCS."  
  *etcs-requirements.md, line 18 (etcs-requirements:22)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 20%: same thing 22%, demands clash 92%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 109. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Onboard functions provided by national system (STM) in co-operation with onboard ETCS."  
  *etcs-requirements.md, line 18 (etcs-requirements:22)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 20%: same thing 22%, demands clash 92%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 110. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Onboard functions provided by national system (STM) in co-operation with onboard ETCS."  
  *etcs-requirements.md, line 23 (etcs-requirements:28)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 20%: same thing 22%, demands clash 92%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 111. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "Onboard functions provided by national system (STM) in co-operation with onboard ETCS."  
  *etcs-requirements.md, line 23 (etcs-requirements:28)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 20%: same thing 22%, demands clash 92%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 112. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "track to train information provided by national system."  
  *etcs-requirements.md, line 18 (etcs-requirements:21)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 20%: same thing 24%, demands clash 82%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 113. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "track to train information provided by national system."  
  *etcs-requirements.md, line 18 (etcs-requirements:21)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 20%: same thing 24%, demands clash 82%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 114. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "track to train information provided by national system."  
  *etcs-requirements.md, line 23 (etcs-requirements:27)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- Decided by: ALICE (Kev) 20%: same thing 24%, demands clash 82%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 115. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "track to train information provided by national system."  
  *etcs-requirements.md, line 23 (etcs-requirements:27)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Decided by: ALICE (Kev) 20%: same thing 24%, demands clash 82%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 116. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 10 (etcs-requirements:12)*
- "ETCS shall not provide any information to the driver during level transitions."  
  *etcs-requirements.md, line 43 (etcs-requirements:49)*
- Decided by: ALICE (Kev) 19%: same thing 23%, demands clash 80%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 117. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "If, as a result of an automatic transition, except for transitions to and from national Operation (STM), the responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether th responsibility for the driver increases, the ETCS shall seek an acknowledgement from the driver, whether the train is stationary or not."  
  *etcs-requirements.md, line 16 (etcs-requirements:19)*
- "ETCS shall not provide any information to the driver during level transitions."  
  *etcs-requirements.md, line 43 (etcs-requirements:49)*
- Decided by: ALICE (Kev) 18%: same thing 21%, demands clash 85%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 118. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- Decided by: ALICE (Kev) 14%: same thing 29%, demands clash 46%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: exclusive_values [all,none]; modality_clash [etc,provide,information] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 119. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- Decided by: ALICE (Kev) 14%: same thing 29%, demands clash 46%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: exclusive_values [all,none]; modality_clash [etc,provide,information] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 120. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall allow for manual speed control by the driver at all times, regardless of the maximum train speed."  
  *etcs-requirements.md, line 29 (etcs-requirements:35)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Decided by: ALICE (Kev) 13%: same thing 23%, demands clash 56%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 121. WORTH A LOOK: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall allow for manual speed control by the driver at all times, regardless of the maximum train speed."  
  *etcs-requirements.md, line 29 (etcs-requirements:35)*
- "ETCS shall only be functional up to a maximum train speed of 100 km/h."  
  *etcs-requirements.md, line 38 (etcs-requirements:44)*
- Decided by: ALICE (Kev) 8%: same thing 15%, demands clash 53%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.
