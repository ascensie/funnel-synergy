# Epic 9: Frappe LMS Integration (Learning & Courses)

## Resources

- **GitHub**: https://github.com/frappe/lms
- **Documentation**: https://docs.frappe.io/lms
- **Type**: Frappe Ecosystem App

## Epic Goal

Integrate Frappe LMS to provide customer onboarding, training courses, and a knowledge base. This enables businesses to educate customers, reduce support burden, and create additional revenue streams through paid courses.

## Story 9.1: Frappe LMS Installation & Setup

**As a** developer,
**I want** to install and configure Frappe LMS,
**so that** users can create and deliver online courses.

### Acceptance Criteria

- Frappe LMS installed via: `bench get-app lms && bench --site [site] install-app lms`
- LMS accessible from main navigation
- Course catalog page configured
- Video hosting configured (Vimeo or self-hosted)
- Course categories created
- Dutch course templates
- Instructor roles assigned
- LMS settings accessible to Organization Admin

### Integration Points

- Links to CRM for student enrollment tracking
- Links to accounting for paid course billing
- Links to Drive for course materials storage

## Story 9.2: Customer Onboarding Courses

**As a** business owner,
**I want** to create onboarding courses for new customers,
**so that** they can learn to use Funnel Synergy effectively.

### Acceptance Criteria

- Course builder with drag-drop lessons
- Video lessons with progress tracking
- Text lessons with rich formatting
- Quizzes and assessments
- Downloadable resources (PDFs, templates)
- Course completion certificates
- Auto-enroll customers on signup
- Progress notifications to customer
- Gamification (badges, points)

### Integration Points

- Auto-enroll CRM contacts in relevant courses
- Track course completion in CRM timeline
- Send certificate via email (Frappe email)

## Story 9.3: Knowledge Base & Documentation

**As a** customer,
**I want** searchable documentation and tutorials,
**so that** I can find answers quickly.

### Acceptance Criteria

- Public knowledge base (help.funnel-synergy.com)
- Article categories and tags
- Full-text search
- Embedded videos and images
- Code snippets with syntax highlighting
- Related articles suggestions
- Article ratings and feedback
- Print-friendly article view
- Mobile-responsive design
- Dutch language support

### Integration Points

- Link knowledge base articles in Helpdesk responses
- Show related articles in customer portal
- Track article views in analytics

## Story 9.4: Paid Course Marketplace

**As a** business owner,
**I want** to sell courses to generate additional revenue,
**so that** I can monetize my expertise.

### Acceptance Criteria

- Course pricing configuration
- One-time payment or subscription
- Course bundles and discounts
- Checkout integration with Mollie
- Automatic enrollment on payment
- Invoice generation for course purchases
- Affiliate/referral program
- Course reviews and ratings
- Course preview (free sample lessons)

### Integration Points

- Payment processing via Frappe Payments + Mollie
- Invoice generation via accounting module
- Student management linked to CRM contacts

## Story 9.5: Progress Tracking & Certificates

**As a** course instructor,
**I want** to track student progress and issue certificates,
**so that** I can measure learning outcomes.

### Acceptance Criteria

- Student dashboard with progress overview
- Lesson completion tracking
- Quiz scores and attempts
- Time spent per lesson
- Certificate templates with custom branding
- Automatic certificate generation on course completion
- Certificate verification URL
- Export student progress to CSV
- Completion notifications

### Integration Points

- Update CRM contact with course completions
- Create CRM activity on certificate earned
- Include certificates in student's Drive folder

## Technical Requirements

### Installation

```bash
# Install Frappe LMS
bench get-app lms https://github.com/frappe/lms
bench --site funnel-synergy.com install-app lms

# Configure LMS settings
# Edit site_config.json:
{
  "lms_domain": "https://learn.funnel-synergy.com",
  "lms_video_provider": "vimeo",  # or "youtube" or "self-hosted"
  "lms_enable_certificates": 1,
  "lms_enable_paid_courses": 1
}
```

### API Integration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/integrations/lms.py

import frappe
from frappe import _

@frappe.whitelist()
def enroll_contact_in_course(contact_name, course_name):
    """Enroll CRM contact in LMS course"""
    contact = frappe.get_doc("Contact", contact_name)

    # Check if already enrolled
    existing = frappe.db.exists("LMS Enrollment", {
        "member": contact.email_id,
        "course": course_name
    })

    if existing:
        return {"status": "already_enrolled", "enrollment": existing}

    # Create enrollment
    enrollment = frappe.get_doc({
        "doctype": "LMS Enrollment",
        "member": contact.email_id,
        "member_name": contact.full_name,
        "course": course_name,
        "enrollment_date": frappe.utils.today()
    })
    enrollment.insert()

    # Create CRM activity
    frappe.get_doc({
        "doctype": "CRM Activity",
        "contact": contact_name,
        "activity_type": "Course Enrollment",
        "title": f"Enrolled in course: {course_name}",
        "lms_enrollment": enrollment.name
    }).insert()

    # Send welcome email
    send_course_welcome_email(enrollment.name)

    return {"status": "enrolled", "enrollment": enrollment.name}

@frappe.whitelist()
def get_contact_courses(contact_name):
    """Get all courses for a contact"""
    contact = frappe.get_doc("Contact", contact_name)

    courses = frappe.get_all("LMS Enrollment",
        filters={"member": contact.email_id},
        fields=["course", "enrollment_date", "progress", "completed"]
    )

    return courses

def track_course_completion(doc, method):
    """Update CRM when course is completed"""
    if doc.completed and doc.member:
        # Find contact by email
        contact = frappe.db.get_value("Contact", {"email_id": doc.member})

        if contact:
            # Create activity
            frappe.get_doc({
                "doctype": "CRM Activity",
                "contact": contact,
                "activity_type": "Course Completed",
                "title": f"Completed course: {doc.course}",
                "description": f"Certificate earned: {doc.certificate_url}"
            }).insert()

            # Send congratulations email
            send_completion_email(contact, doc.course)
```

### Hooks Configuration

```python
# frappe-bench/apps/funnel_synergy/funnel_synergy/hooks.py

doc_events = {
    "LMS Enrollment": {
        "on_update": "funnel_synergy.integrations.lms.track_course_completion"
    },
    "Contact": {
        "after_insert": "funnel_synergy.integrations.lms.auto_enroll_onboarding"
    }
}
```

## Development Estimate

- Installation & Setup: 1 day
- Course builder interface: 3 days
- Knowledge base: 2 days
- Paid course marketplace: 3 days
- Progress tracking & certificates: 2 days
- CRM integration: 2 days
- Testing: 2 days
- **Total: ~15 days (3 weeks)**

## Success Metrics

- 80% of new customers complete onboarding course
- Knowledge base deflects 40% of support tickets
- Average course completion rate >60%
- Paid courses generate €5K+ MRR by month 12
- Customer satisfaction with training >4.5/5
