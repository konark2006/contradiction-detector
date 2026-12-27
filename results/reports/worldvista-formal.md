# Contradiction report (formal rules): worldvista

75 requirements from 1 documents. Qwen turned each one into a fact card; 74 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**33 contradictions found** (0 confirmed, 33 likely); 0 more worth a look

### 1. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow medication orders to be placed and filled from local stocks of medications while providing full auditing of all medication orders within the medication profile."  
  *worldvista-half-requirements.md, line 2 (worldvista-half-requirements:1)*
- "The system shall allow medication orders to be placed and filled from local stocks of medications while providing auditing of most medication orders within the medication profile."  
  *worldvista-half-requirements.md, line 3 (worldvista-half-requirements:2)*
- Why: Prolog rule different_spec: [qualifiers,[filled,from_local_stock,placed,within_medication_profile],[audited,filled,from_local_stock,placed]]

### 2. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow medication orders to be placed and filled from local stocks of medications while providing full auditing of all medication orders within the medication profile."  
  *worldvista-half-requirements.md, line 2 (worldvista-half-requirements:1)*
- "The system must allow several orders to be placed with the ability for a user to sign for them all at once."  
  *worldvista-half-requirements.md, line 61 (worldvista-half-requirements:60)*
- Why: Prolog rule different_spec: [qualifiers,[filled,from_local_stock,placed,within_medication_profile],[several,signable]]

### 3. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall require most orders or documents, such as progress notes, reports, or health summaries, to have an electronic signature."  
  *worldvista-half-requirements.md, line 12 (worldvista-half-requirements:11)*
- "The system shall require handwritten signatures for outpatient medication orders of schedule 2 and schedule 2n controlled substances due to DEA policy."  
  *worldvista-half-requirements.md, line 8 (worldvista-half-requirements:7)*
- Why: Prolog rule different_spec: [qualifiers,[health_summarie,most,progress_note,report],[due_to_dea_policy,for_outpatient_medication_order_of_schedule_2_and_schedule_2n_controlled_substance]]

### 4. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow medication orders to be placed and filled from local stocks of medications while providing auditing of most medication orders within the medication profile."  
  *worldvista-half-requirements.md, line 3 (worldvista-half-requirements:2)*
- "The system must allow several orders to be placed with the ability for a user to sign for them all at once."  
  *worldvista-half-requirements.md, line 61 (worldvista-half-requirements:60)*
- Why: Prolog rule different_spec: [qualifiers,[audited,filled,from_local_stock,placed],[several,signable]]

### 5. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall ensure that all team members receive necessary information about a patient by using patient lists to tie notifications to teams."  
  *worldvista-half-requirements.md, line 22 (worldvista-half-requirements:21)*
- "The system shall ensure that some team members receive all information about a patient by using patient lists to tie notifications to teams."  
  *worldvista-half-requirements.md, line 23 (worldvista-half-requirements:22)*
- Why: Prolog rule different_spec: [qualifiers,[about_patient,necessary],[all,patient]]

### 6. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall check ICD and CPT code validity as of a specified date when codes are entered, when a new code set is implemented, and whenever CACs or IRM personnel choose to run the option."  
  *worldvista-half-requirements.md, line 29 (worldvista-half-requirements:28)*
- "The system shall only check ICD code validity as of a specified date when codes are entered, when a new code set is implemented, and whenever CACs or IRM personnel choose to run the option."  
  *worldvista-half-requirements.md, line 30 (worldvista-half-requirements:29)*
- Why: Prolog rule different_spec: [qualifiers,[cpt,icd,specified_date],[specified_date]]

### 7. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow physician offices to use social security numbers or medical record numbers to identify patients."  
  *worldvista-half-requirements.md, line 4 (worldvista-half-requirements:3)*
- "The system shall allow physician offices to only use social security numbers to identify patients."  
  *worldvista-half-requirements.md, line 5 (worldvista-half-requirements:4)*
- Why: Prolog rule different_spec: [qualifiers,[medical_record_number,patient,social_security_number,to_identify,to_use],[only]]

### 8. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Patient name (alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 35 (worldvista-half-requirements:34)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,info,information_alert],[based_on_column_heading,patient_name]]

### 9. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Location (patient location, if known, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 36 (worldvista-half-requirements:35)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,info,information_alert],[alphabetical,based_on_column_heading,if_known,location,patient_location,reverse_alphabetical]]

### 10. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Urgency (valued HIGH, Moderate, or low as indicated by the CPRS parameter ORB URGENCY.; TIU alerts are given a Moderate urgency value.; Other alerts without a parameter value are given an urgency of low)."  
  *worldvista-half-requirements.md, line 37 (worldvista-half-requirements:36)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,info,information_alert],[based_on_column_heading,indicated_by_cpr_parameter_orb_urgency,tiu_alert,urgency,valued_high,valued_low,valued_moderate,without_parameter_value]]

### 11. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Alert Date/Time (date/time the alert was triggered, newest to oldest or oldest to newest)."  
  *worldvista-half-requirements.md, line 38 (worldvista-half-requirements:37)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,info,information_alert],[alert_date_time,based_on_column_heading,newest_to_oldest,oldest_to_newest]]

### 12. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,info,information_alert],[alert_message,alphabetical,reverse_alphabetical,text]]

### 13. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Info (information alerts are preceded with an 'i' symbol."  
  *worldvista-half-requirements.md, line 34 (worldvista-half-requirements:33)*
- "The system shall sort notifications based on column heading: Forwarded By/When (sorts alerts alphabetically and then by time for the same forwarding person)."  
  *worldvista-half-requirements.md, line 40 (worldvista-half-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,info,information_alert],[alphabetically,by_time,forwarded]]

### 14. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Patient name (alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 35 (worldvista-half-requirements:34)*
- "The system shall sort notifications based on column heading: Location (patient location, if known, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 36 (worldvista-half-requirements:35)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,patient_name],[alphabetical,based_on_column_heading,if_known,location,patient_location,reverse_alphabetical]]

### 15. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Patient name (alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 35 (worldvista-half-requirements:34)*
- "The system shall sort notifications based on column heading: Urgency (valued HIGH, Moderate, or low as indicated by the CPRS parameter ORB URGENCY.; TIU alerts are given a Moderate urgency value.; Other alerts without a parameter value are given an urgency of low)."  
  *worldvista-half-requirements.md, line 37 (worldvista-half-requirements:36)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,patient_name],[based_on_column_heading,indicated_by_cpr_parameter_orb_urgency,tiu_alert,urgency,valued_high,valued_low,valued_moderate,without_parameter_value]]

### 16. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Patient name (alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 35 (worldvista-half-requirements:34)*
- "The system shall sort notifications based on column heading: Alert Date/Time (date/time the alert was triggered, newest to oldest or oldest to newest)."  
  *worldvista-half-requirements.md, line 38 (worldvista-half-requirements:37)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,patient_name],[alert_date_time,based_on_column_heading,newest_to_oldest,oldest_to_newest]]

### 17. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Patient name (alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 35 (worldvista-half-requirements:34)*
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,patient_name],[alert_message,alphabetical,reverse_alphabetical,text]]

### 18. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Patient name (alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 35 (worldvista-half-requirements:34)*
- "The system shall sort notifications based on column heading: Forwarded By/When (sorts alerts alphabetically and then by time for the same forwarding person)."  
  *worldvista-half-requirements.md, line 40 (worldvista-half-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,patient_name],[alphabetically,by_time,forwarded]]

### 19. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Location (patient location, if known, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 36 (worldvista-half-requirements:35)*
- "The system shall sort notifications based on column heading: Urgency (valued HIGH, Moderate, or low as indicated by the CPRS parameter ORB URGENCY.; TIU alerts are given a Moderate urgency value.; Other alerts without a parameter value are given an urgency of low)."  
  *worldvista-half-requirements.md, line 37 (worldvista-half-requirements:36)*
- Why: Prolog rule different_spec: [qualifiers,[alphabetical,based_on_column_heading,if_known,location,patient_location,reverse_alphabetical],[based_on_column_heading,indicated_by_cpr_parameter_orb_urgency,tiu_alert,urgency,valued_high,valued_low,valued_moderate,without_parameter_value]]

### 20. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Location (patient location, if known, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 36 (worldvista-half-requirements:35)*
- "The system shall sort notifications based on column heading: Alert Date/Time (date/time the alert was triggered, newest to oldest or oldest to newest)."  
  *worldvista-half-requirements.md, line 38 (worldvista-half-requirements:37)*
- Why: Prolog rule different_spec: [qualifiers,[alphabetical,based_on_column_heading,if_known,location,patient_location,reverse_alphabetical],[alert_date_time,based_on_column_heading,newest_to_oldest,oldest_to_newest]]

### 21. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Location (patient location, if known, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 36 (worldvista-half-requirements:35)*
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- Why: Prolog rule different_spec: [qualifiers,[alphabetical,based_on_column_heading,if_known,location,patient_location,reverse_alphabetical],[alert_message,alphabetical,reverse_alphabetical,text]]

### 22. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Location (patient location, if known, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 36 (worldvista-half-requirements:35)*
- "The system shall sort notifications based on column heading: Forwarded By/When (sorts alerts alphabetically and then by time for the same forwarding person)."  
  *worldvista-half-requirements.md, line 40 (worldvista-half-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[alphabetical,based_on_column_heading,if_known,location,patient_location,reverse_alphabetical],[alphabetically,by_time,forwarded]]

### 23. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Urgency (valued HIGH, Moderate, or low as indicated by the CPRS parameter ORB URGENCY.; TIU alerts are given a Moderate urgency value.; Other alerts without a parameter value are given an urgency of low)."  
  *worldvista-half-requirements.md, line 37 (worldvista-half-requirements:36)*
- "The system shall sort notifications based on column heading: Alert Date/Time (date/time the alert was triggered, newest to oldest or oldest to newest)."  
  *worldvista-half-requirements.md, line 38 (worldvista-half-requirements:37)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,indicated_by_cpr_parameter_orb_urgency,tiu_alert,urgency,valued_high,valued_low,valued_moderate,without_parameter_value],[alert_date_time,based_on_column_heading,newest_to_oldest,oldest_to_newest]]

### 24. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Urgency (valued HIGH, Moderate, or low as indicated by the CPRS parameter ORB URGENCY.; TIU alerts are given a Moderate urgency value.; Other alerts without a parameter value are given an urgency of low)."  
  *worldvista-half-requirements.md, line 37 (worldvista-half-requirements:36)*
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,indicated_by_cpr_parameter_orb_urgency,tiu_alert,urgency,valued_high,valued_low,valued_moderate,without_parameter_value],[alert_message,alphabetical,reverse_alphabetical,text]]

### 25. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Urgency (valued HIGH, Moderate, or low as indicated by the CPRS parameter ORB URGENCY.; TIU alerts are given a Moderate urgency value.; Other alerts without a parameter value are given an urgency of low)."  
  *worldvista-half-requirements.md, line 37 (worldvista-half-requirements:36)*
- "The system shall sort notifications based on column heading: Forwarded By/When (sorts alerts alphabetically and then by time for the same forwarding person)."  
  *worldvista-half-requirements.md, line 40 (worldvista-half-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[based_on_column_heading,indicated_by_cpr_parameter_orb_urgency,tiu_alert,urgency,valued_high,valued_low,valued_moderate,without_parameter_value],[alphabetically,by_time,forwarded]]

### 26. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Alert Date/Time (date/time the alert was triggered, newest to oldest or oldest to newest)."  
  *worldvista-half-requirements.md, line 38 (worldvista-half-requirements:37)*
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- Why: Prolog rule different_spec: [qualifiers,[alert_date_time,based_on_column_heading,newest_to_oldest,oldest_to_newest],[alert_message,alphabetical,reverse_alphabetical,text]]

### 27. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Alert Date/Time (date/time the alert was triggered, newest to oldest or oldest to newest)."  
  *worldvista-half-requirements.md, line 38 (worldvista-half-requirements:37)*
- "The system shall sort notifications based on column heading: Forwarded By/When (sorts alerts alphabetically and then by time for the same forwarding person)."  
  *worldvista-half-requirements.md, line 40 (worldvista-half-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[alert_date_time,based_on_column_heading,newest_to_oldest,oldest_to_newest],[alphabetically,by_time,forwarded]]

### 28. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall sort notifications based on column heading: Message (alert message or text, alphabetical or reverse alphabetical)."  
  *worldvista-half-requirements.md, line 39 (worldvista-half-requirements:38)*
- "The system shall sort notifications based on column heading: Forwarded By/When (sorts alerts alphabetically and then by time for the same forwarding person)."  
  *worldvista-half-requirements.md, line 40 (worldvista-half-requirements:39)*
- Why: Prolog rule different_spec: [qualifiers,[alert_message,alphabetical,reverse_alphabetical,text],[alphabetically,by_time,forwarded]]

### 29. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall improve efficiency of entering orders."  
  *worldvista-half-requirements.md, line 42 (worldvista-half-requirements:41)*
- "The system shall improve efficiency of entering orders by atleast 20 percent."  
  *worldvista-half-requirements.md, line 43 (worldvista-half-requirements:42)*
- Why: Prolog rule different_spec: [qualifiers,[of_entering_order],[entering_order]]

### 30. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall provide real-time order checking, as well as extended expert system/decision support capabilities that enhance the order entry process."  
  *worldvista-half-requirements.md, line 46 (worldvista-half-requirements:45)*
- "The system shall provide order checking, as well as extended expert system/decision support capabilities that enhance the order entry process."  
  *worldvista-half-requirements.md, line 47 (worldvista-half-requirements:46)*
- Why: Prolog rule different_spec: [qualifiers,[real_time],[decision_support,extended_expert_system]]

### 31. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall allow creation of personalized templates to fit the specific needs of individual practices."  
  *worldvista-half-requirements.md, line 49 (worldvista-half-requirements:48)*
- "The system shall allow creation of semi-personalized templates to fit the specific needs of individual practices."  
  *worldvista-half-requirements.md, line 50 (worldvista-half-requirements:49)*
- Why: Prolog rule different_spec: [qualifiers,[personalized,specific_need_of_individual_practice],[semi_personalized,specific_need_of_individual_practice]]

### 32. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall support the requirements for codified data specified by the DOQ-IT quality improvement measures."  
  *worldvista-half-requirements.md, line 53 (worldvista-half-requirements:52)*
- "The system shall support the requirements for all codified data"  
  *worldvista-half-requirements.md, line 54 (worldvista-half-requirements:53)*
- Why: Prolog rule different_spec: [qualifiers,[codified,data,specified_by_doq_it_quality_improvement_measure],[codified]]; Prolog rule exclusive_values: [none,all]

### 33. LIKELY: worldvista-half-requirements.md ↔ worldvista-half-requirements.md
- "The system shall require the entry of an access code and a verify code to gain access to the system."  
  *worldvista-half-requirements.md, line 56 (worldvista-half-requirements:55)*
- "The system shall require the entry of an access code to gain access to the system."  
  *worldvista-half-requirements.md, line 57 (worldvista-half-requirements:56)*
- Why: Prolog rule different_spec: [qualifiers,[entry],[]]
