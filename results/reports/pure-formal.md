# Contradiction report (formal rules): pure

67 requirements from 1 documents. Qwen turned each one into a fact card; 64 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:57.

**8 contradictions found** (0 confirmed, 8 likely); 0 more worth a look

### 1. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off all the units"  
  *pure-requirements.md, line 4 (pure-requirements:3)*
- "This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off any unit"  
  *pure-requirements.md, line 5 (pure-requirements:4)*
- Why: Prolog rule different_spec: [manner,by_issuing_request_to_turn_off_all_unit,by_issuing_request_to_turn_off_any_unit]

### 2. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "In order to provide an indication of the status of the heating or cooling unit back to the requesting thermostat, Generate_H/C_Signal shall output the status information of the heating or cooling unit."  
  *pure-requirements.md, line 43 (pure-requirements:42)*
- "In order to provide an indication of the status of the heating or cooling unit back to the requesting thermostat, Generate_H/C_Signal should output the status information of the heating unit."  
  *pure-requirements.md, line 44 (pure-requirements:43)*
- Why: Prolog rule different_spec: [qualifiers,[heating_or_cooling_unit],[heating_unit]]

### 3. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The system shall read the intialization file and the definitions shall be derived from the initialization data in the file."  
  *pure-requirements.md, line 6 (pure-requirements:5)*
- "Establish_Valid_Temperature_Range shall read the initialization file and establish the valid temperature range from the data in it."  
  *pure-requirements.md, line 10 (pure-requirements:9)*
- Why: Prolog rule different_spec: [qualifiers,[initialization],[]]

### 4. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The THEMAS system shall record each event by a description and the current system time for that event."  
  *pure-requirements.md, line 57 (pure-requirements:56)*
- "The THEMAS system should record each event by a description for that event."  
  *pure-requirements.md, line 58 (pure-requirements:57)*
- Why: Prolog rule different_spec: [qualifiers,[current_system_time],[by_description]]; Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [none,all]

### 5. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The supervisor’s interface shall display the available thermostats and the individual current temperature settings."  
  *pure-requirements.md, line 59 (pure-requirements:58)*
- "The supervisor’s interface must display the thermostats and the individual temperature settings."  
  *pure-requirements.md, line 60 (pure-requirements:59)*
- Why: Prolog rule different_spec: [qualifiers,[available,current_temperature_setting],[individual_temperature_setting]]

### 6. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "The supervisor’s interface to the THEMAS system shall provide a mechanism to select between an operational history report or a statistical summary report."  
  *pure-requirements.md, line 62 (pure-requirements:61)*
- "The supervisor’s interface to the THEMAS system shall provide a mechanism to select between an operational history report or a dynamic summary report."  
  *pure-requirements.md, line 63 (pure-requirements:62)*
- Why: Prolog rule different_spec: [qualifiers,[to_select_between_operational_history_report_or_statistical_summary_report],[to_select_between_operational_history_report_or_dynamic_summary_report]]

### 7. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If the operational history report is selected, the THEMAS system shall select all the events from the event database, sort the events by date and time, and create the ASCII report file."  
  *pure-requirements.md, line 64 (pure-requirements:63)*
- "If the operational history report is selected, the THEMAS system shall select a few events from the event database, sort the events by date and time, and create the ASCII report file."  
  *pure-requirements.md, line 65 (pure-requirements:64)*
- Why: Prolog rule different_spec: [qualifiers,[all,from_event_database],[ascii]]; Prolog rule exclusive_values: [all,none]

### 8. LIKELY: pure-requirements.md ↔ pure-requirements.md
- "If the statistical report is selected, the THEMAS system shall present the operator with a list of available months from which to make a selection."  
  *pure-requirements.md, line 66 (pure-requirements:65)*
- "If the statistical report is selected, the THEMAS system shall present the operator with a list of available dates from which to make a selection."  
  *pure-requirements.md, line 67 (pure-requirements:66)*
- Why: Prolog rule different_spec: [qualifiers,[available_month],[available_date]]
