# Contradiction report (formal rules): uav

115 requirements from 1 documents. Qwen turned each one into a fact card; 115 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**13 contradictions found** (0 confirmed, 13 likely); 0 more worth a look

### 1. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _RouteAssignmentUI_ shall provide means to select an existing routes and assign them to a UAV."  
  *uav-requirements.md, line 111 (uav-requirements:110)*
- "The _RouteAssignmentUI_ shall provide means to select an existing routes and assign them to multiple UAV."  
  *uav-requirements.md, line 112 (uav-requirements:111)*
- Why: Prolog rule different_spec: [quantity,none,multiple]

### 2. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _MissionPlanner_ shall execute flight plans for multiple UAVs concurrently."  
  *uav-requirements.md, line 115 (uav-requirements:114)*
- "The _MissionPlanner_ shall execute flight plans for multiple UAVs independently."  
  *uav-requirements.md, line 116 (uav-requirements:115)*
- Why: Prolog rule different_spec: [qualifiers,[],[independent]]

### 3. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _GCS_ shall transmit the UAV's current location to the _GCSMiddleware_."  
  *uav-requirements.md, line 16 (uav-requirements:15)*
- "The _GCS_ shall transmit the UAV's past location to the _GCSMiddleware_."  
  *uav-requirements.md, line 17 (uav-requirements:16)*
- Why: Prolog rule different_spec: [qualifiers,[current],[past]]; Prolog rule exclusive_values: [current,past]

### 4. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _UIMiddleware_ shall accept and activate a mission plan automatically"  
  *uav-requirements.md, line 25 (uav-requirements:24)*
- "The _UIMiddleware_ shall accept and activate a mission plan upon request."  
  *uav-requirements.md, line 26 (uav-requirements:25)*
- Why: Prolog rule different_spec: [manner,automatically,on_request]; Prolog rule exclusive_values: [automatically,on_request]

### 5. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "Each route shall include a unique ID a textual description and a set of waypoints all of which are editable in the UI."  
  *uav-requirements.md, line 28 (uav-requirements:27)*
- "Each route shall include a ID a description and a set of waypoints all of which are not editable in the UI."  
  *uav-requirements.md, line 29 (uav-requirements:28)*
- Why: Prolog rule different_spec: [qualifiers,[set_of_waypoint,textual_description,unique],[description,waypoint]]; Prolog rule exclusive_values: [all,none]

### 6. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _SingleUAVFlightPlanScheduler_ shall only execute up to three plans at a time for each UAV."  
  *uav-requirements.md, line 34 (uav-requirements:33)*
- "The _SingleUAVFlightPlanScheduler_ shall only execute one flight plan at a time for each UAV."  
  *uav-requirements.md, line 35 (uav-requirements:34)*
- Why: Prolog rule different_spec: [qualifiers,[],[at_time,one]]; Prolog rule exclusive_values: [up_to_three,one]

### 7. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "If a UAV does not have any pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 51 (uav-requirements:50)*
- "If a UAV has exactly one pending flight plan, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 52 (uav-requirements:51)*
- Why: Prolog rule different_spec: [quantity,none,one]

### 8. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When loading the map view, the map view shall be positioned at the pre-defined location."  
  *uav-requirements.md, line 63 (uav-requirements:62)*
- "When loading the map view, the map view shall be positioned at the user-defined location."  
  *uav-requirements.md, line 64 (uav-requirements:63)*
- Why: Prolog rule different_spec: [qualifiers,[pre_defined],[user_defined]]; Prolog rule exclusive_values: [pre_defined,user_defined]

### 9. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall support UAVs connected via the _GCS_."  
  *uav-requirements.md, line 8 (uav-requirements:7)*
- "The _VehicleCore_ shall support virtual UAVs."  
  *uav-requirements.md, line 9 (uav-requirements:8)*
- Why: Prolog rule different_spec: [qualifiers,[connected_via_gcs],[]]

### 10. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall support UAVs connected via the _GCS_."  
  *uav-requirements.md, line 8 (uav-requirements:7)*
- "The _VehicleCore_ shall support up to three virtual UAVs."  
  *uav-requirements.md, line 10 (uav-requirements:9)*
- Why: Prolog rule different_spec: [qualifiers,[connected_via_gcs],[virtual]]

### 11. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When a flight plan is activated for a UAV currently on the ground, the _FlightSchedulingandExecution_ shall notify the UAV to takeoff vertically until UAV reaches the prescribed altitude."  
  *uav-requirements.md, line 78 (uav-requirements:77)*
- "When a flight plan is activated for a UAV currently in the air, the _FlightSchedulingandExecution_ shall notify the UAV to takeoff vertically until UAV reaches the prescribed altitude."  
  *uav-requirements.md, line 79 (uav-requirements:78)*
- Why: Prolog rule different_spec: [qualifiers,[currently_on_ground,prescribed_altitude],[currently_in_air,prescribed_altitude]]

### 12. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _VehicleCore_ shall support virtual UAVs."  
  *uav-requirements.md, line 9 (uav-requirements:8)*
- "The _VehicleCore_ shall support up to three virtual UAVs."  
  *uav-requirements.md, line 10 (uav-requirements:9)*
- Why: Prolog rule different_spec: [qualifiers,[],[virtual]]

### 13. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _MapComponent_ shall support different types of map layers."  
  *uav-requirements.md, line 99 (uav-requirements:98)*
- "The _MapComponent_ shall support same types of map layers."  
  *uav-requirements.md, line 100 (uav-requirements:99)*
- Why: Prolog rule different_spec: [qualifiers,[different_type],[same_type]]
