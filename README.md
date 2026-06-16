# Temp Password

A custom Frappe app that extends the standard **User** password flow by forcing users to change temporary passwords after login.

This app is useful when:

* A new user is created by an administrator.
* A system user changes or resets another user's password.
* You want to prevent users from continuing to use passwords that were manually assigned by someone else.

Instead of allowing a user to keep using a temporary password, the app tracks the password reset state and forces the user to create their own password after logging in.

---

https://github.com/user-attachments/assets/6ddd9d99-7eb7-40f3-ae37-78f3cb90e868

---

## Features

* Force password change for newly created users.
* Force password change when a password is changed by a system user or administrator.
* Track user password reset status
* Audit trail of password reset.
* Extend Frappe's default user and login behavior.
* Keep password-reset logic isolated inside a custom app.
* Lightweight app with no major frontend dependencies.

---

## Main Components

### User Password Reset State

The app includes a custom DocType:

```text
User Password Reset State
```

This DocType is used to track whether a user is required to change their password.

It can be used to store information such as:

* The linked user.
* Whether the user must reset their password.
* When the reset requirement was created.
* Whether the reset has already been completed.
* Audit trail of who reset the users password

---

## Requirements

* Frappe Framework >=v15
* Python 3
* A working Frappe bench
* A Frappe site where the app will be installed

---

## Installation

From your bench directory, get the app:

```bash
bench get-app temp_password https://github.com/emmanuel-mwendwa/temp_password.git
```

Install the app on your site:

```bash
bench --site your-site-name install-app temp_password
```

Run migration:

```bash
bench --site your-site-name migrate
```

Restart bench:

```bash
bench restart
```

Clear cache:

```bash
bench --site your-site-name clear-cache
```

---

## Development Installation

If you are working locally and the app already exists inside your bench:

```bash
cd ~/v16-bench/
```

Install it on your site:

```bash
bench --site your-site-name install-app temp_password
```

Run migrations:

```bash
bench --site your-site-name migrate
```

Start bench:

```bash
bench start
```

---

## Usage

Once installed, the app works alongside Frappe's normal user management flow.

### New User Flow

1. Administrator creates a new user.
2. The user receives or is assigned a temporary password.
3. The app marks the user as requiring a password reset.
4. The user logs in.
5. The user is forced to change their password.
6. Once the password is changed, the reset requirement is cleared.

---

### Admin Password Change Flow

1. A system user or administrator changes another user's password.
2. The app marks the affected user as requiring a password reset.
3. The user logs in with the temporary password.
4. The user is forced to create a new password.
5. The reset state is updated after successful password change.

---

## Configuration

This app is intended to work automatically after installation.

---

## Security Notes

This app does not store plain-text passwords.

It is intended to track whether a user must change their password, not the password itself.

Password handling should continue to rely on Frappe's built-in authentication and password hashing mechanisms.

---

## Recommended Use Cases

This app is useful for:

* Internal ERPNext deployments.
* Companies where administrators create user accounts manually.
* Systems where support staff may reset user passwords.
* Environments that require stronger password ownership policies.
* Frappe apps where temporary passwords should not remain active permanently.

---

## Roadmap Ideas

Possible future improvements:

* Add expiry time for temporary passwords.
* Add notification emails when reset is required.
* Add dashboard/report for users pending password reset.
* Add system settings to enable or disable enforcement.
* Add role-based exclusions for Administrator or integration users.
* Add support for password reset reminders.

---

## License

This project is licensed under the terms included in the `license.txt` file.
