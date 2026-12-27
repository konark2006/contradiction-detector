# Contradiction report: pure

67 requirements from 1 documents. Qwen read the requirements in 4 topic groups (3 times each); with the other sources this gave 57 candidate pairs. The Kev decision model scored all 57 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 18:57.

**6 contradictions found** (3 confirmed, 3 likely); 0 more worth a look

### 1. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off all the units"  
  *pure-requirements.md, line 4 (pure-requirements:3)*
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off any unit"  
  *pure-requirements.md, line 5 (pure-requirements:4)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 1 demands turning off 'all' units, while Requirement 2 forbids this by allowing the action to be applied to 'any' unit."), near-identical sentences. Kev decision model: P(contradicts) = 0.34. Verifier (gpt-oss): cannot satisfy both simultaneously.

### 2. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "If the operational history report is selected, the THEMAS system shall select all the events from the event database, sort the events by date and time, and create the ASCII report file."  
  *pure-requirements.md, line 64 (pure-requirements:63)*
- "If the operational history report is selected, the THEMAS system shall select a few events from the event database, sort the events by date and time, and create the ASCII report file."  
  *pure-requirements.md, line 65 (pure-requirements:64)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 11 mandates selecting 'all' events for an operational history report, while Requirement 12 mandates selecting 'a few' events for the same report type, creating a direct contradiction in da"), near-identical sentences. Kev decision model: P(contradicts) = 0.79. Verifier (gpt-oss): Both rules require the same trigger but prescribe mutually exclusive actions (all vs. few events). Text rule subset: one is a narrower copy of the other.

### 3. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "If the system detects an invalid temperature, Generate_Alarm_Data shall output a continuous series of alternating 500 Hz and 700 Hz beeps on the supervisor’s computer."  
  *pure-requirements.md, line 51 (pure-requirements:50)*
- "If the system detects a temperature limit has been exceeded, Generate_Alarm_Data shall output a continuous series of alternating 1000 Hz and 1500 Hz beeps on the supervisor’s computer."  
  *pure-requirements.md, line 53 (pure-requirements:52)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 18 demands a 500/700 Hz beep for invalid temperature, while Requirement 19 demands a 1000/1500 Hz beep for exceeded limits; since the definitions of 'invalid' and 'exceeded' conflict in re"), near-identical sentences. Rule candidate: quantity: 500 vs 1000 and. Kev decision model: P(contradicts) = 0.31. Verifier (gpt-oss): The two rules apply to distinct conditions and can coexist.

### 4. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If T < LO or UO < T then the THEMAS system shall recognize this condition as the temperature limit has been exceeded."  
  *pure-requirements.md, line 24 (pure-requirements:23)*
- "If T > LO or UO < T then the THEMAS system shall recognize this condition as the temperature limit has been exceeded."  
  *pure-requirements.md, line 25 (pure-requirements:24)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 13 defines the limit exceeded condition as T < LO or UO < T (strictly less), while Requirement 14 defines it as T > LO or UO < T (greater than), creating a conflict on the lower bound logi"), near-identical sentences. Kev decision model: P(contradicts) = 0.43. Verifier (gpt-oss):. Text rule operator_flip: LT vs GT.

### 5. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If that thermostat still needs a heating or cooling unit turned on, this process shall submit a request to turn that unit on."  
  *pure-requirements.md, line 37 (pure-requirements:36)*
- "If that thermostat requires no more heating or cooling unit turned on, this process shall submit a request to turn that unit on."  
  *pure-requirements.md, line 38 (pure-requirements:37)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 11 demands submitting a 'turn on' request if the thermostat needs a unit, whereas Requirement 12 demands submitting a 'turn on' request if the thermostat requires no more units; these cond"), near-identical sentences. Kev decision model: P(contradicts) = 0.60. Verifier (gpt-oss):. Text rule modality_flip: shall vs shall not.

### 6. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The themas system shall process two types of temperature data, the temperature setting and current temperature"  
  *pure-requirements.md, line 15 (pure-requirements:14)*
- "The themas system shall only process current temperature"  
  *pure-requirements.md, line 16 (pure-requirements:15)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): R1 requires processing both setting and current temperature, while R2 restricts to only current.
