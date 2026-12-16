app_name = "sms_gateway"
app_title = "SMS Gateway"
app_publisher = "appjr5"
app_description = "SMS gateway with provider layer, replies, and order confirmation"
app_email = "99131294+appjr5@users.noreply.github.com"
app_license = "mit"

app_logo_url = "/assets/sms_gateway/images/sms-gateway-logo.svg"
app_home = "/desk/sms-gateway"

add_to_apps_screen = [
	{
		"name": "sms_gateway",
		"logo": "/assets/sms_gateway/images/sms-gateway-logo.svg",
		"title": "SMS Gateway",
		"route": "/desk/sms-gateway",
		"has_permission": "sms_gateway.setup.check_app_permission",
		"sequence_id": 50,
	}
]

app_include_js = ["/assets/sms_gateway/js/send_sms.js?v=4", "/assets/sms_gateway/js/sms_dashboard.js?v=3"]
app_include_css = ["/assets/sms_gateway/css/sms_dashboard.css?v=3"]

after_install = "sms_gateway.setup.after_install"
after_migrate = "sms_gateway.setup.after_migrate"

fixtures = [
	{"dt": "Custom Field", "filters": [["module", "=", "SMS Gateway"]]},
	{"dt": "Print Format", "filters": [["name", "in", ["SMS Sales Order", "SMS Sales Invoice"]]]},
	{"dt": "Workflow", "filters": [["name", "=", "SMS Template Approval"]]},
	{"dt": "Workflow State", "filters": [["name", "in", ["Draft", "Sent for approval", "Approved", "Retired"]]]},
	{"dt": "Workflow Action Master", "filters": [["name", "in", ["Send for Approval", "Approve", "Reject", "Retire"]]]},
]

# Replace Frappe's SMS path so built-in Notifications go through the gateway [R-001]
send_sms = "sms_gateway.gateway.send_sms_hook"
jinja = {"methods": ["sms_gateway.print_helpers.delivery_notes"]}

scheduler_events = {
	"cron": {"* * * * *": ["sms_gateway.gateway.send_due"]},
	"hourly": ["sms_gateway.gateway.read_balances"],
}

doc_events = {
	"Customer": {"validate": "sms_gateway.order_confirmation.validate_customer"},
	"Contact": {"validate": "sms_gateway.order_confirmation.validate_contact"},
	"Sales Order": {
		"before_submit": "sms_gateway.order_confirmation.before_submit_sales_order",
		"on_submit": "sms_gateway.order_confirmation.on_submit_sales_order",
	},
	"Delivery Note": {"validate": "sms_gateway.order_confirmation.validate_delivery_note"},
	"Sales Invoice": {"validate": "sms_gateway.order_confirmation.validate_sales_invoice"},
	"Pick List": {"validate": "sms_gateway.order_confirmation.validate_pick_list"},
	"Notification": {"validate": "sms_gateway.notifications.validate_notification"},
}

export_python_type_annotations = True
