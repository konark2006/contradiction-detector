# Contradiction report: promise-p6

95 requirements from 1 documents. Qwen read the requirements in 8 topic groups (3 times each); with the other sources this gave 89 candidate pairs. The Kev decision model scored all 89 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 18:57.

**9 contradictions found** (0 confirmed, 9 likely); 1 more worth a look

### 1. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall convert the reservation time to the user's local time."  
  *promise-p6-requirements.md, line 83 (promise-p6-requirements:82)*
- "The product shall not convert the reservation time to the user's local time."  
  *promise-p6-requirements.md, line 96 (promise-p6-requirements:95)*
- Why: Proposed in 3 of 3 readings of its topic group ("The product shall convert the reservation time to the user's local time versus The product shall not convert the reservation time to the user's local time"), near-identical sentences. Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 2. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall be translated into foreign languages other than the target market countries_x0092_ languages in future releases.; For each emerging target market it shall take no more than 5 days to configure the product for that market_x0092_s language."  
  *promise-p6-requirements.md, line 37 (promise-p6-requirements:36)*
- "The language of the product shall accommodate all of the target market countries. 90% of survey respondents from each target market country will find that the language of the product is acceptable."  
  *promise-p6-requirements.md, line 46 (promise-p6-requirements:45)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 7 limits language configuration to future releases and a maximum of 5 days per market, while Requirement 8 demands that the product currently accommodate all target market countries, creat"). Kev decision model: P(contradicts) = 0.07. Verifier (gpt-oss): Both requirements are about the same subject (languages) and can be satisfied together by a single system that offers translation into every target‑market language plus any other foreign language.

### 3. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The language of the product shall accommodate all of the target market countries. 90% of survey respondents from each target market country will find that the language of the product is acceptable."  
  *promise-p6-requirements.md, line 46 (promise-p6-requirements:45)*
- "The product shall allow the user to select a chosen language from a country other than the target market countries."  
  *promise-p6-requirements.md, line 90 (promise-p6-requirements:89)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 8 restricts language acceptance to target market countries (with a 90% threshold), while Requirement 13 allows users to select languages from countries *other* than the target market count"). Kev decision model: P(contradicts) = 0.10. Verifier (gpt-oss): Both requirements concern language support; the system can provide language options for all target markets while also allowing selection of languages from non‑target countries, satisfying both rules.

### 4. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "Conference room reservation must be emailed as calendar invite to the user"  
  *promise-p6-requirements.md, line 77 (promise-p6-requirements:76)*
- "If a a conference room reservation is already added to the user's calander, It shall not be emailed to the user."  
  *promise-p6-requirements.md, line 84 (promise-p6-requirements:83)*
- Why: Proposed in 1 of 3 readings of its topic group ("must be emailed vs shall not be emailed if already added (conditional conflict depending on calendar state)"). Kev decision model: P(contradicts) = 0.59. Verifier (gpt-oss): Both rules refer to the same subject and can be satisfied together.

### 5. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall be translated into foreign languages other than the target market countries_x0092_ languages in future releases.; For each emerging target market it shall take no more than 5 days to configure the product for that market_x0092_s language."  
  *promise-p6-requirements.md, line 37 (promise-p6-requirements:36)*
- "The product shall support languages of the five target market countries."  
  *promise-p6-requirements.md, line 80 (promise-p6-requirements:79)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.09. Verifier (gpt-oss): R1 requires translation into foreign languages other than the target markets, while R2 requires support for the target markets; both cannot be satisfied simultaneously.

### 6. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall ensure that only company employees or external users with company-approved user IDs may have product access. 100% of all logons shall be by either company employees or external users with company-approved user IDs."  
  *promise-p6-requirements.md, line 40 (promise-p6-requirements:39)*
- "100% of all search queries for reservations by user shall be from logons of only management logons."  
  *promise-p6-requirements.md, line 92 (promise-p6-requirements:91)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.27. Verifier (gpt-oss): R1 allows external users, R2 forbids them.

### 7. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall be able to display calendar dates and times according to the user_x0092_s locale. 90% of survey respondents from each target market country will find that the date and time formatting of the product is correct."  
  *promise-p6-requirements.md, line 47 (promise-p6-requirements:46)*
- "The product shall not convert the reservation time to the user's local time."  
  *promise-p6-requirements.md, line 96 (promise-p6-requirements:95)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.29. Verifier (gpt-oss): R1 requires locale‑aware display, which implies time conversion, while R2 forbids conversion – they cannot both hold.

### 8. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product will notify employees of meeting invitations."  
  *promise-p6-requirements.md, line 50 (promise-p6-requirements:49)*
- "Meeting invitations may only be shown to managers."  
  *promise-p6-requirements.md, line 88 (promise-p6-requirements:87)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.45. Verifier (gpt-oss): R1 requires notifying employees, while R2 restricts visibility to managers only, which cannot both be satisfied simultaneously.

### 9. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall prevent the input of malicious data."  
  *promise-p6-requirements.md, line 78 (promise-p6-requirements:77)*
- "The product and/or dependent databases/filesystems shall remain operational as a result of the input of malicious data."  
  *promise-p6-requirements.md, line 86 (promise-p6-requirements:85)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.53. Verifier (gpt-oss): R1 requires preventing malicious data input, while R2 requires the system to remain operational when malicious data is input – the two requirements cannot be satisfied simultaneously.

## Worth a look (not counted)

### 10. WORTH A LOOK: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall allow the user to select a chosen language from one of the target market countries."  
  *promise-p6-requirements.md, line 12 (promise-p6-requirements:11)*
- "The product shall allow the user to select a chosen language from a country other than the target market countries."  
  *promise-p6-requirements.md, line 90 (promise-p6-requirements:89)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.17. Verifier (gpt-oss): Both requirements concern the same subject (language selection) and can be satisfied together by providing both options. Text rule subset: one is a narrower copy of the other.
