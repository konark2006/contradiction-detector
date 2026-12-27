# Contradiction report (formal rules): library

118 requirements from 1 documents. Qwen turned each one into a fact card; 112 cards were checked by the Prolog rules in rules.pl. Generated 2026-12-27 18:52.

**20 contradictions found** (0 confirmed, 20 likely); 0 more worth a look

### 1. LIKELY: library-requirements.md ↔ library-requirements.md
- "System allows creation and modification of loan rules that allow or disallow check-out of items, calculate loan periods, and determine renewal limits."  
  *library-requirements.md, line 11 (library-requirements:10)*
- "System allows creation and modification of requesting rules that determine whether a patron can place a hold on an item."  
  *library-requirements.md, line 101 (library-requirements:108)*
- Why: Prolog rule different_spec: [qualifiers,[allow,calculate,check_out,determine,disallow,loan_period,renewal_limit],[that_determine_whether_patron_can_place_hold_on_item]]

### 2. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall not be accessible with screen-reading software or any other accessibility software."  
  *library-requirements.md, line 96 (library-requirements:103)*
- "System Administration shall not be accessible with screen-reading software or other accessibility software programs."  
  *library-requirements.md, line 9 (library-requirements:8)*
- Why: Prolog rule different_spec: [qualifiers,[with_any_other_accessibility_software,with_screen_reading_software],[with_other_accessibility_software_program,with_screen_reading_software]]

### 3. LIKELY: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- Why: Prolog rule different_spec: [qualifiers,[based],[apple_safari,google_chrome,web_browser_based]]

### 4. LIKELY: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "If web-browser based, System Administration shall not be accessible through Microsoft Internet Explorer or Mozilla Firefox."  
  *library-requirements.md, line 76 (library-requirements:81)*
- Why: Prolog rule modality_clash: [systemadministration,be_accessible,browser]

### 5. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a dedicated interface for creating new patron accounts."  
  *library-requirements.md, line 16 (library-requirements:16)*
- "System provides a user-friendly interface for designing queries against all record types."  
  *library-requirements.md, line 66 (library-requirements:70)*
- Why: Prolog rule different_spec: [qualifiers,[dedicated,for_creating_new_patron_account],[for_designing_querie,user_friendly]]; Prolog rule exclusive_values: [none,all]

### 6. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a dedicated interface for creating new patron accounts."  
  *library-requirements.md, line 16 (library-requirements:16)*
- "System provides a dedicated interface for creating new staff accounts."  
  *library-requirements.md, line 71 (library-requirements:75)*
- Why: Prolog rule different_spec: [qualifiers,[dedicated,for_creating_new_patron_account],[dedicated,new_staff_account]]

### 7. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a dedicated interface for creating new patron accounts."  
  *library-requirements.md, line 16 (library-requirements:16)*
- "System provides a single interface for reviewing and controlling scheduled tasks, including staff-scheduled tasks, automated reports, scheduled imports and exports, software updates, etc."  
  *library-requirements.md, line 90 (library-requirements:97)*
- Why: Prolog rule different_spec: [qualifiers,[dedicated,for_creating_new_patron_account],[for_reviewing_and_controlling_scheduled_task,single]]

### 8. LIKELY: library-requirements.md ↔ library-requirements.md
- "The system provides real-time processing."  
  *library-requirements.md, line 3 (library-requirements:2)*
- "The system shall only provide batch processing and not real-time processing."  
  *library-requirements.md, line 49 (library-requirements:52)*
- Why: Prolog rule different_spec: [qualifiers,[real_time],[batch]]

### 9. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only be accessible through a Mac-compatible client."  
  *library-requirements.md, line 4 (library-requirements:3)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Why: Prolog rule different_spec: [qualifiers,[mac_compatible],[maco_compatible]]

### 10. LIKELY: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- "If web-browser based, System Administration shall not be accessible through Microsoft Internet Explorer or Mozilla Firefox."  
  *library-requirements.md, line 76 (library-requirements:81)*
- Why: Prolog rule modality_clash: [systemadministration,be_accessible,browser]

### 11. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall operate on a Windows server."  
  *library-requirements.md, line 31 (library-requirements:32)*
- "System Administration shall operate on a Windows server only."  
  *library-requirements.md, line 78 (library-requirements:85)*
- Why: Prolog rule only_violation: [systemadministration,systemadministrationmodule,operate,server]

### 12. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a dashboard for locating and viewing log files."  
  *library-requirements.md, line 32 (library-requirements:33)*
- "System provides dashboard of performance monitoring and management tools."  
  *library-requirements.md, line 77 (library-requirements:82)*
- Why: Prolog rule different_spec: [qualifiers,[for_locating_and_viewing_log_file],[management_tool,performance_monitoring]]

### 13. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a server management console including software shutdown utility, software startup utility, server shutdown utility, server restart utility."  
  *library-requirements.md, line 44 (library-requirements:47)*
- "System provides a single console with access to all configuration files."  
  *library-requirements.md, line 80 (library-requirements:87)*
- Why: Prolog rule different_spec: [qualifiers,[including_server_restart_utility,including_server_shutdown_utility,including_software_shutdown_utility,including_software_startup_utility],[single]]

### 14. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall operate on a Linux or Solaris server."  
  *library-requirements.md, line 62 (library-requirements:65)*
- "System Administration shall operate on a Windows server only."  
  *library-requirements.md, line 78 (library-requirements:85)*
- Why: Prolog rule different_spec: [qualifiers,[linux,solaris],[window]]

### 15. LIKELY: library-requirements.md ↔ library-requirements.md
- "Alerts can be sent to unlimited number of recipients via any or all alert methods."  
  *library-requirements.md, line 65 (library-requirements:69)*
- "Alerts can be sent via administrative dashboards, email messages, and text messages."  
  *library-requirements.md, line 81 (library-requirements:88)*
- Why: Prolog rule different_spec: [quantity,unlimited,none]

### 16. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a user-friendly interface for designing queries against all record types."  
  *library-requirements.md, line 66 (library-requirements:70)*
- "System provides a dedicated interface for creating new staff accounts."  
  *library-requirements.md, line 71 (library-requirements:75)*
- Why: Prolog rule different_spec: [qualifiers,[for_designing_querie,user_friendly],[dedicated,new_staff_account]]; Prolog rule exclusive_values: [all,none]

### 17. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a user-friendly interface for designing queries against all record types."  
  *library-requirements.md, line 66 (library-requirements:70)*
- "System provides a single interface for reviewing and controlling scheduled tasks, including staff-scheduled tasks, automated reports, scheduled imports and exports, software updates, etc."  
  *library-requirements.md, line 90 (library-requirements:97)*
- Why: Prolog rule different_spec: [qualifiers,[for_designing_querie,user_friendly],[for_reviewing_and_controlling_scheduled_task,single]]; Prolog rule exclusive_values: [all,none]; Prolog rule exclusive_values: [all,one]

### 18. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides a dedicated interface for creating new staff accounts."  
  *library-requirements.md, line 71 (library-requirements:75)*
- "System provides a single interface for reviewing and controlling scheduled tasks, including staff-scheduled tasks, automated reports, scheduled imports and exports, software updates, etc."  
  *library-requirements.md, line 90 (library-requirements:97)*
- Why: Prolog rule different_spec: [qualifiers,[dedicated,new_staff_account],[for_reviewing_and_controlling_scheduled_task,single]]

### 19. LIKELY: library-requirements.md ↔ library-requirements.md
- "Identification of processes with process ID, owner username, IP address (if applicable), CPU utilization, memory utilization, run time."  
  *library-requirements.md, line 77 (library-requirements:83)*
- "Runaway processes are identified."  
  *library-requirements.md, line 77 (library-requirements:84)*
- Why: Prolog rule different_spec: [qualifiers,[with_cpu_utilization,with_ip_address,with_memory_utilization,with_owner_username,with_process_id,with_run_time],[runaway]]

### 20. LIKELY: library-requirements.md ↔ library-requirements.md
- "System provides access to root shell."  
  *library-requirements.md, line 89 (library-requirements:96)*
- "System provides full access to all log files."  
  *library-requirements.md, line 92 (library-requirements:99)*
- Why: Prolog rule different_spec: [qualifiers,[root_shell],[full]]; Prolog rule exclusive_values: [none,all]
