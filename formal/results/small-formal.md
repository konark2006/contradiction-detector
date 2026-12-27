# Contradiction report (formal rules): small

20 requirements from 7 documents. Qwen turned each one into a fact card; 20 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:57.

**2 contradictions found** (0 confirmed, 2 likely); 0 more worth a look

### 1. LIKELY: marketing.md ↔ security.md
- "The Marketing Service reads customer addresses to send local offers."  
  *marketing.md, line 2 (marketing:1)*
- "Customer addresses may only be read by the Delivery Service."  
  *security.md, line 3 (security:2)*
- Why: Prolog rule only_violation: [deliveryservice,marketingservice,read,address]

### 2. LIKELY: notifications.md ↔ notifications.md
- "The Notification Service must retry a failed message at most 3 times."  
  *notifications.md, line 3 (notifications:2)*
- "The Notification Service retries every failed message 5 times before giving up."  
  *notifications.md, line 4 (notifications:3)*
- Why: Prolog rule different_spec: [quantity,three,all]; Prolog rule exclusive_values: [none,all]; Prolog rule numeric_limit: [max,3.0,exact,5.0]
