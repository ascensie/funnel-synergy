# Epic 7: Frappe Drive Integration (Document Storage)

## Resources

- **GitHub**: https://github.com/frappe/drive
- **Documentation**: https://docs.frappe.io/drive
- **Type**: Frappe Ecosystem App

## Epic Goal

Integrate Frappe Drive to provide secure document storage, file sharing, and version control for all customer files, quotes, invoices, and team documents. This creates a central document repository that integrates seamlessly with CRM contacts, deals, and the accounting module.

## Story 7.1: Frappe Drive Installation & Setup

**As a** developer,
**I want** to install and configure Frappe Drive,
**so that** users can store and manage documents within Funnel Synergy.

### Acceptance Criteria

- Frappe Drive installed via: `bench get-app drive && bench --site [site] install-app drive`
- Drive accessible from main navigation
- Organization-level folder structure auto-created on signup
- User permissions configured per organization
- Storage quota limits set per plan (ZZP: 10GB, SMB: 50GB, Agency: 200GB)
- Integration with Frappe's file attachment system
- Drive settings page accessible to Organization Admin

### Integration Points

- Links to CRM module for contact/deal-specific folders
- Links to accounting module for invoice/quote attachments
- Links to Frappe Builder for media library

## Story 7.2: Document Storage Per Contact/Deal

**As a** business owner,
**I want** automatic document folders for each contact and deal,
**so that** all client files are organized and easy to find.

### Acceptance Criteria

- Auto-create folder when new contact created in CRM
- Auto-create folder when new deal/quote created
- Folder naming convention: `Contacts/[Company Name]/[Contact Name]`
- Deal folders: `Deals/[Deal Name]/Documents`
- Upload files directly from contact detail page
- View all files associated with contact in timeline
- Drag-and-drop file upload interface
- Supported file types: PDF, DOCX, XLSX, images, ZIP
- File size limit: 50MB per file

### Integration Points

- CRM contact detail page shows linked Drive folder
- Quote/invoice PDFs automatically saved to contact folder
- Activity timeline shows document upload events

## Story 7.3: File Sharing & Permissions

**As a** business owner,
**I want** to share files securely with clients and team members,
**so that** everyone has access to the right documents.

### Acceptance Criteria

- Generate shareable links with expiration dates
- Password-protect shared links
- Share with specific email addresses
- Permission levels: View only, Comment, Edit
- Client portal access to shared folders
- Email notification when file shared
- Track who viewed/downloaded files
- Revoke access to shared files
- Audit log for all file access

### Integration Points

- Share files directly from contact page
- Email shared file links via Frappe email system
- Client portal (Frappe Portal) shows shared files

## Story 7.4: Version Control & History

**As a** business owner,
**I want** version history for all documents,
**so that** I can track changes and restore previous versions.

### Acceptance Criteria

- Automatic versioning on file update
- View version history per file
- Compare versions side-by-side
- Restore previous version with one click
- Version comments/notes
- Download specific version
- Retention: Keep all versions for 90 days, then archive
- Show who made changes and when

### Integration Points

- Version history accessible from CRM timeline
- Quote/invoice revisions linked to file versions

## Story 7.5: Search & Organization

**As a** business owner,
**I want** powerful search and organization tools,
**so that** I can find any document quickly.

### Acceptance Criteria

- Full-text search across all documents
- Filter by file type, date, contact, deal
- Tag files with custom labels
- Create custom folder structures
- Move files between folders (drag-drop)
- Bulk file operations (move, delete, share)
- Recently accessed files widget
- Favorites/starred files
- Smart folders (auto-populate based on rules)

### Integration Points

- Global search includes Drive files
- Search results link to related CRM records
- Dashboard widget shows recent documents

## Technical Requirements

### Installation

```bash
# Install Frappe Drive
bench get-app drive https://github.com/frappe/drive
bench --site funnel-synergy.com install-app drive

# Configure storage backend
# Edit site_config.json:
{
  "drive_storage_provider": "local",  # or "s3" for cloud
  "drive_storage_path": "./sites/funnel-synergy.com/drive",
  "drive_max_file_size": 52428800  # 50MB in bytes
}
```

### API Integration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/integrations/drive.py

import frappe
from frappe import _

@frappe.whitelist()
def create_contact_folder(contact_name):
    """Create Drive folder for new contact"""
    contact = frappe.get_doc("Contact", contact_name)
    company_name = contact.company_name or "Individual"

    # Create folder structure
    folder_path = f"Contacts/{company_name}/{contact.full_name}"

    drive_folder = frappe.get_doc({
        "doctype": "Drive Entity",
        "title": contact.full_name,
        "parent_drive_entity": get_or_create_company_folder(company_name),
        "is_group": 1,
        "entity_type": "folder"
    })
    drive_folder.insert()

    # Link to contact
    contact.drive_folder = drive_folder.name
    contact.save()

    return drive_folder.name

def get_or_create_company_folder(company_name):
    """Get or create company folder under Contacts"""
    existing = frappe.db.get_value("Drive Entity", {
        "title": company_name,
        "parent_drive_entity": get_contacts_root_folder()
    })

    if existing:
        return existing

    folder = frappe.get_doc({
        "doctype": "Drive Entity",
        "title": company_name,
        "parent_drive_entity": get_contacts_root_folder(),
        "is_group": 1,
        "entity_type": "folder"
    })
    folder.insert()

    return folder.name

@frappe.whitelist()
def attach_file_to_contact(contact_name, file_url):
    """Link Drive file to CRM contact"""
    # Create activity in CRM timeline
    frappe.get_doc({
        "doctype": "CRM Activity",
        "contact": contact_name,
        "activity_type": "File Upload",
        "description": f"Document uploaded: {file_url}",
        "drive_file": file_url
    }).insert()
```

### Hooks Configuration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/hooks.py

# Document events for Drive integration
doc_events = {
    "Contact": {
        "after_insert": "funnel_synergy.integrations.drive.create_contact_folder"
    },
    "Quote": {
        "after_insert": "funnel_synergy.integrations.drive.create_quote_folder",
        "on_update": "funnel_synergy.integrations.drive.save_quote_pdf"
    },
    "Invoice": {
        "on_update": "funnel_synergy.integrations.drive.save_invoice_pdf"
    }
}
```

## Development Estimate

- Installation & Setup: 1 day
- Folder auto-creation: 2 days
- File sharing & permissions: 3 days
- Version control: 2 days
- Search & organization: 2 days
- Testing & Bug Fixes: 2 days
- **Total: ~12 days (2.5 weeks)**

## Success Metrics

- 90% of contacts have associated Drive folders
- Average file retrieval time <5 seconds
- 70% of users upload at least 5 documents per month
- Zero file permission breaches
- File search accuracy >95%
