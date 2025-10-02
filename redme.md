# BugBazaar Walkthrough

Welcome to BugBazaar! This walkthrough will guide you through discovering all three flags hidden in the vulnerable PHP web app. Each flag corresponds to a common web vulnerability from the OWASP Top 10.

---

##  Flag 1 — SQL Injection

**Location:** `login.php`  
**OWASP Category:** Injection

###  Steps:
1. Visit the login page: `/login.php`
2. Try logging in with any credentials — it will fail.
3. Use a classic SQL injection payload:

Username: ' OR '1'='1 Password: anything

4. The query becomes:
```sql
SELECT * FROM users WHERE username='' OR '1'='1' AND password='anything'

5. This bypasses authentication and reveals:
Flag: THM{sql_injection_success}


## Flag 2 — Cross-Site Scripting (XSS)
Location: search.php
OWASP Category: Cross-Site Scripting


## Steps:
- Visit the search page: /search.php
- Enter a harmless query like test — it will echo back.
- Now try injecting a script:
<script>alert('XSS')</script>
- The page reflects your input without sanitization, triggering the script.
- If the string <script> is detected, the flag appears:
Flag: THM{xss_triggered}



##Flag 3 — Broken Access Control
Location: admin.php
OWASP Category: Broken Access Control


## Steps:
- Visit the admin panel: /admin.php
- You’ll see “Access Denied” by default.
- Modify the URL to include:
/admin.php?access=admin
- The page checks $_GET['access'] and grants access if it equals admin.
- You’ll see:
Flag: THM{admin_panel_access}