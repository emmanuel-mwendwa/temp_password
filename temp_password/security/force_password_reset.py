import frappe
from frappe import _
from frappe.core.doctype.user import user as user_module
from frappe.sessions import clear_sessions
from frappe.utils import cint, now_datetime
from werkzeug.routing import RequestRedirect

STATE_DOCTYPE = "User Password Reset State"
REQUIRE_RESET_FIELD = "require_password_change"
PASSWORD_CHANGED_BY_FIELD = "password_changed_by"
PASSWORD_CHANGED_AT_FIELD = "password_changed_at"


def _is_state_storage_available():
	return frappe.db.table_exists(STATE_DOCTYPE)


def _must_reset_password(user):
	if not _is_state_storage_available():
		return False

	must_reset = frappe.db.get_value(STATE_DOCTYPE, {"user": user}, REQUIRE_RESET_FIELD)
	return bool(cint(must_reset))


def _upsert_user_state(user, require_password_change, changed_by=None, changed_at=None):
	if not _is_state_storage_available():
		return

	values = {REQUIRE_RESET_FIELD: cint(require_password_change)}
	if changed_by is not None:
		values[PASSWORD_CHANGED_BY_FIELD] = changed_by
	if changed_at is not None:
		values[PASSWORD_CHANGED_AT_FIELD] = changed_at

	state_name = frappe.db.get_value(STATE_DOCTYPE, {"user": user}, "name")
	if state_name:
		frappe.db.set_value(STATE_DOCTYPE, state_name, values, update_modified=False)
		return

	frappe.get_doc(
		{
			"doctype": STATE_DOCTYPE,
			"user": user,
			**values,
		}
	).insert(ignore_permissions=True)


def _is_request_allowed_for_forced_reset(path):
	if not path:
		return False

	if path in {
		"/login",
		"/logout",
		"/update-password",
		"/api/method/login",
		"/api/method/logout",
	}:
		return True

	if path in {
		"/api/method/frappe.core.doctype.user.user.update_password",
		"/api/method/frappe.core.doctype.user.user.test_password_strength",
	}:
		return True

	if path.startswith("/assets/") or path.startswith("/files/"):
		return True

	return False


def _get_force_reset_redirect(user):
	# Use stable route for logged-in users to avoid rotating one-time reset keys.
	return "/update-password?password_expired=true"


def before_request():
	user = frappe.session.user
	if not user or user == "Guest":
		return

	if user == "Administrator":
		return

	if frappe.form_dict.get("cmd") == "login":
		return

	if frappe.flags.in_install or frappe.flags.in_migrate or frappe.flags.in_patch:
		return

	if not _must_reset_password(user):
		return

	path = frappe.request.path or ""
	if _is_request_allowed_for_forced_reset(path):
		return

	if path.startswith("/api/"):
		frappe.throw(
			_("Password change is required before accessing this endpoint."),
			frappe.PermissionError,
		)

	raise RequestRedirect(_get_force_reset_redirect(user))


def on_user_update(doc, method=None):
	if doc.name in {"Guest", "Administrator"}:
		return

	if frappe.flags.in_install or frappe.flags.in_migrate or frappe.flags.in_patch:
		return

	temp_password = getattr(doc, "_User__new_password", None)
	if not temp_password:
		return

	actor = frappe.session.user or "Administrator"
	is_self_password_change = actor == doc.name

	_upsert_user_state(
		doc.name,
		require_password_change=0 if is_self_password_change else 1,
		changed_by=actor,
		changed_at=now_datetime(),
	)

	if not is_self_password_change:
		clear_sessions(user=doc.name, keep_current=False, force=True)


@frappe.whitelist(allow_guest=True, methods=["POST"])
def update_password(new_password, logout_all_sessions=0, key=None, old_password=None):
	result = user_module.update_password(
		new_password,
		logout_all_sessions=logout_all_sessions,
		key=key,
		old_password=old_password,
	)

	# Core function logs in the target user on success.
	target_user = frappe.session.user
	if target_user and target_user not in {"Guest", "Administrator"}:
		_upsert_user_state(
			target_user,
			require_password_change=0,
			changed_by=target_user,
			changed_at=now_datetime(),
		)

	return result
