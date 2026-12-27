# Contradiction report: library

118 requirements from 1 documents. Qwen read the requirements in 13 topic groups (3 times each); with the other sources this gave 88 candidate pairs. The Kev decision model scored all 88 pairs first; gpt-oss then checked each remaining pair by looking for one behaviour that satisfies both. Generated 2026-12-27 19:30.

**23 contradictions found** (9 confirmed, 14 likely); 0 more worth a look

### 1. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- Why: Proposed in 3 of 3 readings of its topic group ("accessible through Google Chrome and Apple Safari only vs accessible through Microsoft Internet Explorer and Mozilla Firefox (direct contradiction in browser support)"), near-identical sentences. Rule candidate: quantity: 10 vs 6 later. Kev decision model: P(contradicts) = 0.91. Verifier (gpt-oss): R1 requires IE/Firefox while R2 restricts to only Chrome/Safari.

### 2. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The system provides real-time processing."  
  *library-requirements.md, line 3 (library-requirements:2)*
- "The system shall only provide batch processing and not real-time processing."  
  *library-requirements.md, line 49 (library-requirements:52)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 1 demands real-time processing, while Requirement 4 forbids it by stating the system shall only provide batch processing."). Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss): R1 requires real‑time processing while R2 forbids it.

### 3. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration Module shall use a fully relational database back-end."  
  *library-requirements.md, line 42 (library-requirements:45)*
- "The System Administration Module shall use a non-relational database back-end."  
  *library-requirements.md, line 8 (library-requirements:7)*
- Why: Proposed in 3 of 3 readings of its topic group ("Requirement 2 demands a non-relational database back-end, while Requirement 12 demands a fully relational database back-end."), near-identical sentences. Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss): Both rules require mutually exclusive database types.

### 4. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible with screen-reading software, screenmagnification software, and other software programs designed to increase accessibility."  
  *library-requirements.md, line 58 (library-requirements:61)*
- "System Administration shall not be accessible with screen-reading software or other accessibility software programs."  
  *library-requirements.md, line 9 (library-requirements:8)*
- Why: Proposed in 3 of 3 readings of its topic group ("not accessible with screen-reading software vs accessible with screen-reading software (direct contradiction)"), near-identical sentences. Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss): Contradiction in requirements.

### 5. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall operate on a Windows server."  
  *library-requirements.md, line 31 (library-requirements:32)*
- "System Administration shall operate on a Linux or Solaris server."  
  *library-requirements.md, line 62 (library-requirements:65)*
- Why: Proposed in 2 of 3 readings of its topic group ("one demands Windows server while the other demands Linux or Solaris server"), near-identical sentences. Kev decision model: P(contradicts) = 0.96. Verifier (gpt-oss): cannot satisfy both operating systems.

### 6. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System runs on a fully relational, SQL-based database system."  
  *library-requirements.md, line 41 (library-requirements:44)*
- "The System Administration Module shall use a non-relational database back-end."  
  *library-requirements.md, line 8 (library-requirements:7)*
- Why: Proposed in 2 of 3 readings of its topic group ("Requirement 2 demands a non-relational database back-end, while Requirement 11 forbids it by requiring a fully relational, SQL-based database system."). Kev decision model: P(contradicts) = 0.96. Verifier (gpt-oss): the requirements refer to different subjects.

### 7. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "System Administration shall be accessible through a web-browser or a Windowscompatible client."  
  *library-requirements.md, line 53 (library-requirements:56)*
- Why: Proposed in 2 of 3 readings of its topic group ("one restricts to mobile app only while the other allows web-browser or Windows-compatible client"), near-identical sentences. Kev decision model: P(contradicts) = 0.96. Verifier (gpt-oss): R1 requires only mobile access, while R2 allows web‑browser or Windows client, which cannot both be true simultaneously.

### 8. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Why: Proposed in 2 of 3 readings of its topic group ("macOS-compatible client vs mobile application only (different access methods for the same module)"), near-identical sentences. Kev decision model: P(contradicts) = 0.82. Verifier (gpt-oss): R1 requires access only via a mobile app, while R2 requires access only via a macOS client; both cannot be satisfied simultaneously.

### 9. ✓ CONFIRMED: library-requirements.md ↔ library-requirements.md
- "System Administration shall be accessible through a web-browser or a Windowscompatible client."  
  *library-requirements.md, line 53 (library-requirements:56)*
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- Why: Proposed in 2 of 3 readings of its topic group ("macOS-compatible client vs web-browser or Windowscompatible client (different access methods)"), near-identical sentences. Kev decision model: P(contradicts) = 0.92. Verifier (gpt-oss): R1 allows web-browser or Windows client, R2 restricts to macOS only.

### 10. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall operate on a Windows server."  
  *library-requirements.md, line 31 (library-requirements:32)*
- "System Administration shall operate on a Windows server only."  
  *library-requirements.md, line 78 (library-requirements:85)*
- Why: Proposed in 2 of 3 readings of its topic group ("one allows Windows server while the other restricts to Windows server only (consistent if 19 is the final rule)"), near-identical sentences. Kev decision model: P(contradicts) = 0.04. Verifier (gpt-oss):. Text rule only_list: module, the.

### 11. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration must support a library system with 100 locations, 50 million circulations, purchasing and processing over 1 million items per year."  
  *library-requirements.md, line 99 (library-requirements:106)*
- "The System Administration Module must not support a library system with more than 25 locations, 10 million circulations, purchasing and processing over 250,000 items per year."  
  *library-requirements.md, line 107 (library-requirements:114)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 6 demands support for 100 locations while Requirement 7 forbids supporting more than 25 locations"), near-identical sentences. Rule candidate: quantity: 100 vs 25 location. Kev decision model: P(contradicts) = 0.93. Verifier (gpt-oss): R1 requires at least 100 locations while R2 forbids more than 25.

### 12. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module must not support a library system with more than 25 locations, 10 million circulations, purchasing and processing over 250,000 items per year."  
  *library-requirements.md, line 107 (library-requirements:114)*
- "System Administration must support a library system with 50 locations, 20 million circulations, purchasing and processing over 500,000 items per year."  
  *library-requirements.md, line 75 (library-requirements:79)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 5 demands support for 50 locations while Requirement 7 forbids supporting more than 25 locations"), near-identical sentences. Rule candidate: quantity: 50 vs 25 location. Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): Contradiction.

### 13. LIKELY: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Google Chrome (v.10.0 and later) and Apple Safari (v.5.0 and later) only"  
  *library-requirements.md, line 30 (library-requirements:31)*
- "System Administration shall be accessible through a mobile application only."  
  *library-requirements.md, line 43 (library-requirements:46)*
- Why: Proposed in 1 of 3 readings of its topic group ("Requirement 11 demands mobile app only, while Requirement 7 demands web-browser (Chrome/Safari) only. These are mutually exclusive access methods."). Kev decision model: P(contradicts) = 0.88. Verifier (gpt-oss): The requirements concern different access modalities, so they can coexist.

### 14. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration must support a library system with 100 locations, 50 million circulations, purchasing and processing over 1 million items per year."  
  *library-requirements.md, line 99 (library-requirements:106)*
- "System Administration must support a library system with 50 locations, 20 million circulations, purchasing and processing over 500,000 items per year."  
  *library-requirements.md, line 75 (library-requirements:79)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Rule candidate: quantity: 50 vs 100 location. Kev decision model: P(contradicts) = 0.22. Verifier (gpt-oss): The two requirements demand mutually exclusive values for the same system attributes.

### 15. LIKELY: library-requirements.md ↔ library-requirements.md
- "If web-browser based, System Administration shall be accessible through Microsoft Internet Explorer (v.6.0 and later) and Mozilla Firefox (v.2.0 and later)."  
  *library-requirements.md, line 110 (library-requirements:118)*
- "If web-browser based, System Administration shall not be accessible through Microsoft Internet Explorer or Mozilla Firefox."  
  *library-requirements.md, line 76 (library-requirements:81)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss): R1 requires access via IE/Firefox while R2 forbids it.

### 16. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only be accessible through a Mac-compatible client."  
  *library-requirements.md, line 4 (library-requirements:3)*
- "System Administration shall be accessible through a web-browser or a Windowscompatible client."  
  *library-requirements.md, line 53 (library-requirements:56)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.94. Verifier (gpt-oss): R1 requires only Mac-compatible access, while R2 requires web or Windows access, which cannot both be satisfied simultaneously.

### 17. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall operate on a Linux or Solaris server."  
  *library-requirements.md, line 62 (library-requirements:65)*
- "System Administration shall operate on a Windows server only."  
  *library-requirements.md, line 78 (library-requirements:85)*
- Why: Proposed in 0 of 3 readings of its topic group, near-identical sentences. Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): Both rules require incompatible operating systems.

### 18. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration shall not be accessible with screen-reading software or any other accessibility software."  
  *library-requirements.md, line 96 (library-requirements:103)*
- "System Administration shall be accessible with screen-reading software, screenmagnification software, and other software programs designed to increase accessibility."  
  *library-requirements.md, line 58 (library-requirements:61)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.99. Verifier (gpt-oss): R1 forbids accessibility with screen‑reading software, while R2 requires it; the two rules contradict.

### 19. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only be accessible through a Mac-compatible client."  
  *library-requirements.md, line 4 (library-requirements:3)*
- "The System Administration Module shall not be accessible with any accessibility software."  
  *library-requirements.md, line 86 (library-requirements:93)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.08. Verifier (gpt-oss): Both rules refer to the same subject (accessibility), and a non‑accessibility‑software Mac client satisfies both.

### 20. LIKELY: library-requirements.md ↔ library-requirements.md
- "Records may be visible to specific workgroups only; to all staff and patrons at specific locations; or to all staff and all patrons."  
  *library-requirements.md, line 54 (library-requirements:57)*
- "For any patron record or item record, staff can identify where it is in use (location, user, date and time placed)."  
  *library-requirements.md, line 73 (library-requirements:77)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.02. Verifier (gpt-oss): R1 and R2 address different subjects.

### 21. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall be accessible only through a macOS-compatible client."  
  *library-requirements.md, line 7 (library-requirements:6)*
- "The System Administration Module shall not be accessible with any accessibility software."  
  *library-requirements.md, line 86 (library-requirements:93)*
- Why: Proposed in 0 of 3 readings of its topic group. Kev decision model: P(contradicts) = 0.13. Verifier (gpt-oss): Both rules forbid the same means of access.

### 22. LIKELY: library-requirements.md ↔ library-requirements.md
- "System Administration must support a library system with 100 locations, 50 million circulations, purchasing and processing over 1 million items per year."  
  *library-requirements.md, line 99 (library-requirements:106)*
- "The System Administration Module shall only support up to 10 locations."  
  *library-requirements.md, line 18 (library-requirements:19)*
- Why: Proposed in 0 of 3 readings of its topic group. Rule candidate: quantity: 10 vs 100 location. Kev decision model: P(contradicts) = 0.98. Verifier (gpt-oss): R1 requires 100 locations while R2 limits to 10.

### 23. LIKELY: library-requirements.md ↔ library-requirements.md
- "The System Administration Module shall only support up to 10 locations."  
  *library-requirements.md, line 18 (library-requirements:19)*
- "System Administration must support a library system with 50 locations, 20 million circulations, purchasing and processing over 500,000 items per year."  
  *library-requirements.md, line 75 (library-requirements:79)*
- Why: Proposed in 0 of 3 readings of its topic group. Rule candidate: quantity: 10 vs 50 location. Kev decision model: P(contradicts) = 0.97. Verifier (gpt-oss): R1 limits locations to 10, while R2 requires 50.
