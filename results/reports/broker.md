# Contradiction report: broker

45 requirements from 1 documents. Qwen read the requirements in 2 topic groups (3 times each); with the other sources this gave 42 candidate pairs. The Kev decision model scored all 42 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 18:57.

**10 contradictions found** (5 confirmed, 5 likely); 0 more worth a look

### 1. ✓ CONFIRMED: broker-requirements.md ↔ broker-requirements.md
- "The broker shall be able to access the rate table"  
  *broker-requirements.md, line 13 (broker-requirements:12)*
- "Only the administrator shall have access to the rate table, and he/she shall create an access list for brokers based on the rate table."  
  *broker-requirements.md, line 14 (broker-requirements:13)*
- Why: Proposed in 3 of 3 readings of its topic group ("broker can access rate table vs only administrator can access and manage rate table"). Rule candidate: only_actor: only administrator vs broker: hav. Kev decision model: P(contradicts) = 0.04. Verifier (gpt-oss): R1 allows broker access while R2 restricts it to only administrators.

### 2. ✓ CONFIRMED: broker-requirements.md ↔ broker-requirements.md
- "Only the administrator shall have access to the rate table, and he/she shall create an access list for brokers based on the rate table."  
  *broker-requirements.md, line 14 (broker-requirements:13)*
- "The broker shall be able to print the entire rate table from within the system"  
  *broker-requirements.md, line 38 (broker-requirements:37)*
- Why: Proposed in 3 of 3 readings of its topic group ("broker can print entire rate table vs only administrator has access to create access list for brokers based on rate table"). Rule candidate: only_actor: only administrator vs broker: hav. Kev decision model: P(contradicts) = 0.22. Verifier (gpt-oss): R1 forbids broker access, while R2 requires it.

### 3. ✓ CONFIRMED: broker-requirements.md ↔ broker-requirements.md
- "The brokers shall not modify data in closed accounts"  
  *broker-requirements.md, line 33 (broker-requirements:32)*
- "A broker should be able to delete his own subscribers’ accounts and associated data"  
  *broker-requirements.md, line 9 (broker-requirements:8)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 5 allows a broker to delete their own subscribers' accounts and associated data. Requirement 16 forbids brokers from modifying data in closed accounts. Deleting an account is a form of mod"). Kev decision model: P(contradicts) = 0.41. Verifier (gpt-oss): R1 forbids modifying closed‑account data, while R2 requires brokers to delete their own subscribers’ accounts, which is a modification, so the two rules conflict.

### 4. ✓ CONFIRMED: broker-requirements.md ↔ broker-requirements.md
- "The system shall run an audit of all accounts once per month"  
  *broker-requirements.md, line 34 (broker-requirements:33)*
- "Audit of all accounts shall be performed once every week."  
  *broker-requirements.md, line 35 (broker-requirements:34)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 17 states the system shall run an audit of all accounts once per month. Requirement 18 states Audit of all accounts shall be performed once every week. These are contradictory frequency ru"). Kev decision model: P(contradicts) = 0.78. Verifier (gpt-oss): Both rules require the audit to occur at different frequencies, which cannot be satisfied simultaneously.

### 5. ✓ CONFIRMED: broker-requirements.md ↔ broker-requirements.md
- "The system shall invoice broker accounts once per year using CDR."  
  *broker-requirements.md, line 6 (broker-requirements:5)*
- "The system shall invoice broker accounts once per month using CDR."  
  *broker-requirements.md, line 7 (broker-requirements:6)*
- Why: Proposed in 3 of 3 readings of its topic group ("once per year vs once per month"), near-identical sentences. Kev decision model: P(contradicts) = 0.95. Verifier (gpt-oss): Both rules require invoicing broker accounts at mutually exclusive frequencies (once per year vs once per month).

### 6. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "The system shall highlight overdue invoices in the dashboard"  
  *broker-requirements.md, line 42 (broker-requirements:41)*
- "The system shall not highlight overdue invoices in the dashboard"  
  *broker-requirements.md, line 44 (broker-requirements:43)*
- Why: Proposed in 3 of 3 readings of its topic group ("system shall highlight overdue invoices vs system shall not highlight overdue invoices"), near-identical sentences. Kev decision model: P(contradicts) = 1.00. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 7. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "Once an account is locked, the system would also send a SMS message to the account’s owner to notify him about the situation owner"  
  *broker-requirements.md, line 4 (broker-requirements:3)*
- "If a user has already received a notification via email, he will not receive the same notification via SMS."  
  *broker-requirements.md, line 5 (broker-requirements:4)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 4 states that if a user receives an email notification, they will NOT receive an SMS notification. Requirement 3 states that once an account is locked, the system WOULD ALSO send an SMS me"). Kev decision model: P(contradicts) = 0.10. Verifier (gpt-oss): Both rules refer to the same notification subject and can be satisfied together.

### 8. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "It shall be forbidden to delete invoices."  
  *broker-requirements.md, line 41 (broker-requirements:40)*
- "A broker should be able to delete his own subscribers’ accounts and associated invoices"  
  *broker-requirements.md, line 43 (broker-requirements:42)*
- Why: Proposed in 1 of 3 readings of its topic group ("ability to delete invoices (forbidden vs allowed by broker)"). Kev decision model: P(contradicts) = 0.75. Verifier (gpt-oss): R1 forbids deleting invoices, while R2 permits it for brokers’ subscribers.

### 9. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "A broker should be able to delete his own subscribers’ accounts and associated invoices"  
  *broker-requirements.md, line 43 (broker-requirements:42)*
- "It shall be forbidden to delete invoices issued."  
  *broker-requirements.md, line 8 (broker-requirements:7)*
- Why: Proposed in 1 of 3 readings of its topic group ("ability to delete invoices (forbidden vs allowed by broker)"). Kev decision model: P(contradicts) = 0.63. Verifier (gpt-oss): R1 conflicts with R2.

### 10. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "The brokers shall not modify data in closed accounts"  
  *broker-requirements.md, line 33 (broker-requirements:32)*
- "A broker should be able to revise data in all of previously closed accounts."  
  *broker-requirements.md, line 46 (broker-requirements:45)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): R1 forbids modification while R2 permits it.
