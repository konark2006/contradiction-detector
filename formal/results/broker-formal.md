# Contradiction report (formal rules): broker

45 requirements from 1 documents. Qwen turned each one into a fact card; 43 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**4 contradictions found** (0 confirmed, 4 likely); 0 more worth a look

### 1. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "It shall be forbidden to delete invoices."  
  *broker-requirements.md, line 41 (broker-requirements:40)*
- "It shall be forbidden to delete invoices issued."  
  *broker-requirements.md, line 8 (broker-requirements:7)*
- Why: Prolog rule different_spec: [qualifiers,[],[issued]]

### 2. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "The system shall highlight overdue invoices in the dashboard"  
  *broker-requirements.md, line 42 (broker-requirements:41)*
- "The system shall not highlight overdue invoices in the dashboard"  
  *broker-requirements.md, line 44 (broker-requirements:43)*
- Why: Prolog rule modality_clash: [system,highlight,invoice]

### 3. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "A broker should be able to delete his own subscribers’ accounts and associated invoices"  
  *broker-requirements.md, line 43 (broker-requirements:42)*
- "A broker should be able to delete his own subscribers’ accounts and associated data"  
  *broker-requirements.md, line 9 (broker-requirements:8)*
- Why: Prolog rule different_spec: [qualifiers,[associated,invoice,own,subscriber],[associated_data]]

### 4. LIKELY: broker-requirements.md ↔ broker-requirements.md
- "The system shall invoice broker accounts once per year using CDR."  
  *broker-requirements.md, line 6 (broker-requirements:5)*
- "The system shall invoice broker accounts once per month using CDR."  
  *broker-requirements.md, line 7 (broker-requirements:6)*
- Why: Prolog rule different_spec: [quantity,once_per_year,once_per_month]
