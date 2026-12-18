# Template status

Every template in GraFx Experience has a status. The status decides whether end users can see the template and work with it. It works together with [template versioning](/GraFx-Experience/concepts/template-versioning/): a template must be **Active** and have a published version before users can start projects from it.

## The four statuses

| Status | What it means |
|---|---|
| **Needs configuration** | The template was added from your CHILI GraFx environment and is not set up yet. Admins see it in the template list; end users don't |
| **Active** | The template is available. End users can browse it and start projects once a version is published |
| **Inactive** | The template is hidden from end users. Use it for templates that aren't ready yet, or to retire a template without deleting it |
| **Expired** | The template has no published version left, because every version was expired. End users can't produce new output from it |

A template gets **Needs configuration** on its own, when GraFx Experience adds it from your CHILI GraFx environment. See [Drafts follow GraFx Studio](/GraFx-Experience/concepts/template-versioning/#drafts-follow-grafx-studio).

You set **Active** or **Inactive** yourself: when you add or edit a template, or with **Set active** and **Set inactive** in the **⋯** menu of the templates list. See [Design Systems in GraFx Experience](/GraFx-Experience/admin/design-systems/#templates-list).

A template becomes **Expired** on its own, when you expire its last published version. See [Expiring a version](/GraFx-Experience/concepts/template-versioning/#expiring-a-version).

## Expired versions and existing projects

Expiring one version doesn't expire the template while another published version remains. Projects on an expired version can no longer be edited or used for output. When end users try, they are guided to create the project again on the newest published version.

## Status and your license

Only **Active** templates count toward the template limit of your license. On the Admin Console home, **Templates** shows the active templates against your limit, and **Total templates** shows every template with the number of inactive and expired ones. See [Admin Console home](/GraFx-Experience/admin/overview/#admin-console-home).

When you reach the limit, set templates you no longer use to **Inactive** before you add new ones.

## Find templates by status

In the templates list of the GraFx admin, filter on **Status** to see only **Needs configuration**, **Active**, **Inactive**, or **Expired** templates. Combine the filter with search, which looks at the name, the reference, and the GraFx Studio ID.
