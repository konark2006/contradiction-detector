# Contradiction report: pure

67 requirements from 1 documents. 1329 candidate pairs: Kev and DeBERTa screened them, Prolog checked the extracted facts, and the 65 pairs any branch suggested (plus near-identical sentences) went through ALICE's questions. Generated 2026-12-11 11:20.


**19 contradictions found** (11 confirmed by both judges (our ALICE score and Gärtner's original tree), 8 likely); 9 more worth a look

### 1. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "If the operational history report is selected, the THEMAS system shall select all the events from the event database, sort the events by date and time, and create the ASCII report file."  
  *pure-requirements.md, line 64 (pure-requirements:63)*
- "If the operational history report is selected, the THEMAS system shall select a few events from the event database, sort the events by date and time, and create the ASCII report file."  
  *pure-requirements.md, line 65 (pure-requirements:64)*
- Decided by: ALICE (Kev) 88%: same thing 91%, demands clash 97%, one is a changed copy of the other 58%. Type: contrary (different demands for the same thing); same situation. Also found by: Prolog. Prolog: different_spec [qualifiers,[all,from_event_database],[ascii]]; exclusive_values [all,none] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 2. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "If the system detects an invalid temperature, Generate_Alarm_Data shall output a continuous series of alternating 500 Hz and 700 Hz beeps on the supervisor’s computer."  
  *pure-requirements.md, line 51 (pure-requirements:50)*
- "If the system detects a temperature limit has been exceeded, Generate_Alarm_Data shall output a continuous series of alternating 1000 Hz and 1500 Hz beeps on the supervisor’s computer."  
  *pure-requirements.md, line 53 (pure-requirements:52)*
- Decided by: ALICE (Kev) 83%: same thing 95%, demands clash 87%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 3. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "The THEMAS system shall record each event by a description and the current system time for that event."  
  *pure-requirements.md, line 57 (pure-requirements:56)*
- "The THEMAS system should record each event by a description for that event."  
  *pure-requirements.md, line 58 (pure-requirements:57)*
- Decided by: ALICE (Kev) 68%: same thing 88%, demands clash 77%, one is a changed copy of the other 55%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[current_system_time],[by_description]]; exclusive_values [all,none]; exclusive_values [none,all] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 4. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "In order to provide an indication of the status of the heating or cooling unit back to the requesting thermostat, Generate_H/C_Signal shall output the status information of the heating or cooling unit."  
  *pure-requirements.md, line 43 (pure-requirements:42)*
- "In order to provide an indication of the status of the heating or cooling unit back to the requesting thermostat, Generate_H/C_Signal should output the status information of the heating unit."  
  *pure-requirements.md, line 44 (pure-requirements:43)*
- Decided by: ALICE (Kev) 66%: same thing 81%, demands clash 82%, one is a changed copy of the other 76%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[heating_or_cooling_unit],[heating_unit]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 5. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "The supervisor’s interface to the THEMAS system shall provide a mechanism to select between an operational history report or a statistical summary report."  
  *pure-requirements.md, line 62 (pure-requirements:61)*
- "The supervisor’s interface to the THEMAS system shall provide a mechanism to select between an operational history report or a dynamic summary report."  
  *pure-requirements.md, line 63 (pure-requirements:62)*
- Decided by: ALICE (Kev) 65%: same thing 84%, demands clash 77%, one is a changed copy of the other 67%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[to_select_between_operational_history_report_or_statistical_summary_report],[to_select_between_operational_history_report_or_dynamic_summary_report]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 6. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "The themas system shall process two types of temperature data, the temperature setting and current temperature"  
  *pure-requirements.md, line 15 (pure-requirements:14)*
- "The themas system shall only process current temperature"  
  *pure-requirements.md, line 16 (pure-requirements:15)*
- Decided by: ALICE (Kev) 62%: same thing 63%, demands clash 98%, one is a changed copy of the other 53%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 7. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "The maximum number of concurrently running units shall be read from the initialization file and stored in the THEMAS system."  
  *pure-requirements.md, line 2 (pure-requirements:1)*
- "The maximum number of concurrently running units must be read from the initialization file and replicated in the THEMAS system."  
  *pure-requirements.md, line 3 (pure-requirements:2)*
- Decided by: ALICE (Kev) 60%: same thing 88%, demands clash 43%, one is a changed copy of the other 68%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 8. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "This system event shall consist of a description of the event type (a request denied event), a designation of the thermostat that made the request, and a designation of the heating or cooling unit that was not turned on."  
  *pure-requirements.md, line 40 (pure-requirements:39)*
- "This system event shall consist of a description of the event type (a request denied event), and a designation of the heating or cooling unit that was not turned on."  
  *pure-requirements.md, line 41 (pure-requirements:40)*
- Decided by: ALICE (Kev) 51%: same thing 56%, demands clash 92%, one is a changed copy of the other 58%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 9. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off all the units"  
  *pure-requirements.md, line 4 (pure-requirements:3)*
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off any unit"  
  *pure-requirements.md, line 5 (pure-requirements:4)*
- Decided by: ALICE (Kev) 48%: same thing 55%, demands clash 86%, one is a changed copy of the other 64%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [manner,by_issuing_request_to_turn_off_all_unit,by_issuing_request_to_turn_off_any_unit] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 10. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off all the units"  
  *pure-requirements.md, line 4 (pure-requirements:3)*
- "When a request to turn off a heating or cooling unit is received, this process shall check the queue of waiting heating and cooling requests."  
  *pure-requirements.md, line 35 (pure-requirements:34)*
- Decided by: ALICE (Kev) 40%: same thing 52%, demands clash 77%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 11. ✓ CONFIRMED: pure-requirements.md ↔ pure-requirements.md
- "If the statistical report is selected, the THEMAS system shall present the operator with a list of available months from which to make a selection."  
  *pure-requirements.md, line 66 (pure-requirements:65)*
- "If the statistical report is selected, the THEMAS system shall present the operator with a list of available dates from which to make a selection."  
  *pure-requirements.md, line 67 (pure-requirements:66)*
- Decided by: ALICE (Kev) 40%: same thing 43%, demands clash 93%, one is a changed copy of the other 65%. Type: contrary (different demands for the same thing); same situation. Also found by: Prolog. Prolog: different_spec [qualifiers,[available_month],[available_date]] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 12. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The THEMAS system shall compare the reported temperature value to the temperature setting and detect when the temperature value exceeds the specified limits."  
  *pure-requirements.md, line 22 (pure-requirements:21)*
- "The THEMAS system must compare the reported temperature values to the temperature setting and detect when the temperature value exceeds the specified limits."  
  *pure-requirements.md, line 23 (pure-requirements:22)*
- Decided by: ALICE (Kev) 78%: same thing 98%, demands clash 17%, one is a changed copy of the other 80%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 13. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If LO < = T < = UO, then this process shall output the temperature status."  
  *pure-requirements.md, line 26 (pure-requirements:25)*
- "If LO < = T < UO, then this process shall output the temperature status."  
  *pure-requirements.md, line 27 (pure-requirements:26)*
- Decided by: ALICE (Kev) 66%: same thing 88%, demands clash 75%, one is a changed copy of the other 65%. Type: subaltern (one is a narrower version of the other); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 14. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "When a request to turn on or off a heating or cooling unit is made, Generate_H/C_Request shall generate the appropriate request to carry out that request."  
  *pure-requirements.md, line 46 (pure-requirements:45)*
- "When a request to turn off a heating or cooling unit is made, Generate_H/C_Request shall generate the appropriate request to carry out that request"  
  *pure-requirements.md, line 47 (pure-requirements:46)*
- Decided by: ALICE (Kev) 66%: same thing 81%, demands clash 76%, one is a changed copy of the other 81%. Type: subaltern (one is a narrower version of the other); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 15. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "Each time an alarm is requested, an alarm event shall be recorded."  
  *pure-requirements.md, line 54 (pure-requirements:53)*
- "If an alarm is requested for the first time, an alarm event shall be recorded."  
  *pure-requirements.md, line 55 (pure-requirements:54)*
- Decided by: ALICE (Kev) 65%: same thing 88%, demands clash 74%. Type: subaltern (one is a narrower version of the other); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 16. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The supervisor’s interface shall display the available thermostats and the individual current temperature settings."  
  *pure-requirements.md, line 59 (pure-requirements:58)*
- "The supervisor’s interface must display the thermostats and the individual temperature settings."  
  *pure-requirements.md, line 60 (pure-requirements:59)*
- Decided by: ALICE (Kev) 61%: same thing 91%, demands clash 54%, one is a changed copy of the other 66%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[available,current_temperature_setting],[individual_temperature_setting]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 17. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If that thermostat still needs a heating or cooling unit turned on, this process shall submit a request to turn that unit on."  
  *pure-requirements.md, line 37 (pure-requirements:36)*
- "If that thermostat requires no more heating or cooling unit turned on, this process shall submit a request to turn that unit on."  
  *pure-requirements.md, line 38 (pure-requirements:37)*
- Decided by: ALICE (Kev) 54%: same thing 65%, demands clash 83%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 18. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If the current temperature value is strictly less than the lower value of the valid temperature range or if the received temperature value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the current temperature value as an invalid temperature and shall output an invalid temperature status.; Otherwise, the THEMAS system shall output a valid temperature status."  
  *pure-requirements.md, line 18 (pure-requirements:17)*
- "If the current temperature value is less than the lower value of the valid temperature range or if the received temperature value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the current temperature value as an invalid temperature and shall output an invalid temperature status.; Otherwise, the THEMAS system shall output a valid temperature status."  
  *pure-requirements.md, line 19 (pure-requirements:18)*
- Decided by: ALICE (Kev) 50%: same thing 87%, demands clash 57%, one is a changed copy of the other 52%. Type: subaltern (one is a narrower version of the other); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 19. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If T < LO or UO < T then the THEMAS system shall recognize this condition as the temperature limit has been exceeded."  
  *pure-requirements.md, line 24 (pure-requirements:23)*
- "If T > LO or UO < T then the THEMAS system shall recognize this condition as the temperature limit has been exceeded."  
  *pure-requirements.md, line 25 (pure-requirements:24)*
- Decided by: ALICE (Kev) 34%: same thing 40%, demands clash 84%, one is a changed copy of the other 52%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Logic rule operator_flip: LT vs GT. Gärtner's original ALICE tree (Qwen): no contradiction.

## Worth a look (not counted: ALICE was unsure)

### 20. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "When a request to turn off a heating or cooling unit is received, this process shall check the queue of waiting heating and cooling requests."  
  *pure-requirements.md, line 35 (pure-requirements:34)*
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off any unit"  
  *pure-requirements.md, line 5 (pure-requirements:4)*
- Decided by: ALICE (Kev) 36%: same thing 49%, demands clash 73%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 21. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "The themas system shall only process current temperature"  
  *pure-requirements.md, line 16 (pure-requirements:15)*
- "If the temperature setting value is strictly less than the lower value of the valid temperature range or if the temperature setting value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the temperature setting as an invalid temperature and shall output an invalid temperature status.Otherwise, the THEMAS system shall realize the value for that thermostat’s temperature setting."  
  *pure-requirements.md, line 21 (pure-requirements:20)*
- Decided by: ALICE (Kev) 35%: same thing 51%, demands clash 68%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 22. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "The system shall read the intialization file and the definitions shall be derived from the initialization data in the file."  
  *pure-requirements.md, line 6 (pure-requirements:5)*
- "Establish_Valid_Temperature_Range shall read the initialization file and establish the valid temperature range from the data in it."  
  *pure-requirements.md, line 10 (pure-requirements:9)*
- Decided by: ALICE (Kev) 34%: same thing 57%, demands clash 61%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[initialization],[]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 23. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "If the settings reflect a need for a heating or cooling unit to be turned on, the process shall issue a request to turn on the appropriate unit."  
  *pure-requirements.md, line 14 (pure-requirements:13)*
- "If the queue is not empty, this process shall remove one request from the LIFO queue and check the current state of the thermostat for which the queued request was made."  
  *pure-requirements.md, line 36 (pure-requirements:35)*
- Decided by: ALICE (Kev) 25%: same thing 37%, demands clash 67%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 24. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off all the units"  
  *pure-requirements.md, line 4 (pure-requirements:3)*
- "If the maximum number of heating or cooling units is not running, this process will generate a request to turn on the requested unit."  
  *pure-requirements.md, line 34 (pure-requirements:33)*
- Decided by: ALICE (Kev) 24%: same thing 34%, demands clash 70%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 25. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "When a request to turn off a heating or cooling unit is received, this process shall check the queue of waiting heating and cooling requests."  
  *pure-requirements.md, line 35 (pure-requirements:34)*
- "If that thermostat still needs a heating or cooling unit turned on, this process shall submit a request to turn that unit on."  
  *pure-requirements.md, line 37 (pure-requirements:36)*
- Decided by: ALICE (Kev) 23%: same thing 32%, demands clash 73%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 26. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "If the current temperature value is less than the lower value of the valid temperature range or if the received temperature value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the current temperature value as an invalid temperature and shall output an invalid temperature status.; Otherwise, the THEMAS system shall output a valid temperature status."  
  *pure-requirements.md, line 19 (pure-requirements:18)*
- "If the temperature setting value is strictly less than the lower value of the valid temperature range or if the temperature setting value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the temperature setting as an invalid temperature and shall output an invalid temperature status.Otherwise, the THEMAS system shall realize the value for that thermostat’s temperature setting."  
  *pure-requirements.md, line 21 (pure-requirements:20)*
- Decided by: ALICE (Kev) 22%: same thing 38%, demands clash 58%, one is a changed copy of the other 51%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.

### 27. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "If the maximum number of heating or cooling units is not running, this process will generate a request to turn on the requested unit."  
  *pure-requirements.md, line 34 (pure-requirements:33)*
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off any unit"  
  *pure-requirements.md, line 5 (pure-requirements:4)*
- Decided by: ALICE (Kev) 21%: same thing 32%, demands clash 67%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 28. WORTH A LOOK: pure-requirements.md ↔ pure-requirements.md
- "If the current temperature value is strictly less than the lower value of the valid temperature range or if the received temperature value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the current temperature value as an invalid temperature and shall output an invalid temperature status.; Otherwise, the THEMAS system shall output a valid temperature status."  
  *pure-requirements.md, line 18 (pure-requirements:17)*
- "If the temperature setting value is strictly less than the lower value of the valid temperature range or if the temperature setting value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the temperature setting as an invalid temperature and shall output an invalid temperature status.Otherwise, the THEMAS system shall realize the value for that thermostat’s temperature setting."  
  *pure-requirements.md, line 21 (pure-requirements:20)*
- Decided by: ALICE (Kev) 20%: same thing 35%, demands clash 57%, one is a changed copy of the other 52%. Type: contrary (different demands for the same thing); same situation. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, alius contrary.
