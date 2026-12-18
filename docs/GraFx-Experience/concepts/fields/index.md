# Fields

Fields are reusable metadata elements that allow admins to enrich templates, projects, production channels, outputs, and users with structured information.

A field is defined once and can then be assigned to templates, projects, production channels, outputs, or users. The same field can be used across multiple templates.

Fields are managed in the **general settings** of GraFx Experience, not in the GraFx admin. This separation allows fields to be used beyond GraFx content, for example in other editors and tools in the platform, making it possible to define permissions and metadata consistently across content types.

## What fields are used for

Fields serve two distinct purposes:

**Categorization and filtering**
Fields can hold values that describe a template — for example, its type, intended output, or target region. End users can filter the campaigns page by these values to find the right template faster.

**Access control**
User group fields define which groups of users can see and work with a specific template. When a user group field is assigned to a template, only users belonging to one of the selected groups will see that template in the portal.

## Field types

A field has one of these types:

**Select**
A list of predefined options. When assigned to a template, an admin picks one or more of those options as the field's value. Examples: Template Type (Employer Branding, Campaign, Social Media), Output Intent (Print, Digital), Region (Europe, North America).

Select fields can be used as filters on the campaigns page, and as display information on project cards.

**User Group**
Links a field to user groups defined in GraFx Experience. Used to control access — a template with a User Group field will only be visible to users who belong to one of the selected groups. When no User Group field is assigned to a template, the template is visible to all users.

**Text**, **Textarea**, and **Checkbox**
A value that admins type or tick, on one line, on several lines, or as on and off.

## Where fields are used

A field can be applied to one or more of the following:

| Applied to | Effect |
|---|---|
| Template | Controls visibility and filtering on the campaigns page |
| Project | Controls visibility in the projects overview and enables project-level filtering |
| Production channel | Controls which user groups can access a production channel |
| Production output | Controls which user groups can view specific production outputs |
| User | Stores information about each user of the portal, such as a job function or a primary market |

## Required fields

A field can be marked **Required** on templates. Every template then needs a value for it before it can be set to Active, so metadata that filters or access control depend on is never forgotten. Templates that are already active stay active; admins see which values are missing the next time they open the template.

See [Make a field required on templates](/GraFx-Experience/guides/manage-fields/#make-a-field-required-on-templates).

## Fields on users

A field used on **User** stores a value for every user of the portal. Admins set the values on the user's page in the **Admin Console**.

A value on a user is information only. It doesn't give or limit access, and a user group field on a user doesn't change the groups that user belongs to.

See [Capture information about users](/GraFx-Experience/guides/manage-fields/#capture-information-about-users).

## Help text

Every field can have a help text. It is shown under the field wherever a value is entered: on the template page, in the create project dialog, on the production channel form, in the checkout, and on the user's page. Translate it the same way as the field name.

## Required fields

A field can be marked **Required** on templates. Every template then needs a value for it before it can be set to Active, so templates don't go live without the metadata that filters or access control depend on. Templates that are already active stay active, also without a value. Admins see which values are missing the next time they open the template, so review active templates after you make a field required. A template where no User Group field has a value is visible to all users.

See [Make a field required on templates](/GraFx-Experience/guides/manage-fields/#make-a-field-required-on-templates).

## Relationship to templates

Fields are defined centrally and then assigned to individual templates. When a field is assigned to a template, an admin sets its value for that template. The same field (e.g. "Template Type") can have different values on different templates.

See [Manage fields](/GraFx-Experience/guides/manage-fields/) for step-by-step instructions on creating and assigning fields.

## Fields and permission groups

User group fields also drive field-based visibility in [permission groups](/GraFx-Experience/admin/permission-groups/#field-based-visibility). For example, a permission group can limit a user group to the templates and projects of one region. The same fields work for templates and projects, so access stays consistent across both.
