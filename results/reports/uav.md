# Contradiction report: uav

115 requirements from 1 documents. Qwen read the requirements in 8 topic groups (3 times each); with the other sources this gave 73 candidate pairs. gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 19:30.

**13 contradictions found** (6 confirmed, 7 likely); 0 more worth a look

### 1. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _MissionPlanner_ shall execute flight plans for multiple UAVs concurrently."  
  *uav-requirements.md, line 115 (uav-requirements:114)*
- "The _MissionPlanner_ shall execute flight plans for multiple UAVs independently."  
  *uav-requirements.md, line 116 (uav-requirements:115)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 22 states flight plans for multiple UAVs must be executed concurrently, while Requirement 23 states they must be executed independently (implying non-concurrent or isolated execution), cre"), near-identical sentences. Verifier (gpt-oss): R1 requires concurrent execution while R2 requires independent execution, which cannot both be satisfied simultaneously.

### 2. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _SingleUAVFlightPlanScheduler_ shall only execute up to three plans at a time for each UAV."  
  *uav-requirements.md, line 34 (uav-requirements:33)*
- "The _SingleUAVFlightPlanScheduler_ shall only execute one flight plan at a time for each UAV."  
  *uav-requirements.md, line 35 (uav-requirements:34)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 2 allows executing up to three plans at a time, while Requirement 3 forbids this by stating only one plan can be executed at a time."), near-identical sentences. Verifier (gpt-oss): The stricter rule (one plan) satisfies the looser rule (up to three).

### 3. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "When a UAV has an active onboard Obstacle Avoidance, then the _ObstacleAvoidance_ system shall not issue directives."  
  *uav-requirements.md, line 44 (uav-requirements:43)*
- "When a stationary or moving object is within the proximity of a UAV, the _ObjectAvoidance_ system shall issue evasive directives to the UAV."  
  *uav-requirements.md, line 74 (uav-requirements:73)*
- Why: Proposed in 3 of 3 readings of its topic group ("When a UAV has an active onboard Obstacle Avoidance, the system forbids the ObstacleAvoidance system from issuing directives (10), whereas the presence of a stationary or moving object within proximit"). Verifier (gpt-oss): the rules refer to different avoidance systems.

### 4. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "When the _GCS_ loses the connection to an UAV, the _GCS_ shall attempt to reconnect."  
  *uav-requirements.md, line 45 (uav-requirements:44)*
- "When the _GCS_ loses the connection to an UAV, the _GCS_ shall land the UAV."  
  *uav-requirements.md, line 46 (uav-requirements:45)*
- Why: Proposed in 3 of 3 readings of its topic group ("When the GCS loses connection to a UAV, the system demands that the GCS attempt to reconnect (11), whereas the same condition forbids the GCS from landing the UAV (12) as they are mutually exclusive a"), near-identical sentences. Verifier (gpt-oss): Both rules require the GCS to take mutually exclusive actions (reconnect vs. land) when the same event occurs, so no single behaviour can satisfy both.

### 5. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "If a client registers for notifications, the _UIMiddleware_ shall send notifications for specific events."  
  *uav-requirements.md, line 19 (uav-requirements:18)*
- "If a client registers for notifications, the _UIMiddleware_ shall send notifications for all events."  
  *uav-requirements.md, line 20 (uav-requirements:19)*
- Why: Proposed in 2 of 3 readings of its topic group ("sending notifications for specific events vs sending notifications for all events"), near-identical sentences. Verifier (gpt-oss): R1 requires specific events while R2 requires all events, which cannot both be satisfied. Text rule subset: one is a narrower copy of the other.

### 6. ✓ CONFIRMED: uav-requirements.md ↔ uav-requirements.md
- "The _InternalSimulator_ shall approximate the state of the battery."  
  *uav-requirements.md, line 88 (uav-requirements:87)*
- "The _InternalSimulator_ shall provide the exact state of the battery."  
  *uav-requirements.md, line 89 (uav-requirements:88)*
- Why: Proposed in 2 of 3 readings of its topic group ("approximate the state of the battery vs provide the exact state of the battery"), near-identical sentences. Verifier (gpt-oss): The simulator cannot both approximate and provide an exact state simultaneously.

### 7. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "Each route shall include a unique ID a textual description and a set of waypoints all of which are editable in the UI."  
  *uav-requirements.md, line 28 (uav-requirements:27)*
- "Each route shall include a ID a description and a set of waypoints all of which are not editable in the UI."  
  *uav-requirements.md, line 29 (uav-requirements:28)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 3 demands that all waypoints in a route are editable, while Requirement 4 forbids this by stating they are not editable."), near-identical sentences. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 8. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _UIMiddleware_ shall accept and activate a mission plan automatically"  
  *uav-requirements.md, line 25 (uav-requirements:24)*
- "The _UIMiddleware_ shall accept and activate a mission plan upon request."  
  *uav-requirements.md, line 26 (uav-requirements:25)*
- Why: Proposed in 1 of 3 readings of its topic group ("The system both mandates automatic activation ('automatically') and conditional activation ('upon request') for the same action (activating a mission plan), creating a conflict between an unconditiona"), near-identical sentences. Verifier (gpt-oss): automatic activation conflicts with requested activation.

### 9. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "If a UAV does not have any pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 51 (uav-requirements:50)*
- "If a UAV has exactly one pending flight plan, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 52 (uav-requirements:51)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 10. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "If a UAV has exactly one pending flight plan, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall notify the UAV to hover in place."  
  *uav-requirements.md, line 52 (uav-requirements:51)*
- "If a UAV has pending flight plans, then when the UAV reaches the final waypoint of UAV's current flight plan, the _SingleUAVFlightPlanScheduler_ shall execute the next assigned flight plan."  
  *uav-requirements.md, line 73 (uav-requirements:72)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): Both rules trigger on the same situation but prescribe mutually exclusive actions.

### 11. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "When loading the map view, the map view shall be positioned at the pre-defined location."  
  *uav-requirements.md, line 63 (uav-requirements:62)*
- "When loading the map view, the map view shall be positioned at the user-defined location."  
  *uav-requirements.md, line 64 (uav-requirements:63)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): The map view cannot be positioned at both the pre‑defined and the user‑defined location at the same time.

### 12. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "The _MapComponent_ shall support different types of map layers."  
  *uav-requirements.md, line 99 (uav-requirements:98)*
- "The _MapComponent_ shall support same types of map layers."  
  *uav-requirements.md, line 100 (uav-requirements:99)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Verifier (gpt-oss): The two requirements contradict each other.

### 13. LIKELY: uav-requirements.md ↔ uav-requirements.md
- "Each route shall include a ID a description and a set of waypoints all of which are not editable in the UI."  
  *uav-requirements.md, line 29 (uav-requirements:28)*
- "The _RouteCreationUI_ shall allow the user to create and modify a route."  
  *uav-requirements.md, line 31 (uav-requirements:30)*
- Why: Proposed in 0 of 3 readings of its topic group. Verifier (gpt-oss): R1 forbids editing routes in the UI while R2 requires editing, so they conflict.
