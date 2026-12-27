# Contradiction report: etcs

75 requirements from 1 documents. Qwen read the requirements in 5 topic groups (3 times each); with the other sources this gave 107 candidate pairs. gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 19:30.

**32 contradictions found** (7 confirmed, 25 likely); 0 more worth a look

### 1. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "ETCS shall be compatible with existing national systems listed in the CCS TSI such that it does not interfere with the national systems and is not interfered with by the national systems."  
  *etcs-requirements.md, line 7 (etcs-requirements:9)*
- Why: Proposed in 3 of 3 readings of its topic group ("compatibility vs incompatibility"). Verifier (gpt-oss): R1 forbids compatibility while R2 requires it. Text rule both_prohibit: both forbid it. Text rule subset: one is a narrower copy of the other.

### 2. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS is required to be functional to a maximum train speed of 600 km/h."  
  *etcs-requirements.md, line 19 (etcs-requirements:23)*
- "ETCS shall only be functional up to a maximum train speed of 100 km/h."  
  *etcs-requirements.md, line 38 (etcs-requirements:44)*
- Why: Proposed in 3 of 3 readings of its topic group ("different values for the same thing (600 km/h vs 100 km/h)"), near-identical sentences. Verifier (gpt-oss): R1 and R2 conflict.

### 3. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 24 (etcs-requirements:29)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Why: Proposed in 3 of 3 readings of its topic group ("one demands providing info at all speeds vs the other forbids providing info above 400 km/h"), near-identical sentences. Verifier (gpt-oss): R2 restricts the provision of information to only speeds below 400 km/h, which contradicts the unconditional provision required by R1.

### 4. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall provide the driver with information to allow him to drive the train safely."  
  *etcs-requirements.md, line 25 (etcs-requirements:31)*
- "ETCS shall only provide the driver with information to allow him to drive the train safely if the train speed is below 400 km/h."  
  *etcs-requirements.md, line 62 (etcs-requirements:72)*
- Why: Proposed in 2 of 3 readings of its topic group ("one demands providing info at all speeds vs the other forbids providing info above 400 km/h"), near-identical sentences. Verifier (gpt-oss): R2 restricts the provision of information to only speeds below 400 km/h, which contradicts the unconditional provision required by R1.

### 5. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 46 (etcs-requirements:53)*
- Why: Proposed in 2 of 3 readings of its topic group ("one forbids supervising movements vs the other demands supervising movements"). Verifier (gpt-oss): Both rules refer to the same ETCS system and can be satisfied together.

### 6. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to one or more levels for which it is not equipped, ETCS shall initiate a brake application."  
  *etcs-requirements.md, line 31 (etcs-requirements:37)*
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped."  
  *etcs-requirements.md, line 32 (etcs-requirements:38)*
- Why: Proposed in 2 of 3 readings of its topic group ("one demands braking vs the other demands switching to highest level"). Verifier (gpt-oss): Both rules refer to the same subject (level transition) and can be satisfied together by first switching to the highest equipped level and then applying a brake if that level is not equipped.

### 7. ✓ CONFIRMED: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped."  
  *etcs-requirements.md, line 32 (etcs-requirements:38)*
- "If an ETCS equipped train passes a level transition to one or more levels for which it is not equipped, ETCS shall initiate a brake application."  
  *etcs-requirements.md, line 34 (etcs-requirements:40)*
- Why: Proposed in 2 of 3 readings of its topic group ("one demands braking vs the other demands switching to highest level"). Verifier (gpt-oss): The two rules cannot be satisfied simultaneously because one requires a brake when the train is not equipped for a level, while the other requires a level change when it is equipped for a level, and b.

### 8. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise train or shunting movements."  
  *etcs-requirements.md, line 26 (etcs-requirements:32)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 46 (etcs-requirements:53)*
- Why: Proposed in 3 of 3 readings of its topic group ("one forbids supervising movements vs the other demands supervising movements"), near-identical sentences. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 9. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise train or shunting movements."  
  *etcs-requirements.md, line 26 (etcs-requirements:32)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 54 (etcs-requirements:63)*
- Why: Proposed in 2 of 3 readings of its topic group ("one forbids supervising movements vs the other demands supervising movements"), near-identical sentences. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 10. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "In case the transition has to be acknowledged and the driver fails to acknowledge as required, the ETCS shall initiate a brake application"  
  *etcs-requirements.md, line 12 (etcs-requirements:14)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Why: Proposed in 1 of 3 readings of its topic group ("Driver fails to acknowledge as required implies a requirement for acknowledgment vs ETCS shall not require the driver to acknowledge any level transitions"). Verifier (gpt-oss): R1 requires driver acknowledgement, while R2 forbids it.

### 11. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "In case the transition has to be acknowledged and the driver fails to acknowledge as required, the ETCS shall initiate a brake application"  
  *etcs-requirements.md, line 21 (etcs-requirements:25)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Why: Proposed in 1 of 3 readings of its topic group ("demands brake if fail to acknowledge (6) versus forbids requiring acknowledgment (11)"). Verifier (gpt-oss): R1 requires driver acknowledgement, while R2 forbids it.

### 12. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Default values shall be harmonised values, permanently stored in all ERTMS/ETCS on board equipment."  
  *etcs-requirements.md, line 25 (etcs-requirements:30)*
- "national values received from the trackside shall be valid only for a limited time, after which they will be automatically deleted from the onboard equipment."  
  *etcs-requirements.md, line 64 (etcs-requirements:74)*
- Why: Proposed in 1 of 3 readings of its topic group ("limit versus rule that goes beyond it"). Verifier (gpt-oss): Permanent storage conflicts with timed deletion.

### 13. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 54 (etcs-requirements:63)*
- Why: Proposed in 1 of 3 readings of its topic group ("one forbids supervising movements vs the other demands supervising movements"). Verifier (gpt-oss): Both rules refer to the same ETCS system and can be satisfied together.

### 14. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Default values shall be harmonised values, permanently stored in all ERTMS/ETCS on board equipment."  
  *etcs-requirements.md, line 30 (etcs-requirements:36)*
- "national values received from the trackside shall be valid only for a limited time, after which they will be automatically deleted from the onboard equipment."  
  *etcs-requirements.md, line 64 (etcs-requirements:74)*
- Why: Proposed in 1 of 3 readings of its topic group ("limit versus rule that goes beyond it"). Verifier (gpt-oss): Permanent storage conflicts with timed deletion.

### 15. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to one or more levels for which it is not equipped, ETCS shall initiate a brake application."  
  *etcs-requirements.md, line 31 (etcs-requirements:37)*
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped"  
  *etcs-requirements.md, line 47 (etcs-requirements:54)*
- Why: Proposed in 1 of 3 readings of its topic group ("one demands braking vs the other demands switching to highest level"). Verifier (gpt-oss): R1 requires braking when any level is not equipped, while R2 requires switching to the highest level when multiple levels are present, which cannot be satisfied simultaneously.

### 16. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to one or more levels for which it is not equipped, ETCS shall initiate a brake application."  
  *etcs-requirements.md, line 34 (etcs-requirements:40)*
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped"  
  *etcs-requirements.md, line 47 (etcs-requirements:54)*
- Why: Proposed in 1 of 3 readings of its topic group ("one demands braking vs the other demands switching to highest level"). Verifier (gpt-oss): R1 requires braking when any level is not equipped, while R2 requires switching to the highest level when multiple levels are present, which cannot be satisfied simultaneously.

### 17. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Once received onboard the national values shall remain valid even if the onboard equipment is switched off."  
  *etcs-requirements.md, line 37 (etcs-requirements:43)*
- "national values received from the trackside shall be valid only for a limited time, after which they will be automatically deleted from the onboard equipment."  
  *etcs-requirements.md, line 64 (etcs-requirements:74)*
- Why: Proposed in 1 of 3 readings of its topic group ("limit versus rule that goes beyond it"). Verifier (gpt-oss): R1 requires values to stay valid indefinitely, while R2 requires them to be deleted after a limited time, which cannot both be satisfied simultaneously.

### 18. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 13 (etcs-requirements:15)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): R1 forbids continuous transmission info while R2 requires it.

### 19. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "Basic track to train and train to track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 4 (etcs-requirements:3)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): R1 forbids continuous transmission info while R2 requires it.

### 20. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be required to provide any track-to-train or train-to-track information via continuous transmission media, i.e. radio."  
  *etcs-requirements.md, line 11 (etcs-requirements:13)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R1 forbids radio transmission while R2 requires it.

### 21. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be compatible with any national systems listed in the CCS TSI."  
  *etcs-requirements.md, line 14 (etcs-requirements:17)*
- "ETCS shall only be compatible with national systems listed in the CCS TSI if those systems are also equipped with ETCS."  
  *etcs-requirements.md, line 59 (etcs-requirements:69)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): R1 forbids all listed systems, while R2 allows those that also have ETCS, so no system can satisfy both.

### 22. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise shunting movements."  
  *etcs-requirements.md, line 20 (etcs-requirements:24)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 46 (etcs-requirements:53)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 23. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall not be able to supervise shunting movements."  
  *etcs-requirements.md, line 20 (etcs-requirements:24)*
- "ETCS shall be able to supervise train and shunting movements."  
  *etcs-requirements.md, line 54 (etcs-requirements:63)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 24. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 27 (etcs-requirements:33)*
- "ETCS shall allow for manual speed control by the driver at all times, regardless of the maximum train speed."  
  *etcs-requirements.md, line 29 (etcs-requirements:35)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): The two requirements address different aspects of the system and do not conflict.

### 25. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "ETCS shall allow for manual speed control by the driver at all times, regardless of the maximum train speed."  
  *etcs-requirements.md, line 29 (etcs-requirements:35)*
- "ETCS active for limited train control function; trackside not fitted with any train control system or fitted with a train control system for which no STM is available onboard."  
  *etcs-requirements.md, line 58 (etcs-requirements:68)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R1 requires manual speed control at all times, while R2 limits ETCS to a limited train control function, making the two requirements mutually exclusive.

### 26. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped."  
  *etcs-requirements.md, line 32 (etcs-requirements:38)*
- "The ETCS onboard equipment shall automatically switch to the lowest level available on a line, even if it is not equipped for that level."  
  *etcs-requirements.md, line 44 (etcs-requirements:50)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R1 requires switching to the highest level, while R2 requires switching to the lowest level, which cannot both be satisfied simultaneously.

### 27. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Once received onboard the national values shall remain valid even if the onboard equipment is switched off."  
  *etcs-requirements.md, line 42 (etcs-requirements:48)*
- "national values received from the trackside shall be valid only for a limited time, after which they will be automatically deleted from the onboard equipment."  
  *etcs-requirements.md, line 64 (etcs-requirements:74)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R1 requires values to stay valid indefinitely, while R2 requires them to be deleted after a limited time, which cannot both be satisfied simultaneously.

### 28. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "The driver shall acknowledge the level transitions, if requested from trackside."  
  *etcs-requirements.md, line 5 (etcs-requirements:5)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): Both rules contradict on the same subject: one requires acknowledgment, the other forbids it.

### 29. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "The ETCS onboard equipment shall automatically switch to the lowest level available on a line, even if it is not equipped for that level."  
  *etcs-requirements.md, line 44 (etcs-requirements:50)*
- "If an ETCS equipped train passes a level transition to a line fitted with more than one level, the onboard shall switch to the highest level, according to the priority given by trackside, for which it is equipped"  
  *etcs-requirements.md, line 47 (etcs-requirements:54)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R1 requires switching to the lowest level, while R2 requires switching to the highest level, which cannot be satisfied simultaneously.

### 30. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 45 (etcs-requirements:51)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R2 forbids balises, conflicting with R1.

### 31. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "The driver shall acknowledge the level transitions, if requested from trackside."  
  *etcs-requirements.md, line 48 (etcs-requirements:55)*
- "ETCS shall not require the driver to acknowledge any level transitions, even if requested from trackside."  
  *etcs-requirements.md, line 53 (etcs-requirements:62)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): Both rules contradict on the same subject: one requires acknowledgment, the other forbids it.

### 32. LIKELY: etcs-requirements.md ↔ etcs-requirements.md
- "Basic track to train information via intermittent transmission media, e.g. balises."  
  *etcs-requirements.md, line 56 (etcs-requirements:65)*
- "Basic track to train information shall only be provided via radio and not via balises."  
  *etcs-requirements.md, line 57 (etcs-requirements:67)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R2 forbids balises, conflicting with R1.
