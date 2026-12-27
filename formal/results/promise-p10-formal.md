# Contradiction report (formal rules): promise-p10

68 requirements from 1 documents. Qwen turned each one into a fact card; 65 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**24 contradictions found** (0 confirmed, 24 likely); 0 more worth a look

### 1. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a user to identify himself or herself as a player."  
  *promise-p10-requirements.md, line 17 (promise-p10-requirements:16)*
- "The product shall allow a user to remove himself or herself from the list of players at any time."  
  *promise-p10-requirements.md, line 19 (promise-p10-requirements:18)*
- Why: Prolog rule different_spec: [qualifiers,[identify_himself_or_herself_as_player],[himself_or_herself]]

### 2. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to initiate a game by selecting another available player from the list of players."  
  *promise-p10-requirements.md, line 21 (promise-p10-requirements:20)*
- "The product shall allow a player to position ships horizontally on their grid."  
  *promise-p10-requirements.md, line 26 (promise-p10-requirements:25)*
- Why: Prolog rule different_spec: [qualifiers,[initiate_game,select_another_available_player],[to_position_ship_horizontally_on_grid]]

### 3. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to initiate a game by selecting another available player from the list of players."  
  *promise-p10-requirements.md, line 21 (promise-p10-requirements:20)*
- "The product shall allow the player to position ships vertically on their grid."  
  *promise-p10-requirements.md, line 27 (promise-p10-requirements:26)*
- Why: Prolog rule different_spec: [qualifiers,[initiate_game,select_another_available_player],[to_position_ship_vertically]]

### 4. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to initiate a game by selecting another available player from the list of players."  
  *promise-p10-requirements.md, line 21 (promise-p10-requirements:20)*
- "The product shall allow the player to position ships diagonally on their grid"  
  *promise-p10-requirements.md, line 28 (promise-p10-requirements:27)*
- Why: Prolog rule different_spec: [qualifiers,[initiate_game,select_another_available_player],[to_position_ship_diagonally_on_grid]]

### 5. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to initiate a game by selecting another available player from the list of players."  
  *promise-p10-requirements.md, line 21 (promise-p10-requirements:20)*
- "The product shall allow a player to view other players information"  
  *promise-p10-requirements.md, line 58 (promise-p10-requirements:57)*
- Why: Prolog rule different_spec: [qualifiers,[initiate_game,select_another_available_player],[other]]

### 6. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to initiate a game by selecting another available player from the list of players."  
  *promise-p10-requirements.md, line 21 (promise-p10-requirements:20)*
- "The product shall not allow a player to view other players information"  
  *promise-p10-requirements.md, line 69 (promise-p10-requirements:68)*
- Why: Prolog rule modality_clash: [product,allow,player]

### 7. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "Once a game is initiated the product shall display a defensive grid to each player"  
  *promise-p10-requirements.md, line 22 (promise-p10-requirements:21)*
- "Once a game is initiated the product shall display an offensive grid to each player."  
  *promise-p10-requirements.md, line 23 (promise-p10-requirements:22)*
- Why: Prolog rule different_spec: [qualifiers,[defensive],[offensive]]; Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [none,all]

### 8. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "Once a game is initiated the product shall allow each player to position their 5 ships on their respective defensive grids."  
  *promise-p10-requirements.md, line 25 (promise-p10-requirements:24)*
- "Once a game is initiated the product shall allow each player to position their 5 ships anywhere on their respective defensive grids."  
  *promise-p10-requirements.md, line 67 (promise-p10-requirements:66)*
- Why: Prolog rule different_spec: [manner,none,position]

### 9. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to position ships horizontally on their grid."  
  *promise-p10-requirements.md, line 26 (promise-p10-requirements:25)*
- "The product shall allow the player to position ships vertically on their grid."  
  *promise-p10-requirements.md, line 27 (promise-p10-requirements:26)*
- Why: Prolog rule different_spec: [qualifiers,[to_position_ship_horizontally_on_grid],[to_position_ship_vertically]]

### 10. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to position ships horizontally on their grid."  
  *promise-p10-requirements.md, line 26 (promise-p10-requirements:25)*
- "The product shall allow the player to position ships diagonally on their grid"  
  *promise-p10-requirements.md, line 28 (promise-p10-requirements:27)*
- Why: Prolog rule different_spec: [qualifiers,[to_position_ship_horizontally_on_grid],[to_position_ship_diagonally_on_grid]]

### 11. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to position ships horizontally on their grid."  
  *promise-p10-requirements.md, line 26 (promise-p10-requirements:25)*
- "The product shall allow a player to view other players information"  
  *promise-p10-requirements.md, line 58 (promise-p10-requirements:57)*
- Why: Prolog rule different_spec: [qualifiers,[to_position_ship_horizontally_on_grid],[other]]

### 12. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to position ships horizontally on their grid."  
  *promise-p10-requirements.md, line 26 (promise-p10-requirements:25)*
- "The product shall not allow a player to view other players information"  
  *promise-p10-requirements.md, line 69 (promise-p10-requirements:68)*
- Why: Prolog rule modality_clash: [product,allow,player]

### 13. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow the player to position ships vertically on their grid."  
  *promise-p10-requirements.md, line 27 (promise-p10-requirements:26)*
- "The product shall allow the player to position ships diagonally on their grid"  
  *promise-p10-requirements.md, line 28 (promise-p10-requirements:27)*
- Why: Prolog rule different_spec: [qualifiers,[to_position_ship_vertically],[to_position_ship_diagonally_on_grid]]

### 14. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow the player to position ships vertically on their grid."  
  *promise-p10-requirements.md, line 27 (promise-p10-requirements:26)*
- "The product shall allow a player to view other players information"  
  *promise-p10-requirements.md, line 58 (promise-p10-requirements:57)*
- Why: Prolog rule different_spec: [qualifiers,[to_position_ship_vertically],[other]]

### 15. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow the player to position ships vertically on their grid."  
  *promise-p10-requirements.md, line 27 (promise-p10-requirements:26)*
- "The product shall not allow a player to view other players information"  
  *promise-p10-requirements.md, line 69 (promise-p10-requirements:68)*
- Why: Prolog rule modality_clash: [product,allow,player]

### 16. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow the player to position ships diagonally on their grid"  
  *promise-p10-requirements.md, line 28 (promise-p10-requirements:27)*
- "The product shall allow a player to view other players information"  
  *promise-p10-requirements.md, line 58 (promise-p10-requirements:57)*
- Why: Prolog rule different_spec: [qualifiers,[to_position_ship_diagonally_on_grid],[other]]

### 17. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow the player to position ships diagonally on their grid"  
  *promise-p10-requirements.md, line 28 (promise-p10-requirements:27)*
- "The product shall not allow a player to view other players information"  
  *promise-p10-requirements.md, line 69 (promise-p10-requirements:68)*
- Why: Prolog rule modality_clash: [product,allow,player]

### 18. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "For each turn the product shall identify one player as offensive status and one player as defensive status."  
  *promise-p10-requirements.md, line 31 (promise-p10-requirements:30)*
- "Players shall be identified only by game administrators."  
  *promise-p10-requirements.md, line 62 (promise-p10-requirements:61)*
- Why: Prolog rule only_violation: [gameadministrator,product,identify,player]

### 19. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "For each shot the product shall mark the shot as a hit or miss on the defensive grid of the defensive player."  
  *promise-p10-requirements.md, line 37 (promise-p10-requirements:36)*
- "For each shot the product shall mark the shot as a hit or miss on the offensive grid of the offensive player."  
  *promise-p10-requirements.md, line 38 (promise-p10-requirements:37)*
- Why: Prolog rule different_spec: [qualifiers,[hit_or_miss],[hit,miss]]; Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [none,all]

### 20. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "When the hit results in sinking a ship the product shall mark the ship as sunk on the defensive grid of the defensive player."  
  *promise-p10-requirements.md, line 40 (promise-p10-requirements:39)*
- "When the hit results in sinking a ship the product shall mark the ship as sunk on the offensive grid of the offensive player."  
  *promise-p10-requirements.md, line 42 (promise-p10-requirements:41)*
- Why: Prolog rule different_spec: [target,defensivegrid,offensivegrid]

### 21. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "If the shot was marked as a hit the product shall allow the offensive player to define a shot."  
  *promise-p10-requirements.md, line 43 (promise-p10-requirements:42)*
- "If the shot was marked as a hit the product shall allow the offensive player to define another shot."  
  *promise-p10-requirements.md, line 65 (promise-p10-requirements:64)*
- Why: Prolog rule different_spec: [qualifiers,[offensive],[another]]

### 22. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "If the shot was marked as a miss the product shall change the status of the offensive player to defensive"  
  *promise-p10-requirements.md, line 44 (promise-p10-requirements:43)*
- "If the shot was marked as a miss the product shall change the status of the defensive player to offensive"  
  *promise-p10-requirements.md, line 45 (promise-p10-requirements:44)*
- Why: Prolog rule different_spec: [qualifiers,[defensive,offensive_player],[defensive_player,offensive]]

### 23. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "When a game is ended the product shall allow each player to identify himself or herself as an available player in the list of players."  
  *promise-p10-requirements.md, line 51 (promise-p10-requirements:50)*
- "When a game is ended the product shall allow each player to remove himself or herself from the list of players."  
  *promise-p10-requirements.md, line 52 (promise-p10-requirements:51)*
- Why: Prolog rule different_spec: [qualifiers,[available,each],[each,himself_or_herself]]; Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [none,all]

### 24. LIKELY: promise-p10-requirements.md ↔ promise-p10-requirements.md
- "The product shall allow a player to view other players information"  
  *promise-p10-requirements.md, line 58 (promise-p10-requirements:57)*
- "The product shall not allow a player to view other players information"  
  *promise-p10-requirements.md, line 69 (promise-p10-requirements:68)*
- Why: Prolog rule modality_clash: [product,allow,player]
