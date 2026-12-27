# Contradiction report: promise-p2

65 requirements from 1 documents. Qwen read the requirements in 4 topic groups (3 times each); with the other sources this gave 90 candidate pairs. The Kev decision model scored all 90 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 19:30.

**13 contradictions found** (4 confirmed, 9 likely); 0 more worth a look

### 1. ✓ CONFIRMED: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The system shall not accept property posting without images."  
  *promise-p2-requirements.md, line 44 (promise-p2-requirements:43)*
- "MLS property posts without images shall be removed after 30 days."  
  *promise-p2-requirements.md, line 56 (promise-p2-requirements:55)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 9 forbids accepting property posts without images, while Requirement 18 allows posts without images to exist for 30 days before removal."). Kev decision model: P(contradicts) = 0.39. Verifier (gpt-oss): R1 forbids posting without images, while R2 allows it to exist for 30 days, which is contradictory.

### 2. ✓ CONFIRMED: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The system shall update all MLS listing properties once a day."  
  *promise-p2-requirements.md, line 50 (promise-p2-requirements:49)*
- "The system shall update all MLS listing properties at midnight each Saturday."  
  *promise-p2-requirements.md, line 62 (promise-p2-requirements:61)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 15 demands updates once a day, while Requirement 23 demands updates at midnight each Saturday; these are different frequencies and times."), near-identical sentences. Kev decision model: P(contradicts) = 0.25. Verifier (gpt-oss): R1 requires an update every day, while R2 restricts it to midnight Saturday only, which cannot both be satisfied simultaneously.

### 3. ✓ CONFIRMED: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "Only the seller agent shall be able to marked an under contract MLS listing as sold."  
  *promise-p2-requirements.md, line 52 (promise-p2-requirements:51)*
- "The agent shall be able to lookup and update any property listings in the MLS"  
  *promise-p2-requirements.md, line 66 (promise-p2-requirements:65)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 17 restricts marking a listing as sold to only the seller agent, while Requirement 24 allows any agent to update any property listing in the MLS."). Kev decision model: P(contradicts) = 0.06. Verifier (gpt-oss): Both rules refer to the same subject (property listings) and can be satisfied simultaneously by restricting the ‘mark as sold’ action to the seller while permitting all agents to perform lookup/update.

### 4. ✓ CONFIRMED: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The administrator shall create an access right for the agent that would allow the agent only view the MLS listings that are in his or her zone"  
  *promise-p2-requirements.md, line 58 (promise-p2-requirements:57)*
- "The agent shall be able to lookup and update any property listings in the MLS"  
  *promise-p2-requirements.md, line 66 (promise-p2-requirements:65)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 20 restricts agent access to view listings only in their specific zone, while Requirement 24 allows an agent to lookup and update any property listing in the MLS."). Kev decision model: P(contradicts) = 0.46. Verifier (gpt-oss): R1 limits view to zone‑only listings, while R2 permits lookup and update of any listing, which contradicts that restriction.

### 5. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The agent shally be able to add new clients to the systems using their client ID"  
  *promise-p2-requirements.md, line 53 (promise-p2-requirements:52)*
- "The agent shally not be able to add new clients to the systems using their client ID"  
  *promise-p2-requirements.md, line 65 (promise-p2-requirements:64)*
- Why: Proposed in 2 of 3 readings of its topic group ("one allows agents to add new clients using their client ID while the other forbids it"), near-identical sentences. Kev decision model: P(contradicts) = 1.00. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 6. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The product shall be installed by an untrained realtor without recourse to separately-printed instructions."  
  *promise-p2-requirements.md, line 25 (promise-p2-requirements:24)*
- "90% of untrained realtors shall be able to install the product on their device without printed instructions"  
  *promise-p2-requirements.md, line 26 (promise-p2-requirements:25)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 17 states every untrained realtor must be able to install without instructions, while Requirement 18 limits this capability to only 90% of untrained realtors."). Kev decision model: P(contradicts) = 0.16. Verifier (gpt-oss): R1 is stricter than R2, so meeting R1 automatically satisfies R2.

### 7. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "Once a property is posted on MLS listing, it must be saved in the global database."  
  *promise-p2-requirements.md, line 42 (promise-p2-requirements:41)*
- "If the property is saved in the local database, it will not be saved in the global database"  
  *promise-p2-requirements.md, line 54 (promise-p2-requirements:53)*
- Why: Proposed in 1 of 3 readings of its topic group ("If a property is saved in the local database, it must not be saved in the global database (5), which directly contradicts the requirement that once a property is posted on MLS, it must be saved in the"). Kev decision model: P(contradicts) = 0.75. Verifier (gpt-oss): R1 requires saving in the global database, while R2 explicitly forbids it when the property is saved locally.

### 8. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The buyer shall be able to view all MLS listings"  
  *promise-p2-requirements.md, line 45 (promise-p2-requirements:44)*
- "The buyer agent shall make only MLS listing that match the buyers criteria visible to the buyer."  
  *promise-p2-requirements.md, line 57 (promise-p2-requirements:56)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 10 allows buyers to 'view all MLS listings', while Requirement 19 restricts buyers to viewing only listings that 'match the buyers criteria', forbidding the unrestricted access."). Kev decision model: P(contradicts) = 0.57. Verifier (gpt-oss): R1 requires all listings to be viewable, while R2 restricts visibility to only matching listings, which cannot both be satisfied simultaneously.

### 9. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The system shall allow a buyer remove MLS listing from his or her listing set."  
  *promise-p2-requirements.md, line 48 (promise-p2-requirements:47)*
- "The buyer has only view right to all MLS listing and cannot modify the listings in his or her set."  
  *promise-p2-requirements.md, line 60 (promise-p2-requirements:59)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 22 states the buyer 'cannot modify the listings', while Requirement 13 allows the buyer to 'remove MLS listing from his or her listing set', which is a form of modification."). Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): R1 permits removal while R2 forbids modification, which cannot both hold simultaneously.

### 10. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "Only registered realtors shall be able to access the system."  
  *promise-p2-requirements.md, line 27 (promise-p2-requirements:26)*
- "The system shall be used by realtors with no training."  
  *promise-p2-requirements.md, line 6 (promise-p2-requirements:5)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.09. Verifier (gpt-oss): R1 restricts access to only registered realtors, while R2 allows any realtors with no training to use the system, which contradicts the restriction.

### 11. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The agent shall be able to lookup and update property listings in the MLS"  
  *promise-p2-requirements.md, line 46 (promise-p2-requirements:45)*
- "The administrator shall create an access right for the agent that would allow the agent only view the MLS listings that are in his or her zone"  
  *promise-p2-requirements.md, line 58 (promise-p2-requirements:57)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.39. Verifier (gpt-oss): R2 restricts viewing to only view, conflicting with R1’s update requirement.

### 12. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "Buyer shall be able to generate a Comparative Market Analysis (CMA) report based on property criteria"  
  *promise-p2-requirements.md, line 49 (promise-p2-requirements:48)*
- "Only realators shall have access to CMA analysis and report generation"  
  *promise-p2-requirements.md, line 61 (promise-p2-requirements:60)*
- Why: Proposed in 0 of 3 readings of its topic group. Rule candidate: only_actor: only realator vs buyer: hav. Kev decision model: P(contradicts) = 0.40. Verifier (gpt-oss): R1 allows any buyer to generate a CMA report, while R2 restricts access to realtors only, creating a direct conflict.

### 13. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "Only the seller agent shall be able to marked an under contract MLS listing as sold."  
  *promise-p2-requirements.md, line 52 (promise-p2-requirements:51)*
- "The system automatically change the status of under contract listing as sold once the case is closed."  
  *promise-p2-requirements.md, line 64 (promise-p2-requirements:63)*
- Why: Proposed in 0 of 3 readings of its topic group. Rule candidate: only_actor: only agent seller vs system: mark. Kev decision model: P(contradicts) = 0.17. Verifier (gpt-oss): R1 requires manual marking by the seller agent, while R2 requires an automatic change, which cannot both be satisfied simultaneously.
