 Context / Overview
--------------------

Users are unable to sign in, which is typically caused by password resets or account lockouts.

Prerequisites
--------------

- Ensure the user exists
- Check if the account is enabled

Procedure
----------

1. Verify user existence
2. Check if the account is enabled
3. If the account is locked, unlock it
4. Reset the password
5. Inform the user to wait for 10 minutes

Notes
-----
- Ensure the user has passed identity checks before performing these steps

Known Issues / Troubleshooting
-------------------------------

- Sometimes AD replication might be slow, causing old passwords to still be active. In such cases, wait for the replication process to complete and retry.

Escalation
----------

- If the issue persists, escalate it to the 3rd line support or Active Directory team.

Notes (additional)
-------------------

- For password resets within M365, use the Microsoft Endpoint Manager Admin Center.
- To check the health of a user's account in Azure AD, use the Azure Active Directory Connect Health tool.