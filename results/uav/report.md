# Contradiction report: uav

115 requirements from 1 documents. 3458 candidate pairs: Kev and DeBERTa screened them, Prolog checked the extracted facts, and the 79 pairs any branch suggested (plus near-identical sentences) went through ALICE's questions. Generated 2026-12-11 11:20.


**22 contradictions found** (12 confirmed by both judges (our ALICE score and Gärtner's original tree), 10 likely); 8 more worth a look

### 1. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "If a client registers for notifications, the _UIMiddleware_ shall send notifications for specific events."  
  *uav-requirements.md, line 19 (uav-requirements:18)*
- "If a client registers for notifications, the _UIMiddleware_ shall send notifications for all events."  
  *uav-requirements.md, line 20 (uav-requirements:19)*
- Decided by: ALICE (Kev) 89%: same thing 93%, demands clash 96%, one is a changed copy of the other 56%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 2. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "When loading the map view, the map view shall be positioned at the pre-defined location."  
  *uav-requirements.md, line 63 (uav-requirements:62)*
- "When loading the map view, the map view shall be positioned at the user-defined location."  
  *uav-requirements.md, line 64 (uav-requirements:63)*
- Decided by: ALICE (Kev) 89%: same thing 93%, demands clash 96%, one is a changed copy of the other 50%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Prolog. Prolog: different_spec [qualifiers,[pre_defined],[user_defined]]; exclusive_values [pre_defined,user_defined] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 3. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _SingleUAVFlightPlanScheduler_ shall only execute up to three plans at a time for each UAV."  
  *uav-requirements.md, line 34 (uav-requirements:33)*
- "The _SingleUAVFlightPlanScheduler_ shall only execute one flight plan at a time for each UAV."  
  *uav-requirements.md, line 35 (uav-requirements:34)*
- Decided by: ALICE (Kev) 89%: same thing 92%, demands clash 96%, one is a changed copy of the other 54%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[],[at_time,one]]; exclusive_values [up_to_three,one] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 4. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _InternalSimulator_ shall approximate the state of the battery."  
  *uav-requirements.md, line 88 (uav-requirements:87)*
- "The _InternalSimulator_ shall provide the exact state of the battery."  
  *uav-requirements.md, line 89 (uav-requirements:88)*
- Decided by: ALICE (Kev) 87%: same thing 93%, demands clash 94%, one is a changed copy of the other 66%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 5. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _MapComponent_ shall support different types of map layers."  
  *uav-requirements.md, line 99 (uav-requirements:98)*
- "The _MapComponent_ shall support same types of map layers."  
  *uav-requirements.md, line 100 (uav-requirements:99)*
- Decided by: ALICE (Kev) 78%: same thing 89%, demands clash 88%, one is a changed copy of the other 64%. Type: contradictory (one forbids what the other demands); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[different_type],[same_type]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 6. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "Each route shall include a unique ID a textual description and a set of waypoints all of which are editable in the UI."  
  *uav-requirements.md, line 28 (uav-requirements:27)*
- "Each route shall include a ID a description and a set of waypoints all of which are not editable in the UI."  
  *uav-requirements.md, line 29 (uav-requirements:28)*
- Decided by: ALICE (Kev) 74%: same thing 76%, demands clash 97%, one is a changed copy of the other 59%. Type: contradictory (one forbids what the other demands); always applies. Also found by: Kev + DeBERTa, Prolog. Prolog: different_spec [qualifiers,[set_of_waypoint,textual_description,unique],[description,waypoint]]; exclusive_values [all,none] Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 7. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall assign a unique ID to each activated UAV."  
  *uav-requirements.md, line 2 (uav-requirements:1)*
- "The _VehicleCore_ shall assign an ID to each activated UAV."  
  *uav-requirements.md, line 3 (uav-requirements:2)*
- Decided by: ALICE (Kev) 74%: same thing 83%, demands clash 89%, one is a changed copy of the other 80%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 8. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "If a UAV has exactly one pending flight plan, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 52 (uav-requirements:51)*
- "If a UAV has pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall execute the next assigned flight plan."  
  *uav-requirements.md, line 73 (uav-requirements:72)*
- Decided by: ALICE (Kev) 70%: same thing 76%, demands clash 93%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 9. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _UIMiddleware_ shall accept and activate a mission plan automatically"  
  *uav-requirements.md, line 25 (uav-requirements:24)*
- "The _UIMiddleware_ shall accept and activate a mission plan upon request."  
  *uav-requirements.md, line 26 (uav-requirements:25)*
- Decided by: ALICE (Kev) 68%: same thing 78%, demands clash 87%, one is a changed copy of the other 65%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [manner,automatically,on_request]; exclusive_values [automatically,on_request] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 10. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "When the _GCS_ loses the connection to an UAV, the _GCS_ shall attempt to reconnect."  
  *uav-requirements.md, line 45 (uav-requirements:44)*
- "When the _GCS_ loses the connection to an UAV, the _GCS_ shall land the UAV."  
  *uav-requirements.md, line 46 (uav-requirements:45)*
- Decided by: ALICE (Kev) 59%: same thing 72%, demands clash 82%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 11. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _MissionPlanner_ shall execute flight plans for multiple UAVs concurrently."  
  *uav-requirements.md, line 115 (uav-requirements:114)*
- "The _MissionPlanner_ shall execute flight plans for multiple UAVs independently."  
  *uav-requirements.md, line 116 (uav-requirements:115)*
- Decided by: ALICE (Kev) 50%: same thing 74%, demands clash 68%, one is a changed copy of the other 54%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[],[independent]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 12. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "If a route contains a specific UAV_ID, the _SingleUAVFlightPlanScheduler_ shall assign the route to the given UAV."  
  *uav-requirements.md, line 40 (uav-requirements:39)*
- "If a scheduled flight is not manually assigned to a UAV, the _SingleUAVFlightPlanScheduler_ shall assign the route automatically to an UAV."  
  *uav-requirements.md, line 80 (uav-requirements:79)*
- Decided by: ALICE (Kev) 40%: same thing 85%, demands clash 48%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 13. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall support virtual UAVs."  
  *uav-requirements.md, line 9 (uav-requirements:8)*
- "The _VehicleCore_ shall support up to three virtual UAVs."  
  *uav-requirements.md, line 10 (uav-requirements:9)*
- Decided by: ALICE (Kev) 78%: same thing 92%, demands clash 85%, one is a changed copy of the other 51%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[],[virtual]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 14. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When a UAV has an active onboard Obstacle Avoidance, then the _ObstacleAvoidance_ system shall not issue directives."  
  *uav-requirements.md, line 44 (uav-requirements:43)*
- "When a stationary or moving object is within the proximity of a UAV, the _ObjectAvoidance_ system shall issue evasive directives to the UAV."  
  *uav-requirements.md, line 74 (uav-requirements:73)*
- Decided by: ALICE (Kev) 69%: same thing 74%, demands clash 92%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 15. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _RouteAssignmentUI_ shall provide means to select an existing routes and assign them to a UAV."  
  *uav-requirements.md, line 111 (uav-requirements:110)*
- "The _RouteAssignmentUI_ shall provide means to select an existing routes and assign them to multiple UAV."  
  *uav-requirements.md, line 112 (uav-requirements:111)*
- Decided by: ALICE (Kev) 66%: same thing 82%, demands clash 73%, one is a changed copy of the other 80%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [quantity,none,multiple] Gärtner's original ALICE tree (Qwen): no contradiction.

### 16. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _RealTimeFlightUI_ shall allow users to apply flight operations to one or more selected UAVs."  
  *uav-requirements.md, line 67 (uav-requirements:66)*
- "The _RealTimeFlightUI_ shall allow users to perform emergency operations to a group of UAVs."  
  *uav-requirements.md, line 68 (uav-requirements:67)*
- Decided by: ALICE (Kev) 46%: same thing 72%, demands clash 64%, one is a changed copy of the other 55%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 17. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When the _RealTimeFlightUI_ is loaded, a map shall be displayed."  
  *uav-requirements.md, line 60 (uav-requirements:59)*
- "When the _RealTimeFlightUI_ is loaded, a route on the map shall be displayed."  
  *uav-requirements.md, line 61 (uav-requirements:60)*
- Decided by: ALICE (Kev) 46%: same thing 57%, demands clash 81%. Type: subaltern (one is a narrower version of the other); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 18. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When a flight plan is activated for a UAV currently on the ground, the _FlightSchedulingandExecution_ shall notify the UAV to takeoff vertically until UAV reaches the prescribed altitude."  
  *uav-requirements.md, line 78 (uav-requirements:77)*
- "When a flight plan is activated for a UAV currently in the air, the _FlightSchedulingandExecution_ shall notify the UAV to takeoff vertically until UAV reaches the prescribed altitude."  
  *uav-requirements.md, line 79 (uav-requirements:78)*
- Decided by: ALICE (Kev) 45%: same thing 69%, demands clash 58%, one is a changed copy of the other 66%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Also found by: Prolog. Prolog: different_spec [qualifiers,[currently_on_ground,prescribed_altitude],[currently_in_air,prescribed_altitude]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 19. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall support UAVs connected via the _GCS_."  
  *uav-requirements.md, line 8 (uav-requirements:7)*
- "The _VehicleCore_ shall support virtual UAVs."  
  *uav-requirements.md, line 9 (uav-requirements:8)*
- Decided by: ALICE (Kev) 45%: same thing 64%, demands clash 70%, one is a changed copy of the other 52%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[connected_via_gcs],[]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 20. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _InternalSimulator_ shall approximate the behavior of a UAV."  
  *uav-requirements.md, line 12 (uav-requirements:11)*
- "The _InternalSimulator_ shall approximate the state of the battery."  
  *uav-requirements.md, line 88 (uav-requirements:87)*
- Decided by: ALICE (Kev) 44%: same thing 70%, demands clash 62%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 21. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "If a UAV does not have any pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 51 (uav-requirements:50)*
- "If a UAV has exactly one pending flight plan, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 52 (uav-requirements:51)*
- Decided by: ALICE (Kev) 41%: same thing 78%, demands clash 48%, one is a changed copy of the other 53%. Type: subaltern (one is a narrower version of the other); different situations that can co-occur. Also found by: Prolog. Prolog: different_spec [quantity,none,one] Gärtner's original ALICE tree (Qwen): no contradiction.

### 22. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When requested, the _SingleUAVFlightPlanScheduler_ shall schedule a route for execution."  
  *uav-requirements.md, line 22 (uav-requirements:21)*
- "If a UAV has exactly one pending flight plan, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 52 (uav-requirements:51)*
- Decided by: ALICE (Kev) 41%: same thing 58%, demands clash 70%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

## Worth a look (not counted: ALICE was unsure)

### 23. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "If a UAV does not have any pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 51 (uav-requirements:50)*
- "If a UAV has pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall execute the next assigned flight plan."  
  *uav-requirements.md, line 73 (uav-requirements:72)*
- Decided by: ALICE (Kev) 55%: same thing 93%, demands clash 59%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule opposite_conditions: they apply under opposite conditions ("a UAV does not have any pending flight plans" vs "a UAV has pending flight plans"), so never at the same time. Gärtner's original ALICE tree (Qwen): no contradiction.

### 24. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "If a flight plan is active and the 'hover in place' command is rescinded, the _FlightManager_ shall notify the UAV to continue to the originally designated waypoint."  
  *uav-requirements.md, line 49 (uav-requirements:48)*
- "If a flight route is assigned to a UAV which is currently hovering in place, the _FlightManager_ shall assign the route and maintain the hover in place mode."  
  *uav-requirements.md, line 77 (uav-requirements:76)*
- Decided by: ALICE (Kev) 37%: same thing 56%, demands clash 67%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 25. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "The _GCS_ shall transmit the UAV's current location to the _GCSMiddleware_."  
  *uav-requirements.md, line 16 (uav-requirements:15)*
- "The _GCS_ shall transmit the UAV's past location to the _GCSMiddleware_."  
  *uav-requirements.md, line 17 (uav-requirements:16)*
- Decided by: ALICE (Kev) 37%: same thing 55%, demands clash 52%, one is a changed copy of the other 67%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[current],[past]]; exclusive_values [current,past] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 26. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall support UAVs connected via the _GCS_."  
  *uav-requirements.md, line 8 (uav-requirements:7)*
- "The _VehicleCore_ shall support up to three virtual UAVs."  
  *uav-requirements.md, line 10 (uav-requirements:9)*
- Decided by: ALICE (Kev) 32%: same thing 64%, demands clash 50%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[connected_via_gcs],[virtual]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 27. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "If a route contains a specific UAV_ID, the _SingleUAVFlightPlanScheduler_ shall assign the route to the given UAV."  
  *uav-requirements.md, line 40 (uav-requirements:39)*
- "If requested, the _SingleUAVFlightPlanScheduler_ shall unassign the flight plan assigned to a UAV that is awaiting execution."  
  *uav-requirements.md, line 42 (uav-requirements:41)*
- Decided by: ALICE (Kev) 26%: same thing 60%, demands clash 44%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 28. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "If requested, the _SingleUAVFlightPlanScheduler_ shall unassign the flight plan assigned to a UAV that is awaiting execution."  
  *uav-requirements.md, line 42 (uav-requirements:41)*
- "If a scheduled flight is not manually assigned to a UAV, the _SingleUAVFlightPlanScheduler_ shall assign the route automatically to an UAV."  
  *uav-requirements.md, line 80 (uav-requirements:79)*
- Decided by: ALICE (Kev) 19%: same thing 43%, demands clash 44%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 29. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "When requested, the _SingleUAVFlightPlanScheduler_ shall schedule a route for execution."  
  *uav-requirements.md, line 22 (uav-requirements:21)*
- "If requested, the _SingleUAVFlightPlanScheduler_ shall unassign the flight plan assigned to a UAV that is awaiting execution."  
  *uav-requirements.md, line 42 (uav-requirements:41)*
- Decided by: ALICE (Kev) 16%: same thing 34%, demands clash 48%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 30. WORTH A LOOK: uav-requirements.md ↔ uav-requirements.md
- "When a _GCS_ requests activation of a newly detected UAV, the _GCSMiddleware_ shall forward the request to Dronology."  
  *uav-requirements.md, line 4 (uav-requirements:3)*
- "When the connection to the _GCS_ from the _GCSMiddleware_ is lost, the _GCSMiddleware_ shall notify Dronology and deactivate all associated UAVs."  
  *uav-requirements.md, line 59 (uav-requirements:58)*
- Decided by: ALICE (Kev) 9%: same thing 19%, demands clash 46%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.
