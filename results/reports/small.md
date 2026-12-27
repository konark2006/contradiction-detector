# Contradiction report: small

20 requirements from 7 documents. Qwen read the requirements in 1 topic groups (3 times each); with the other sources this gave 20 candidate pairs. The Kev decision model scored all 20 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 19:30.

**8 contradictions found** (8 confirmed, 0 likely); 0 more worth a look

### 1. ✓ CONFIRMED: notifications.md ↔ security.md
- "The Notification Service stores customer phone numbers in plain text for faster lookups."  
  *notifications.md, line 2 (notifications:1)*
- "Customer phone numbers must always be encrypted at rest."  
  *security.md, line 4 (security:3)*
- Why: Proposed in 3 of 3 readings of its topic group ("storing phone numbers in plain text forbids the rule that they must always be encrypted at rest"). Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss): R1 requires storing phone numbers in plain text, while R2 requires them to be encrypted at rest.

### 2. ✓ CONFIRMED: notifications.md ↔ notifications.md
- "The Notification Service must retry a failed message at most 3 times."  
  *notifications.md, line 3 (notifications:2)*
- "The Notification Service retries every failed message 5 times before giving up."  
  *notifications.md, line 4 (notifications:3)*
- Why: Proposed in 3 of 3 readings of its topic group ("retrying at most 3 times forbids retrying every failed message 5 times"). Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): Both rules require different retry limits for the same subject, making them mutually exclusive.

### 3. ✓ CONFIRMED: payments.md ↔ payments.md
- "The Payment Service saves the full card number so users can pay with one tap."  
  *payments.md, line 2 (payments:1)*
- "The Payment Service stores only the last four digits of each card."  
  *payments.md, line 4 (payments:3)*
- Why: Proposed in 3 of 3 readings of its topic group ("saving the full card number forbids storing only the last four digits"). Kev decision model: P(contradicts) = 0.96. Verifier (gpt-oss): R1 requires storing the full card number, while R2 requires storing only the last four digits, which cannot both be true for the same card number.

### 4. ✓ CONFIRMED: payments.md ↔ security.md
- "The Payment Service saves the full card number so users can pay with one tap."  
  *payments.md, line 2 (payments:1)*
- "The Payment Service must never store full card numbers."  
  *security.md, line 2 (security:1)*
- Why: Proposed in 3 of 3 readings of its topic group ("saving the full card number forbids never storing full card numbers"). Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): R1 requires storing full card numbers while R2 forbids it.

### 5. ✓ CONFIRMED: data-retention.md ↔ data-retention.md
- "Order history must be deleted after 90 days."  
  *data-retention.md, line 2 (data-retention:1)*
- "The Order Service keeps order history for two years for analytics."  
  *data-retention.md, line 4 (data-retention:3)*
- Why: Proposed in 2 of 3 readings of its topic group ("deleted after 90 days forbids keeping for two years for analytics"). Kev decision model: P(contradicts) = 0.95. Verifier (gpt-oss): Both rules require the same data to be both deleted after 90 days and kept for two years, which cannot be satisfied simultaneously.

### 6. ✓ CONFIRMED: marketing.md ↔ security.md
- "The Marketing Service reads customer addresses to send local offers."  
  *marketing.md, line 2 (marketing:1)*
- "Customer addresses may only be read by the Delivery Service."  
  *security.md, line 3 (security:2)*
- Why: Proposed in 2 of 3 readings of its topic group ("Marketing Service reading addresses forbids the rule that addresses may only be read by the Delivery Service"). Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): Marketing Service would read addresses, violating the restriction that only Delivery Service may read them.

### 7. ✓ CONFIRMED: marketing.md ↔ marketing.md
- "The Marketing Service must never contact customers who opted out."  
  *marketing.md, line 3 (marketing:2)*
- "The Marketing Service sends offers by SMS to every customer once a week."  
  *marketing.md, line 4 (marketing:3)*
- Why: Proposed in 2 of 3 readings of its topic group ("never contacting opted-out customers forbids sending offers to every customer"). Kev decision model: P(contradicts) = 0.24. Verifier (gpt-oss): R1 forbids contacting opted‑out customers, while R2 requires contacting every customer, so both cannot be satisfied simultaneously.

### 8. ✓ CONFIRMED: performance.md ↔ performance.md
- "All services must respond within 5 seconds."  
  *performance.md, line 2 (performance:1)*
- "The Order Service may take up to 10 seconds to confirm an order."  
  *performance.md, line 3 (performance:2)*
- Why: Proposed in 2 of 3 readings of its topic group ("taking up to 10 seconds conflicts with the rule that all services must respond within 5 seconds"). Kev decision model: P(contradicts) = 0.56. Verifier (gpt-oss): R1 requires all services to respond within 5 s, while R2 allows the Order Service to take up to 10 s, which cannot both be satisfied simultaneously.
