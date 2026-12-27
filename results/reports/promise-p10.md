# Contradiction report: promise-p10

68 requirements from 1 documents. Qwen read the requirements in 5 topic groups (3 times each); with the other sources this gave 89 candidate pairs. The Kev decision model scored all 89 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 18:57.

**9 contradictions found** (4 confirmed, 5 likely); 1 more worth a look

### 1. ✓ CONFIRMED: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to initiate a game by selecting another available player from the list of players."  
  *promise-p10-requirements.md, line 21 (promise-p10-requirements:20)*
- "The list of players shall randomly assign players with which to initiate a game."  
  *promise-p10-requirements.md, line 63 (promise-p10-requirements:62)*
- Why: Proposed in 3 of 3 readings of its topic group ("one allows user selection of opponent vs the other mandates random assignment"). Kev decision model: P(contradicts) = 0.48. Verifier (gpt-oss): Both rules refer to the same subject—initiating a game—and are compatible.

### 2. ✓ CONFIRMED: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to end a game at any time during the game."  
  *promise-p10-requirements.md, line 48 (promise-p10-requirements:47)*
- "The product shall allow a player to end a game only on his turn during the game."  
  *promise-p10-requirements.md, line 68 (promise-p10-requirements:67)*
- Why: Proposed in 3 of 3 readings of its topic group ("Rule 3 allows ending a game at any time, while Rule 8 forbids ending a game unless it is the player's turn."), near-identical sentences. Kev decision model: P(contradicts) = 0.80. Verifier (gpt-oss): R1 requires ending at any time, while R2 restricts it to only on a player’s turn, which are mutually exclusive.

### 3. ✓ CONFIRMED: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a user to identify himself or herself as a player."  
  *promise-p10-requirements.md, line 17 (promise-p10-requirements:16)*
- "Players shall be identified only by game administrators."  
  *promise-p10-requirements.md, line 62 (promise-p10-requirements:61)*
- Why: Proposed in 2 of 3 readings of its topic group ("one restricts identification to administrators vs the other allows users to identify themselves"). Kev decision model: P(contradicts) = 0.73. Verifier (gpt-oss): Both rules require the system to identify players, but one allows user identification while the other restricts it to administrators, which cannot be satisfied simultaneously.

### 4. ✓ CONFIRMED: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "Players shall be identified only by game administrators."  
  *promise-p10-requirements.md, line 62 (promise-p10-requirements:61)*
- "The product shall maintain a list of players, identifying them by their name."  
  *promise-p10-requirements.md, line 66 (promise-p10-requirements:65)*
- Why: Proposed in 2 of 3 readings of its topic group ("one restricts identification to administrators vs the other requires identifying by name"). Kev decision model: P(contradicts) = 0.48. Verifier (gpt-oss): The system cannot both identify players only by administrators and also maintain a list identifying them by name, as that would violate the exclusive identification requirement.

### 5. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to view other players information"  
  *promise-p10-requirements.md, line 58 (promise-p10-requirements:57)*
- "The product shall not allow a player to view other players information"  
  *promise-p10-requirements.md, line 69 (promise-p10-requirements:68)*
- Why: Proposed in 3 of 3 readings of its topic group ("one allows viewing other players information vs the other forbids it"), near-identical sentences. Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 6. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall make inactive players unavailable for selection from the list of players."  
  *promise-p10-requirements.md, line 20 (promise-p10-requirements:19)*
- "When a game is ended the product shall allow each player to identify himself or herself as an available player in the list of players."  
  *promise-p10-requirements.md, line 51 (promise-p10-requirements:50)*
- Why: Proposed in 1 of 3 readings of its topic group ("one allows re-identification after game end vs the other makes inactive players unavailable"). Kev decision model: P(contradicts) = 0.12. Verifier (gpt-oss): R1 forbids inactive players from selection, while R2 requires them to be identified as available after a game ends, which cannot both hold simultaneously.

### 7. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall prevent the player from overlapping ships on their grid."  
  *promise-p10-requirements.md, line 29 (promise-p10-requirements:28)*
- "If the player places their ship on a gridspace already occupied by another ship, the overlapping ship should blink until moved."  
  *promise-p10-requirements.md, line 60 (promise-p10-requirements:59)*
- Why: Proposed in 1 of 3 readings of its topic group ("preventing overlap vs allowing overlapping ship to blink"). Kev decision model: P(contradicts) = 0.59. Verifier (gpt-oss): R1 forbids overlapping while R2 requires it to happen.

### 8. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "Each player may take only one shot per turn"  
  *promise-p10-requirements.md, line 57 (promise-p10-requirements:56)*
- "If the shot was marked as a hit the product shall allow the offensive player to define another shot."  
  *promise-p10-requirements.md, line 65 (promise-p10-requirements:64)*
- Why: Proposed in 1 of 3 readings of its topic group ("limit of one shot per turn vs allowance of another shot after a hit"). Kev decision model: P(contradicts) = 0.21. Verifier (gpt-oss): R1 limits shots to one per turn, while R2 permits an extra shot on a hit, which contradicts the same subject.

### 9. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall prevent the defensive player from taking a shot on the map."  
  *promise-p10-requirements.md, line 55 (promise-p10-requirements:54)*
- "If the defensive player takes a shot on the map, the shot shall be removed and not cause any damage to the opponent's ships."  
  *promise-p10-requirements.md, line 61 (promise-p10-requirements:60)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.28. Verifier (gpt-oss): R1 forbids taking a shot, while R2 allows it.

## Worth a look (not counted)

### 10. WORTH A LOOK: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall be available to players who understand English Spanish and French.; The product shall allow the user to select the language upon accessing the product."  
  *promise-p10-requirements.md, line 14 (promise-p10-requirements:13)*
- "The product shall allow the user to select a language upon accessing the product."  
  *promise-p10-requirements.md, line 56 (promise-p10-requirements:55)*
- Why: Proposed in 2 of 3 readings of its topic group ("duplicate requirement"), near-identical sentences. Kev decision model: P(contradicts) = 0.04. Verifier (gpt-oss): Both requirements are satisfied by the same language selection feature. Text rule subset: one is a narrower copy of the other.
