# Contradiction report (formal rules): promise-p6

95 requirements from 1 documents. Qwen turned each one into a fact card; 74 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**5 contradictions found** (0 confirmed, 5 likely); 0 more worth a look

### 1. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall allow the user to select a chosen language from one of the target market countries."  
  *promise-p6-requirements.md, line 12 (promise-p6-requirements:11)*
- "The product shall allow the user to select a chosen language from a country other than the target market countries."  
  *promise-p6-requirements.md, line 90 (promise-p6-requirements:89)*
- Why: Prolog rule different_spec: [qualifiers,[chosen_language],[chosen_language,country_other_than_target_market]]

### 2. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall be available for distribution via the Internet as a binary or ZIP file."  
  *promise-p6-requirements.md, line 28 (promise-p6-requirements:27)*
- "The product shall be available for distribution as a packaged CD."  
  *promise-p6-requirements.md, line 29 (promise-p6-requirements:28)*
- Why: Prolog rule different_spec: [qualifiers,[as_binary,as_zip_file,via_internet],[cd,packaged]]

### 3. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall display room equipment according to search parameters."  
  *promise-p6-requirements.md, line 66 (promise-p6-requirements:65)*
- "The product will display a list of room equipment to employees."  
  *promise-p6-requirements.md, line 79 (promise-p6-requirements:78)*
- Why: Prolog rule different_spec: [qualifiers,[search_parameter],[list]]

### 4. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product will allow priviledged users to view meeting schedules in multiple reporting views."  
  *promise-p6-requirements.md, line 71 (promise-p6-requirements:70)*
- "The product will allow regular employees to view meeting schedules of each user."  
  *promise-p6-requirements.md, line 81 (promise-p6-requirements:80)*
- Why: Prolog rule different_spec: [qualifiers,[multiple_reporting,priviledged],[each,regular]]; Prolog rule exclusive_values: [none,all]

### 5. LIKELY: promise-p6-requirements.md ↔ promise-p6-requirements.md
- "The product shall convert the reservation time to the user's local time."  
  *promise-p6-requirements.md, line 83 (promise-p6-requirements:82)*
- "The product shall not convert the reservation time to the user's local time."  
  *promise-p6-requirements.md, line 96 (promise-p6-requirements:95)*
- Why: Prolog rule modality_clash: [product,convert,time]
