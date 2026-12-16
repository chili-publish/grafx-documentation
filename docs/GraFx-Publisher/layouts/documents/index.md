# Layouts documents

A document is what a user creates from a [Layouts template](/GraFx-Publisher/layouts/templates/). Admins see every document in the portal, and can step in where users can't: reassign a stuck document, or restore one deleted by mistake.

## The documents list

Open **Admin Console** > **Extensions** > **Installed** > **Layouts** > **Documents**.

| Column | What it shows |
|---|---|
| **ID** | The document ID |
| **Template** | The ID of the GraFx Publisher template |
| **Creator** | The user who created the document |
| **Editor** | The user working on the document now |
| **Created** | When it was created |
| **Updated** | When it last changed |
| **Status** | Where the document is in the workflow, for example editing, locked, archived, or sent to the printer |

## Change the creator or editor

Admins can change a document's **creator** and **editor**. Use this when a document is stuck, for example because the current editor is unavailable or left the organization without transferring their documents.

In the portal, users can only transfer documents to the people allowed by the template's [collaboration settings](/GraFx-Publisher/layouts/templates/#collaboration-settings). Here, admins can assign any user.

## Restore a deleted document

Admins can **restore** a document that was deleted by mistake, for up to 30 days.

After 30 days the document is deleted permanently. The GraFx Publisher document and the assets used in it are removed from the server. The document may still show in the list, greyed out and with fewer actions, but it can't be restored.

## Statistics

Open **Admin Console** > **Extensions** > **Installed** > **Layouts** > **Statistics** and set a **date range** to report on documents and exports.

The chart at the top counts documents by status:

| Status | Documents that are |
|---|---|
| **Editing** | Being edited |
| **Approved** | Approved |
| **Locked** | Locked and no longer editable |
| **Declined** | Declined in approval |
| **Approval requested** | Waiting for approval |
| **Approval in progress** | In an active approval |
| **Locked and sent to print partner** | Locked and sent for printing |
| **Order data declined** | Declined as a print order |

The **Activity** section covers the date range:

| Metric | What it shows |
|---|---|
| **Document creations** | Documents created |
| **Document renders** | Documents exported and downloaded |
| **Popular templates** | The number of documents per template |
| **Most active users** | The users who created the most documents |

Each section shows its top 10. Download the full report of a section as CSV, for example for a quarterly usage review.
