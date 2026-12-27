# Contradiction report: worldvista

75 requirements from 1 documents. Qwen read the requirements in 7 topic groups (3 times each); with the other sources this gave 76 candidate pairs. The Kev decision model scored all 76 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 18:57.

**11 contradictions found** (3 confirmed, 8 likely); 0 more worth a look

### 1. ✓ CONFIRMED: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system's pilot program shall require a handwritten signature for medication orders."  
  *worldvista-half-requirements.md, line 11 (worldvista-half-requirements:10)*
- "The system shall require digital signatures for outpatient medication orders of schedule 2 and schedule 2n controlled substances due to DEA policy."  
  *worldvista-half-requirements.md, line 9 (worldvista-half-requirements:8)*
- Why: Proposed in 3 of 3 readings of its topic group ("pilot program requiring handwritten signatures vs general requirement for digital signatures"). Kev decision model: P(contradicts) = 0.78. Verifier (gpt-oss): The requirements apply to different subsets of orders, so they can coexist.

### 2. ✓ CONFIRMED: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall require handwritten signatures for outpatient medication orders of schedule 2 and schedule 2n controlled substances due to DEA policy."  
  *worldvista-half-requirements.md, line 8 (worldvista-half-requirements:7)*
- "The system shall require digital signatures for outpatient medication orders of schedule 2 and schedule 2n controlled substances due to DEA policy."  
  *worldvista-half-requirements.md, line 9 (worldvista-half-requirements:8)*
- Why: Proposed in 3 of 3 readings of its topic group ("requirement for handwritten signatures vs requirement for digital signatures"), near-identical sentences. Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): Both rules require different signature types.

### 3. ✓ CONFIRMED: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall not release orders to services or activated until they are signed if they require a signature."  
  *worldvista-half-requirements.md, line 75 (worldvista-half-requirements:74)*
- "The system shall have a option to release unsigned orders to services"  
  *worldvista-half-requirements.md, line 76 (worldvista-half-requirements:75)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 11 forbids releasing unsigned orders, while Requirement 12 allows an option to release them."). Kev decision model: P(contradicts) = 0.54. Verifier (gpt-oss): R1 forbids unsigned release while R2 requires an option to release unsigned orders.

### 4. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall retain notifications for a predetermined amount of time (up to 30 days), after which they may be sent to another destination, such as your MailMan surrogate or your supervisor."  
  *worldvista-half-requirements.md, line 24 (worldvista-half-requirements:23)*
- "The system shall retain notifications for a predetermined amount of time (more than 30 days), after which they may be sent to another destination, such as your MailMan surrogate or your supervisor."  
  *worldvista-half-requirements.md, line 25 (worldvista-half-requirements:24)*
- Why: Proposed in 3 of 3 readings of its topic group ("one forbids retention beyond 30 days while the other demands retention beyond 30 days"), near-identical sentences. Kev decision model: P(contradicts) = 0.90. Verifier (gpt-oss):. Text rule operator_flip: MAX vs GT.

### 5. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow physician offices to use social security numbers or medical record numbers to identify patients."  
  *worldvista-half-requirements.md, line 4 (worldvista-half-requirements:3)*
- "The system shall allow physician offices to only use social security numbers to identify patients."  
  *worldvista-half-requirements.md, line 5 (worldvista-half-requirements:4)*
- Why: Proposed in 3 of 3 readings of its topic group ("allows SSN or MRN vs only allows SSN"), near-identical sentences. Kev decision model: P(contradicts) = 0.84. Verifier (gpt-oss):. Text rule only_list: medical, or, record.

### 6. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall require a smart card reader, smart card, and a PIN to digitally sign an order."  
  *worldvista-half-requirements.md, line 65 (worldvista-half-requirements:64)*
- "The system shall require only a smart card to digitally sign an order."  
  *worldvista-half-requirements.md, line 66 (worldvista-half-requirements:65)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 7 demands a PIN for digital signing, while Requirement 8 forbids it by requiring only a smart card."), near-identical sentences. Kev decision model: P(contradicts) = 0.46. Verifier (gpt-oss):. Text rule only_list: and, pin, reader.

### 7. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall check ICD and CPT code validity as of a specified date when codes are entered, when a new code set is implemented, and whenever CACs or IRM personnel choose to run the option."  
  *worldvista-half-requirements.md, line 29 (worldvista-half-requirements:28)*
- "The system shall only check ICD code validity as of a specified date when codes are entered, when a new code set is implemented, and whenever CACs or IRM personnel choose to run the option."  
  *worldvista-half-requirements.md, line 30 (worldvista-half-requirements:29)*
- Why: Proposed in 2 of 3 readings of its topic group ("one demands checking validity in all cases while the other forbids checking validity except when codes are entered or a new set is implemented"), near-identical sentences. Kev decision model: P(contradicts) = 0.24. Verifier (gpt-oss):. Text rule only_list: cpt.

### 8. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall require most orders or documents, such as progress notes, reports, or health summaries, to have an electronic signature."  
  *worldvista-half-requirements.md, line 12 (worldvista-half-requirements:11)*
- "The system shall require only a smart card to digitally sign an order."  
  *worldvista-half-requirements.md, line 66 (worldvista-half-requirements:65)*
- Why: Proposed in 1 of 3 readings of its topic group ("require only smart card for all signatures vs require most documents to have electronic signature (possible conflict if 'electronic signature' legally implies PIN in some jurisdictions while system en"). Kev decision model: P(contradicts) = 0.33. Verifier (gpt-oss): R1 requires an electronic signature for most orders/documents, while R2 restricts the signing method to a single smart‑card approach, which cannot be satisfied simultaneously.

### 9. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall update diagnostic and procedure codes used for billing purposes so codes are applicable at the time the service was provided."  
  *worldvista-half-requirements.md, line 27 (worldvista-half-requirements:26)*
- "The system shall only update diagnostic used for billing purposes so codes are applicable at the time the service was provided."  
  *worldvista-half-requirements.md, line 28 (worldvista-half-requirements:27)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 8 states the system shall update codes, while Requirement 9 states the system shall ONLY update codes. The word 'only' in 9 restricts the action defined in 8, forbidding any updates not re"), near-identical sentences. Kev decision model: P(contradicts) = 0.09. Verifier (gpt-oss):. Text rule only_list: and, procedure.

### 10. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- Why: Proposed in 1 of 3 readings of its topic group ("different sorting states for the same situation (column heading) based on different criteria"). Kev decision model: P(contradicts) = 0.21. Verifier (gpt-oss): Both rules require sorting by different columns, which cannot be satisfied simultaneously.

### 11. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow users to enter time in several different formats."  
  *worldvista-half-requirements.md, line 68 (worldvista-half-requirements:67)*
- "The system shall require times to be entered as a 24-hour time, not with a 12-hour clock and an a.m. and p.m."  
  *worldvista-half-requirements.md, line 71 (worldvista-half-requirements:70)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.29. Verifier (gpt-oss): R1 allows multiple formats while R2 requires a single 24‑hour format, which cannot both be satisfied simultaneously.
