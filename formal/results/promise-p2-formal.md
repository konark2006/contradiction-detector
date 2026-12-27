# Contradiction report (formal rules): promise-p2

65 requirements from 1 documents. Qwen turned each one into a fact card; 65 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**4 contradictions found** (0 confirmed, 4 likely); 0 more worth a look

### 1. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The product shall allow the user to view previously downloaded search results CMA reports and appointments."  
  *promise-p2-requirements.md, line 19 (promise-p2-requirements:18)*
- "The product shall allow the user to save the property search results."  
  *promise-p2-requirements.md, line 40 (promise-p2-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[previously_downloaded],[to_save_property_search_result]]

### 2. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The buyer shall be able to view all MLS listings"  
  *promise-p2-requirements.md, line 45 (promise-p2-requirements:44)*
- "The buyer has only view right to all MLS listing and cannot modify the listings in his or her set."  
  *promise-p2-requirements.md, line 60 (promise-p2-requirements:59)*
- Why: Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [none,all]

### 3. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The agent shall be able to lookup and update property listings in the MLS"  
  *promise-p2-requirements.md, line 46 (promise-p2-requirements:45)*
- "The agent shall be able to lookup and update any property listings in the MLS"  
  *promise-p2-requirements.md, line 66 (promise-p2-requirements:65)*
- Why: Prolog rule different_spec: [qualifiers,[mls],[any]]

### 4. LIKELY: promise-p2-requirements.md ↔ promise-p2-requirements.md
- "The agent shally be able to add new clients to the systems using their client ID"  
  *promise-p2-requirements.md, line 53 (promise-p2-requirements:52)*
- "The agent shally not be able to add new clients to the systems using their client ID"  
  *promise-p2-requirements.md, line 65 (promise-p2-requirements:64)*
- Why: Prolog rule modality_clash: [agent,add,client]
