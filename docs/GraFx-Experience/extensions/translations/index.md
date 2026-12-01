# Translations

GraFx Experience can show the portal in several languages. When users browse in a language, the portal interface follows it too.

You translate two kinds of content, in two places:

| What | Where you translate it |
|---|---|
| Page content | In the page editor of **GraFx Portal Builder**, with the **Translations** menu |
| Labels: field names and values, space names, user group names, the login page, and template names | In the **Translations** extension in the **Admin Console** |

A label without a translation shows in the default language. A page without a translation is hidden for users in that language.

## Before you start

Translations need the **Translations** extension. If it is missing under **Admin Console** > **Extensions** > **Installed**, contact CHILI publish.

Then set the languages you want to work with. See [Set the available languages](#set-the-available-languages).

## Set the available languages

1. Open **Admin Console** > **Extensions** > **Installed** > **Translations**.
2. Select **Settings** in the side navigation.
3. Under **Available languages**, manage the list:
    - To add a language, open the dropdown on the right and search for it.
    - To remove a language, click the **×** on its tag.

Only the languages listed here are available, both in the page editor and in the Translations extension.

The default language of your portal is set separately. Every missing label translation falls back to it.

## Translate page content

Page content is translated in the page editor, not in the Translations extension.

1. Open the page in the [page editor](/GraFx-Experience/admin/pages/#page-editor).
2. In the top bar, open the **Translations** menu and pick a language that has no translation yet.
3. The editor creates a copy of the page. Enter the translated page name and title, and pick the language to copy the content from.
4. Translate the content on the page.
5. Open **Save & Publish** and select **Publish this page**, or **Publish all pages** if you translated several pages. See [Publish changes](/GraFx-Experience/admin/pages/#publish-changes).

From the **Translations** menu you can also go back to the default language or open an existing translation.

A translated page appears in the navigation for users who browse in that language. A page without a translation is hidden for them. They can switch to the default language to see it.

The page tree marks the pages that have no translation yet. If you open one while you edit another language, the editor asks you to switch to the default language and create a translation first.

!!! note "One page tree and one set of permissions for all languages"
    Content can differ per language, but the page tree and permissions are shared. You can't change the page tree for one language, or give a translation different permissions from the default-language page.

## Translate labels

Open **Admin Console** > **Extensions** > **Installed** > **Translations**. The side navigation lists the kinds of labels you can translate:

| Section | What you translate |
|---|---|
| **Fields** | Field names and descriptions |
| **Field values** | The values of select fields |
| **Spaces** | Space names |
| **User groups** | Group names and descriptions |
| **Login page** | The login page title and extra text |
| **GraFx templates** | Template names and descriptions |
| **GraFx translation keys** | GraFx Studio interface labels and variable names |

Every section works the same way:

1. Open the section. It lists the items with their **Name**, **Description**, and **Translation status**.
2. Find an item with **Search by name or ID**, or browse the list.
3. Open the item.
4. For each language, enter the **Name** and, where available, the **Description**. The default language row shows the original text.
5. Click **Save**.

A translation only changes how a label appears in a language. The field, space, or user group itself stays the same.
