app_name = "temp_password"
app_title = "Temp Password"
app_publisher = "Mwendwa"
app_description = "Set Temporary Passwords for new users"
app_email = "mwendwae054@gmail.com"
app_license = "agpl-3.0"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "temp_password",
# 		"logo": "/assets/temp_password/logo.png",
# 		"title": "Temp Password",
# 		"route": "/temp_password",
# 		"has_permission": "temp_password.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/temp_password/css/temp_password.css"
# app_include_js = "/assets/temp_password/js/temp_password.js"

# include js, css files in header of web template
# web_include_css = "/assets/temp_password/css/temp_password.css"
# web_include_js = "/assets/temp_password/js/temp_password.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "temp_password/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "temp_password/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "temp_password.utils.jinja_methods",
# 	"filters": "temp_password.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "temp_password.install.before_install"
# after_install = "temp_password.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "temp_password.uninstall.before_uninstall"
# after_uninstall = "temp_password.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "temp_password.utils.before_app_install"
# after_app_install = "temp_password.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "temp_password.utils.before_app_uninstall"
# after_app_uninstall = "temp_password.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "temp_password.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "temp_password.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"User": {
		"on_update": "temp_password.security.force_password_reset.on_user_update",
	},
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"temp_password.tasks.all"
# 	],
# 	"daily": [
# 		"temp_password.tasks.daily"
# 	],
# 	"hourly": [
# 		"temp_password.tasks.hourly"
# 	],
# 	"weekly": [
# 		"temp_password.tasks.weekly"
# 	],
# 	"monthly": [
# 		"temp_password.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "temp_password.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "temp_password.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
override_whitelisted_methods = {
	"frappe.core.doctype.user.user.update_password": "temp_password.security.force_password_reset.update_password"
}
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "temp_password.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
before_request = ["temp_password.security.force_password_reset.before_request"]
# after_request = ["temp_password.utils.after_request"]

# Job Events
# ----------
# before_job = ["temp_password.utils.before_job"]
# after_job = ["temp_password.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"temp_password.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
