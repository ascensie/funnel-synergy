"""
Zenyu Extensions Desktop Configuration
"""

from frappe import _


def get_data():
	return [
		{
			"module_name": "Zenyu Extensions",
			"category": "Modules",
			"label": _("Zenyu Extensions"),
			"color": "#FF5733",
			"icon": "octicon octicon-file-directory",
			"type": "module",
			"description": "Dutch Market Extensions for Zenyu"
		}
	]
