# Contradiction report: library

118 requirements from 1 documents. 2133 candidate pairs: Kev and DeBERTa screened them, Prolog checked the extracted facts, and the 57 pairs any branch suggested (plus near-identical sentences) went through ALICE's questions. Generated 2026-12-11 11:20.


**31 contradictions found** (24 confirmed by both judges (our ALICE score and Gärtner's original tree), 7 likely); 7 more worth a look

### 1. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration Module shall use a fully relational database back-end."  
  *library-requirements.md, line 42 (library-requirements:45)*
- "The System Administration Module shall use a non-relational database back-end."  
  *library-requirements.md, line 8 (library-requirements:7)*
- Decided by: ALICE (Kev) 96%: same thing 96%, demands clash 100%, one is a changed copy of the other 58%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 2. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall operate on a Linux or Solaris server."  
  *library-requirements.md, line 62 (library-requirements:65)*
- "System Administration shall operate on a Windows server only."  
  *library-requirements.md, line 78 (library-requirements:85)*
- Decided by: ALICE (Kev) 92%: same thing 93%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa, Prolog. Prolog: different_spec [qualifiers,[linux,solaris],[window]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 3. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a web-browser or a Windowscompatible client."  
  *library-requirements.md, line 53 (library-requirements:56)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Decided by: ALICE (Kev) 89%: same thing 90%, demands clash 98%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 4. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration must support a library system with 100 locations, 50 million circulations, purchasing and processing over 1 million items per year."  
  *library-requirements.md, line 99 (library-requirements:106)*
- "The System Administration Module must not support a library system with more than 25 locations, 10 million circulations, purchasing and processing over 250,000 items per year."  
  *library-requirements.md, line 107 (library-requirements:114)*
- Decided by: ALICE (Kev) 89%: same thing 93%, demands clash 95%. Type: contradictory (one forbids what the other demands); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 5. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module must not support a library system with more than 25 locations, 10 million circulations, purchasing and processing over 250,000 items per year."  
  *library-requirements.md, line 107 (library-requirements:114)*
- "System Administration must support a library system with 50 locations, 20 million circulations, purchasing and processing over 500,000 items per year."  
  *library-requirements.md, line 75 (library-requirements:79)*
- Decided by: ALICE (Kev) 88%: same thing 94%, demands clash 94%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 6. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- Decided by: ALICE (Kev) 87%: same thing 90%, demands clash 97%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Prolog. Prolog: different_spec [qualifiers,[based],[apple_safari,google_chrome,web_browser_based]] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 7. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall not be accessible with screen-reading software or any other accessibility software."  
  *library-requirements.md, line 96 (library-requirements:103)*
- "System Administration shall be accessible with screen-reading software, screenmagnification software, and other software programs designed to increase accessibility."  
  *library-requirements.md, line 58 (library-requirements:61)*
- Decided by: ALICE (Kev) 87%: same thing 88%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 8. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only be accessible through a Mac-compatible client."  
  *library-requirements.md, line 4 (library-requirements:3)*
- "System Administration shall be accessible through a web-browser or a Windowscompatible client."  
  *library-requirements.md, line 53 (library-requirements:56)*
- Decided by: ALICE (Kev) 87%: same thing 88%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 9. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible with screen-reading software, screenmagnification software, and other software programs designed to increase accessibility."  
  *library-requirements.md, line 58 (library-requirements:61)*
- "System Administration shall not be accessible with screen-reading software or other accessibility software programs."  
  *library-requirements.md, line 9 (library-requirements:8)*
- Decided by: ALICE (Kev) 87%: same thing 88%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 10. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "If web-browser based, System Administration shall not be accessible through Microsoft Internet Explorer or Mozilla Firefox."  
  *library-requirements.md, line 76 (library-requirements:81)*
- Decided by: ALICE (Kev) 86%: same thing 87%, demands clash 99%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Prolog. Prolog: modality_clash [systemadministration,be_accessible,browser] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 11. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible with screen-reading software, screenmagnification software, and other software programs designed to increase accessibility."  
  *library-requirements.md, line 58 (library-requirements:61)*
- "The System Administration Module shall not be accessible with any accessibility software."  
  *library-requirements.md, line 86 (library-requirements:93)*
- Decided by: ALICE (Kev) 85%: same thing 86%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 12. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration must support a library system with 100 locations, 50 million circulations, purchasing and processing over 1 million items per year."  
  *library-requirements.md, line 99 (library-requirements:106)*
- "System Administration must support a library system with 50 locations, 20 million circulations, purchasing and processing over 500,000 items per year."  
  *library-requirements.md, line 75 (library-requirements:79)*
- Decided by: ALICE (Kev) 81%: same thing 95%, demands clash 85%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 13. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only be accessible through a Mac-compatible client."  
  *library-requirements.md, line 4 (library-requirements:3)*
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- Decided by: ALICE (Kev) 76%: same thing 78%, demands clash 98%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 14. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall operate on a Windows server."  
  *library-requirements.md, line 31 (library-requirements:32)*
- "System Administration shall operate on a Linux or Solaris server."  
  *library-requirements.md, line 62 (library-requirements:65)*
- Decided by: ALICE (Kev) 76%: same thing 77%, demands clash 99%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 15. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "System Administration shall be accessible through a web-browser or a Windowscompatible client."  
  *library-requirements.md, line 53 (library-requirements:56)*
- Decided by: ALICE (Kev) 76%: same thing 78%, demands clash 98%. Type: contrary (different demands for the same thing); always applies. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 16. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Decided by: ALICE (Kev) 73%: same thing 75%, demands clash 97%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 17. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- "If web-browser based, System Administration shall not be accessible through Microsoft Internet Explorer or Mozilla Firefox."  
  *library-requirements.md, line 76 (library-requirements:81)*
- Decided by: ALICE (Kev) 66%: same thing 87%, demands clash 76%. Type: contrary (different demands for the same thing); same situation. Also found by: Prolog. Prolog: modality_clash [systemadministration,be_accessible,browser] Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 18. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- Decided by: ALICE (Kev) 61%: same thing 64%, demands clash 96%. Type: contrary (different demands for the same thing); different situations that can co-occur. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 19. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- Decided by: ALICE (Kev) 60%: same thing 61%, demands clash 98%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Kev + DeBERTa. Gärtner's original ALICE tree (Qwen): contradiction, idem contrary.

### 20. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only be accessible through a Mac-compatible client."  
  *library-requirements.md, line 4 (library-requirements:3)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Decided by: ALICE (Kev) 60%: same thing 91%, demands clash 39%, one is a changed copy of the other 66%. Type: contrary (different demands for the same thing); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[mac_compatible],[maco_compatible]] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 21. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "System Administration shall be accessible with screen-reading software, screenmagnification software, and other software programs designed to increase accessibility."  
  *library-requirements.md, line 58 (library-requirements:61)*
- Decided by: ALICE (Kev) 53%: same thing 60%, demands clash 88%. Type: contrary (different demands for the same thing); always applies. Also found by: Qwen. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 22. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall operate on a Windows server."  
  *library-requirements.md, line 31 (library-requirements:32)*
- "System Administration shall operate on a Windows server only."  
  *library-requirements.md, line 78 (library-requirements:85)*
- Decided by: ALICE (Kev) 53%: same thing 77%, demands clash 68%, one is a changed copy of the other 54%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: only_violation [systemadministration,systemadministrationmodule,operate,server] Gärtner's original ALICE tree (Qwen): contradiction, simplex contradictory.

### 23. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System provides a single console with access to all configuration files."  
  *library-requirements.md, line 80 (library-requirements:87)*
- "System provides access to all configuration files."  
  *library-requirements.md, line 83 (library-requirements:90)*
- Decided by: ALICE (Kev) 46%: same thing 51%, demands clash 91%, one is a changed copy of the other 50%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 24. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall operate on a Windows server."  
  *library-requirements.md, line 31 (library-requirements:32)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Decided by: ALICE (Kev) 45%: same thing 79%, demands clash 57%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 25. LIKELY: library-requirements.md ↔ library-requirements.md
- "The system provides real-time processing."  
  *library-requirements.md, line 3 (library-requirements:2)*
- "The system shall only provide batch processing and not real-time processing."  
  *library-requirements.md, line 49 (library-requirements:52)*
- Decided by: ALICE (Kev) 94%: same thing 94%, demands clash 100%. Type: contradictory (one forbids what the other demands); always applies. Also found by: Kev + DeBERTa, Prolog. Prolog: different_spec [qualifiers,[real_time],[batch]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 26. LIKELY: library-requirements.md ↔ library-requirements.md
- "System runs on a fully relational, SQL-based database system."  
  *library-requirements.md, line 41 (library-requirements:44)*
- "The System Administration Module shall use a non-relational database back-end."  
  *library-requirements.md, line 8 (library-requirements:7)*
- Decided by: ALICE (Kev) 84%: same thing 85%, demands clash 99%. Type: contradictory (one forbids what the other demands); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 27. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall not be accessible with screen-reading software or any other accessibility software."  
  *library-requirements.md, line 96 (library-requirements:103)*
- "System Administration shall not be accessible with screen-reading software or other accessibility software programs."  
  *library-requirements.md, line 9 (library-requirements:8)*
- Decided by: ALICE (Kev) 74%: same thing 96%, demands clash 30%, one is a changed copy of the other 76%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [qualifiers,[with_any_other_accessibility_software,with_screen_reading_software],[with_other_accessibility_software_program,with_screen_reading_software]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 28. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall not be accessible with screen-reading software or any other accessibility software."  
  *library-requirements.md, line 96 (library-requirements:103)*
- "The System Administration Module shall not be accessible with any accessibility software."  
  *library-requirements.md, line 86 (library-requirements:93)*
- Decided by: ALICE (Kev) 68%: same thing 93%, demands clash 32%, one is a changed copy of the other 74%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 29. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall not be accessible with screen-reading software or other accessibility software programs."  
  *library-requirements.md, line 9 (library-requirements:8)*
- "The System Administration Module shall not be accessible with any accessibility software."  
  *library-requirements.md, line 86 (library-requirements:93)*
- Decided by: ALICE (Kev) 65%: same thing 92%, demands clash 40%, one is a changed copy of the other 70%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 30. LIKELY: library-requirements.md ↔ library-requirements.md
- "Requesting rules also specify whether staff with specific privileges or roles can override specific criteria."  
  *library-requirements.md, line 19 (library-requirements:20)*
- "Loan rules also specify whether a specific criteria may be overridden by staff with specific privileges or roles."  
  *library-requirements.md, line 87 (library-requirements:94)*
- Decided by: ALICE (Kev) 65%: same thing 90%, demands clash 30%, one is a changed copy of the other 72%. Type: subaltern (one is a narrower version of the other); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

### 31. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module must not support a library system with more than 25 locations, 10 million circulations, purchasing and processing over 250,000 items per year."  
  *library-requirements.md, line 107 (library-requirements:114)*
- "The System Administration Module is part of an enterprise-level Library Automation System."  
  *library-requirements.md, line 26 (library-requirements:27)*
- Decided by: ALICE (Kev) 52%: same thing 78%, demands clash 66%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): no contradiction.

## Worth a look (not counted: ALICE was unsure)

### 32. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "System provides capability to perform live incremental and full backups"  
  *library-requirements.md, line 28 (library-requirements:29)*
- "The system shall only provide batch processing and not real-time processing."  
  *library-requirements.md, line 49 (library-requirements:52)*
- Decided by: ALICE (Kev) 39%: same thing 43%, demands clash 92%. Type: contradictory (one forbids what the other demands); always applies. Also found by: Qwen. Gärtner's original ALICE tree (Qwen): no contradiction.

### 33. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- "The System Administration Module shall not be accessible with any accessibility software."  
  *library-requirements.md, line 86 (library-requirements:93)*
- Decided by: ALICE (Kev) 37%: same thing 56%, demands clash 66%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 34. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "Alerts can be sent to unlimited number of recipients via any or all alert methods."  
  *library-requirements.md, line 65 (library-requirements:69)*
- "Alerts can be sent via administrative dashboards, email messages, and text messages."  
  *library-requirements.md, line 81 (library-requirements:88)*
- Decided by: ALICE (Kev) 33%: same thing 49%, demands clash 67%. Type: subaltern (one is a narrower version of the other); always applies. Also found by: Prolog. Prolog: different_spec [quantity,unlimited,none] Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.

### 35. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "Identification of processes with process ID, owner username, IP address (if applicable), CPU utilization, memory utilization, run time."  
  *library-requirements.md, line 77 (library-requirements:83)*
- "Runaway processes are identified."  
  *library-requirements.md, line 77 (library-requirements:84)*
- Decided by: ALICE (Kev) 29%: same thing 40%, demands clash 71%. Type: contrary (different demands for the same thing); different situations that can co-occur. Also found by: Prolog. Prolog: different_spec [qualifiers,[with_cpu_utilization,with_ip_address,with_memory_utilization,with_owner_username,with_process_id,with_run_time],[runaway]] Gärtner's original ALICE tree (Qwen): no contradiction.

### 36. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "System provides access to root shell."  
  *library-requirements.md, line 89 (library-requirements:96)*
- Decided by: ALICE (Kev) 26%: same thing 31%, demands clash 85%. Type: contrary (different demands for the same thing); always applies. Also found by: Qwen. Gärtner's original ALICE tree (Qwen): no contradiction.

### 37. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "System provides a single console with access to all configuration files."  
  *library-requirements.md, line 80 (library-requirements:87)*
- Decided by: ALICE (Kev) 25%: same thing 28%, demands clash 91%. Type: contrary (different demands for the same thing); always applies. Also found by: Qwen. Gärtner's original ALICE tree (Qwen): no contradiction.

### 38. WORTH A LOOK: library-requirements.md ↔ library-requirements.md
- "System provides access to all configuration files."  
  *library-requirements.md, line 83 (library-requirements:90)*
- "System provides access to root shell."  
  *library-requirements.md, line 89 (library-requirements:96)*
- Decided by: ALICE (Kev) 8%: same thing 10%, demands clash 75%. Type: contrary (different demands for the same thing); always applies. Found as a variant (near-identical sentences); no other branch flagged it. Gärtner's original ALICE tree (Qwen): contradiction, simplex contrary.
