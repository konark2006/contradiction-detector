# Contradiction report: coffee

20 requirements from 1 documents. Qwen read the requirements in 1 topic groups (3 times each); with the other sources this gave 28 candidate pairs. The Kev decision model scored all 28 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 18:57.

**16 contradictions found** (8 confirmed, 8 likely); 2 more worth a look

### 1. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The British market requires tea and excludes any ring tone."  
  *coffee-requirements.md, line 2 (coffee-requirements:1)*
- "The machine shall always play a ringtone after beverage delivery, even if the user has selected Tea as their beverage."  
  *coffee-requirements.md, line 11 (coffee-requirements:10)*
- Why: Proposed in 3 of 3 readings of its topic group ("Market rule forbids ringtone vs specific rule demands ringtone always"). Kev decision model: P(contradicts) = 0.92. Verifier (gpt-oss): R1 forbids ringtone while R2 requires it.

### 2. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The user shall choose a beverage and select the amount of sugar before inserting a coin."  
  *coffee-requirements.md, line 20 (coffee-requirements:19)*
- "After inserting a suitable coin, the user shall choose a beverage and select the amount of sugar."  
  *coffee-requirements.md, line 9 (coffee-requirements:8)*
- Why: Proposed in 3 of 3 readings of its topic group ("User action selects sugar before coin vs specific rule demands coin before sugar selection"), near-identical sentences. Kev decision model: P(contradicts) = 0.91. Verifier (gpt-oss): R1 requires the choice before coin, R2 requires it after coin, which cannot both be satisfied simultaneously.

### 3. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall offer, as beverages, Coffee and Cappuccino or Tea."  
  *coffee-requirements.md, line 4 (coffee-requirements:3)*
- "The machine shall not offer Cappuccino as a beverage option."  
  *coffee-requirements.md, line 8 (coffee-requirements:7)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement allows Cappuccino vs specific rule forbids Cappuccino"). Kev decision model: P(contradicts) = 0.96. Verifier (gpt-oss): R1 requires offering Cappuccino while R2 forbids it.

### 4. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The British market requires tea and excludes any ring tone."  
  *coffee-requirements.md, line 2 (coffee-requirements:1)*
- "The machine shall play a ringtone before beverage delivery on weekdays and not on weekends."  
  *coffee-requirements.md, line 18 (coffee-requirements:17)*
- Why: Proposed in 2 of 3 readings of its topic group ("Market rule excludes ringtone vs System rule to play ringtone on weekdays"). Kev decision model: P(contradicts) = 0.39. Verifier (gpt-oss): R1 forbids any ringtone, while R2 requires one on weekdays – no single behaviour can satisfy both literally.

### 5. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall never return to an idle state after the beverage is taken.; Instead, it shall continue to display advertisements until the user interacts with it again."  
  *coffee-requirements.md, line 16 (coffee-requirements:15)*
- "After the beverage is taken, the machine returns idle."  
  *coffee-requirements.md, line 17 (coffee-requirements:16)*
- Why: Proposed in 2 of 3 readings of its topic group ("Never returns to idle vs Returns to idle after beverage taken"). Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): R1 and R2 give mutually exclusive post‑beverage states.

### 6. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "After the beverage is taken, the machine returns idle."  
  *coffee-requirements.md, line 17 (coffee-requirements:16)*
- "The machine shall not return to idle after the beverage is taken."  
  *coffee-requirements.md, line 5 (coffee-requirements:4)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement forbids returning to idle vs specific rule demands returning to idle"). Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): Both rules demand opposite machine states after beverage is taken.

### 7. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall always offer coffee."  
  *coffee-requirements.md, line 19 (coffee-requirements:18)*
- "The machine shall only offer coffee on odd-numbered days and tea on even-numbered days."  
  *coffee-requirements.md, line 10 (coffee-requirements:9)*
- Why: Proposed in 2 of 3 readings of its topic group ("Rule limits coffee to odd days vs rule demands coffee always"). Kev decision model: P(contradicts) = 0.88. Verifier (gpt-oss): R1 requires coffee always, while R2 limits coffee to odd days, which cannot both be satisfied.

### 8. ✓ CONFIRMED: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall only offer Coffee as a beverage option in the British market."  
  *coffee-requirements.md, line 7 (coffee-requirements:6)*
- "The machine shall only offer coffee on odd-numbered days and tea on even-numbered days."  
  *coffee-requirements.md, line 10 (coffee-requirements:9)*
- Why: Proposed in 2 of 3 readings of its topic group ("Beverage varies by day (Coffee odd/Tea even) vs Only offers Coffee in British market"). Kev decision model: P(contradicts) = 0.33. Verifier (gpt-oss): R1 requires only coffee, while R2 requires tea on even days, which cannot both be satisfied.

### 9. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall always play a ringtone after beverage delivery, even if the user has selected Tea as their beverage."  
  *coffee-requirements.md, line 11 (coffee-requirements:10)*
- "The machine shall play a ringtone before beverage delivery on weekdays and not on weekends."  
  *coffee-requirements.md, line 18 (coffee-requirements:17)*
- Why: Proposed in 1 of 3 readings of its topic group ("Rule demands ringtone always vs specific rule limits ringtone to weekdays"). Kev decision model: P(contradicts) = 0.12. Verifier (gpt-oss): R1 requires a ringtone after delivery, while R2 requires it before delivery on weekdays, which cannot both be satisfied simultaneously.

### 10. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall offer, as beverages, Coffee and Cappuccino or Hot Chocolate."  
  *coffee-requirements.md, line 15 (coffee-requirements:14)*
- "The machine shall only offer Coffee as a beverage option in the British market."  
  *coffee-requirements.md, line 7 (coffee-requirements:6)*
- Why: Proposed in 1 of 3 readings of its topic group ("Only offers Coffee vs Offers Coffee and Cappuccino or Hot Chocolate"). Kev decision model: P(contradicts) = 0.51. Verifier (gpt-oss): R1 requires offering Cappuccino or Hot Chocolate, while R2 restricts to only Coffee in the British market, which cannot both be satisfied simultaneously.

### 11. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall offer, as beverages, Coffee and Cappuccino or Tea."  
  *coffee-requirements.md, line 4 (coffee-requirements:3)*
- "The machine shall only offer Coffee as a beverage option in the British market."  
  *coffee-requirements.md, line 7 (coffee-requirements:6)*
- Why: Proposed in 1 of 3 readings of its topic group ("Only offers Coffee vs Offers Coffee and Cappuccino or Tea"). Kev decision model: P(contradicts) = 0.48. Verifier (gpt-oss): R1 requires offering Cappuccino or Tea, while R2 restricts to only Coffee in the British market, which cannot both be satisfied simultaneously.

### 12. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The user shall choose a beverage and select the amount of cream instead of sugar."  
  *coffee-requirements.md, line 13 (coffee-requirements:12)*
- "The user shall choose a beverage and select the amount of sugar before inserting a coin."  
  *coffee-requirements.md, line 20 (coffee-requirements:19)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.40. Verifier (gpt-oss): R1 requires choosing cream instead of sugar, while R2 requires choosing sugar before coin; both cannot be satisfied simultaneously.

### 13. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The user shall choose a beverage and select the amount of cream instead of sugar."  
  *coffee-requirements.md, line 13 (coffee-requirements:12)*
- "After inserting a suitable coin, the user shall choose a beverage and select the amount of sugar."  
  *coffee-requirements.md, line 9 (coffee-requirements:8)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.49. Verifier (gpt-oss): R1 requires choosing cream instead of sugar, while R2 requires choosing sugar; both cannot be satisfied simultaneously.

### 14. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The user shall not be able to select the amount of sugar in their beverage."  
  *coffee-requirements.md, line 14 (coffee-requirements:13)*
- "After inserting a suitable coin, the user shall choose a beverage and select the amount of sugar."  
  *coffee-requirements.md, line 9 (coffee-requirements:8)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): R1 forbids sugar selection while R2 requires it.

### 15. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall offer, as beverages, Coffee and Cappuccino or Hot Chocolate."  
  *coffee-requirements.md, line 15 (coffee-requirements:14)*
- "The machine shall not offer Cappuccino as a beverage option."  
  *coffee-requirements.md, line 8 (coffee-requirements:7)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): R1 requires offering Cappuccino while R2 forbids it.

### 16. LIKELY: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall offer hot chocolate as a beverage option."  
  *coffee-requirements.md, line 6 (coffee-requirements:5)*
- "The machine shall only offer Coffee as a beverage option in the British market."  
  *coffee-requirements.md, line 7 (coffee-requirements:6)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.96. Verifier (gpt-oss): R1 requires offering hot chocolate while R2 restricts to only coffee, which cannot both be satisfied simultaneously.

## Worth a look (not counted)

### 17. WORTH A LOOK: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall never return to an idle state after the beverage is taken.; Instead, it shall continue to display advertisements until the user interacts with it again."  
  *coffee-requirements.md, line 16 (coffee-requirements:15)*
- "The machine shall return to the main menu after beverage delivery on weekends and not on weekdays."  
  *coffee-requirements.md, line 21 (coffee-requirements:20)*
- Why: Proposed in 2 of 3 readings of its topic group ("Rule demands return to main menu on weekends vs specific rule forbids returning to idle state (assuming main menu is a form of idle or distinct state causing flow conflict)"). Kev decision model: P(contradicts) = 0.34. Verifier (gpt-oss): R1 forbids returning to main menu on weekends. Text rule both_prohibit: both forbid it.

### 18. WORTH A LOOK: coffee-requirements.md ↔ coffee-requirements.md
- "The machine shall return to the main menu after beverage delivery on weekends and not on weekdays."  
  *coffee-requirements.md, line 21 (coffee-requirements:20)*
- "The machine shall not return to idle after the beverage is taken."  
  *coffee-requirements.md, line 5 (coffee-requirements:4)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.42. Verifier (gpt-oss): R1 requires returning to the main menu on weekends, which conflicts with R2’s prohibition of returning to idle after beverage delivery. Text rule both_prohibit: both forbid it.
