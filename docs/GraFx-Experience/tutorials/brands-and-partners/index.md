# Permissions: Brands and partners

This is the most advanced of the permissions tutorials. Your organization has two brands, each with its own space. Staff sign in with their work account through Single Sign-On (SSO), external agencies create content for one brand, and a print partner handles the print orders.

The permissions tutorials go from simple to advanced:

- [One team, one brand](/GraFx-Experience/tutorials/one-team/)
- [Teams per region](/GraFx-Experience/tutorials/teams-per-region/)
- **Brands and partners** (this tutorial)

## The scenario

| Who | What they do | Which items | How they sign in |
|---|---|---|---|
| Global brand managers | Build and publish templates, approve projects | Both brands | SSO |
| Brand marketing | Create projects, download output, send print orders | Their own brand | SSO |
| Agencies: Studio North for Brand A, Studio South for Brand B | Create projects from the templates shared with them | Their client's brand, and only their own projects | SSO, as guests in your directory |
| Print partner, PrintCo | Follow the print orders | Print orders of both brands | Invitation |

**What you set up:**

- Two spaces, **Brand A** and **Brand B**
- Function groups for what people do, and scope groups for the brand they work on
- SSO claims that put staff and agencies in their groups at every sign-in
- Email domain mapping that gives each agency the scope group of its client
- Folders and pages that only some groups can open
- A **Brand** field, four permission groups, and a production channel

## Before you start

- You finished [Teams per region](/GraFx-Experience/tutorials/teams-per-region/), or know how function groups, scope groups, and field filters work.
- You have the **Admin** or **Account Owner** role.
- SSO is part of your license, and CHILI publish has connected your identity provider (IdP). See [Set up SSO](/GraFx-Experience/admin/single-sign-on/#set-up-sso).
- Your license allows at least two spaces.
- Your IT team added staff and agency users to groups in your directory, and sent you the exact group values your IdP sends.

## Step 1: Plan the groups

Write the whole setup down first. It is the reference for every step that follows, and for your IT team.

| User group | Job | User group type | How users get it |
|---|---|---|---|
| Global brand managers | Function | Function | SSO claim `gx_global` |
| Brand marketing | Function | Function | SSO claim `gx_marketing` |
| Agencies | Function | Partner | SSO claim `gx_partner` |
| Print partner | Function | Partner | Invitation |
| Brand A | Scope | Brand | SSO claim `gx_brand_a`, or email domain `studionorth.com` |
| Brand B | Scope | Brand | SSO claim `gx_brand_b`, or email domain `studiosouth.com` |

The claim values are examples. Use the exact values your IdP sends.

## Step 2: Add the user group types

1. Go to **Admin Console** > **Settings** > **Advanced**.
2. Under **Types**, add the rows **Function**, **Partner**, and **Brand**. Skip the ones you already have from Teams per region.
3. Click **Save changes**.

## Step 3: Create the user groups

1. Go to **Admin Console** > **Users and groups** > **User groups** and click **Create**.
2. Create the six groups from step 1, each with its **User group type**.

!!! abstract "Screenshot to add: `t3-01.png`"
    The **User groups** list with the six groups and their types.

## Step 4: Create a space per brand

1. Go to **Admin Console** > **Spaces** and click **Create**.
2. Create **Brand A**:

    | Setting | Value |
    |---|---|
    | **Space name** | Brand A |
    | **Access** | Brand A, Global brand managers |
    | **Space image** | An image of Brand A, for the launchpad tile |

3. Click **Save**, and create **Brand B** in the same way, with **Brand B** and **Global brand managers**.

!!! abstract "Screenshot to add: `t3-02.png`"
    The form to create the **Brand A** space, with **Brand A** and **Global brand managers** under **Access**.

The scope groups open the spaces: everyone in **Brand A** opens the Brand A space, whatever their function. Global brand managers open both spaces, so they land on the launchpad and pick a brand. Everyone else has access to one space and goes straight to it. See [The launchpad](/GraFx-Experience/admin/spaces/#the-launchpad).

## Step 5: Map the SSO claims to user groups

1. Go to **Admin Console** > **Extensions** > **Installed** > **Single Sign-On (SSO)**.
2. Select **Settings** in the side navigation.
3. Under the user group source, click **Add mapping** for each value:

    | Claim name | Value | User group |
    |---|---|---|
    | The groups claim of your IdP | `gx_global` | Global brand managers |
    | The groups claim of your IdP | `gx_marketing` | Brand marketing |
    | The groups claim of your IdP | `gx_partner` | Agencies |
    | The groups claim of your IdP | `gx_brand_a` | Brand A |
    | The groups claim of your IdP | `gx_brand_b` | Brand B |

4. Click **Save changes**.

!!! abstract "Screenshot to add: `t3-03.png`"
    The SSO **Settings** with the five mappings.

!!! warning "Values must match exactly"
    **Claim name** and **Value** must match what your IdP sends, character for character. See [Map claims to user groups](/GraFx-Experience/admin/single-sign-on/#map-claims-to-user-groups).

At every sign-in, users get every group that matches their claims. A brand marketer for Brand A gets **Brand marketing** and **Brand A**.

## Step 6: Give agencies the scope of their client

All agency users are in one group in your directory, `gx_partner`, so SSO gives them **Agencies**. Email domain mapping adds the brand they work for.

1. Go to **Admin Console** > **Users and groups** > **Email domain mapping**.
2. Map `studionorth.com` to **Brand A**.
3. Map `studiosouth.com` to **Brand B**.

!!! abstract "Screenshot to add: `t3-04.png`"
    The **Email domain mapping** page with the two domains mapped.

| Email address | Groups after sign-in |
|---|---|
| `anna@studionorth.com` | Agencies, Brand A |
| `ben@studiosouth.com` | Agencies, Brand B |

See [Email domain mapping](/GraFx-Experience/admin/users-and-groups/#email-domain-mapping).

## Step 7: Invite the print partner

The print partner isn't in your directory, so you invite them.

1. Go to **All users** and click **Invite**.
2. Enter the addresses of the PrintCo team.
3. Choose **User**, then select **Print partner**, **Brand A**, and **Brand B**.
4. Click **Send invite**.

The scope groups give the print partner access to both spaces, and to the print orders of both brands.

## Step 8: Set page access in each space

Agencies and the print partner open the brand space, but they don't need every page in it. Put the pages in folders, and set access on the folders. Do this in both spaces.

1. Open the space in the page editor, and click **Pages** in the toolbar.
2. Add a folder named **Campaigns** with the campaigns page and the projects page. In **Folder settings** > **Access**, choose **Select specific user groups**: **Global brand managers**, **Brand marketing**, and **Agencies**.
3. Add a folder named **Internal** for pages only your staff should see. Set its access to **Global brand managers** and **Brand marketing**.
4. Add a page named **Print orders**, with the **GraFx Production Output** component. In **Page settings** > **Access**, select **Global brand managers**, **Brand marketing**, and **Print partner**.

!!! abstract "Screenshot to add: `t3-05.png`"
    The **Access** settings of the **Internal** folder, with **Select specific user groups** and the two groups.

!!! abstract "Screenshot to add: `t3-06.png`"
    The page tree of the Brand A space with the **Campaigns** and **Internal** folders and the **Print orders** page.

Users only see the pages they have access to, so each group gets its own navigation. See [Visibility & access](/GraFx-Experience/admin/page-visibility/) and [Folders](/GraFx-Experience/admin/navigation/#folders).

## Step 9: Label the templates with the brand

1. Create a field named **Brand**, of type **User Group**, used on **Template** and **Project**. See [step 5 of Teams per region](/GraFx-Experience/tutorials/teams-per-region/#step-5-create-the-region-field).
2. In the GraFx admin, open each template and set **Brand** in **Field values**:
    - A template of one brand gets that brand, for example **Brand A**.
    - A template shared by both brands gets **Brand A** and **Brand B**.

!!! abstract "Screenshot to add: `t3-07.png`"
    The **Field values** of a template with **Brand A** selected for **Brand**.

## Step 10: Create the permission groups

Create one permission group per function group, in **Admin Console** > **Settings** > **Permissions**:

| Permission group | Weight | Template | Project | Production output |
|---|---|---|---|---|
| **Global brand managers** | 100 | No field filter. **View**, **Create**, **Update**, **Delete**, **Publish** | No field filter. All actions | No field filter. All actions |
| **Brand marketing** | 50 | Field filter **Brand**, **All values**. **View** | Field filter **Brand**, **All values**. **View**, **Create**, **Update**, **Delete**, **Output** | None |
| **Agencies** | 10 | Field filter **Brand**, **All values**. **View** | **Create** | None |
| **Print partner** | 5 | None | None | **View** |

!!! abstract "Screenshot to add: `t3-08.png`"
    The permission group form for **Agencies**, with the **Brand** field filter on **Template** and only **Create** on **Project**.

Agencies get **Create** on projects, but not **View**. They still see and edit the projects they create, because users always keep access to what they created. They don't see the projects of your staff, or of another agency. In the same way, brand marketers follow the print orders they send. See [Your own resources](/GraFx-Experience/admin/permission-groups/#your-own-resources).

## Step 11: Set up the production channel

1. In the GraFx admin, go to **Production channels** and click **Create**.
2. Fill in:

    | Field | Value |
    |---|---|
    | **Name** | PrintCo |
    | **Type** | Print |
    | **Contact phone** | The phone number of PrintCo |
    | **Print manager email addresses** | The email addresses of the print managers at PrintCo |
    | **Available for user groups** | Global brand managers, Brand marketing |
    | **Production outputs available for user group** | Print partner |

3. Click **Save**.

![The Create production channel form filled in for PrintCo with type Print, before the user groups are added](t3-09.png){.screenshot-full}

Brand marketing sends print orders to PrintCo, and PrintCo follows them on the **Print orders** page. Agencies have no **Output** action, so a brand marketer sends their work to print. See [Set up a production channel](/GraFx-Experience/guides/set-up-production-channel/).

## Step 12: Test and go live

1. In **Admin Console** > **Settings** > **Permissions**, click **Test permissions**. Check one user of each function with a template of each brand.
2. Ask your IT team for a test user in each directory group, and sign in with each one in a private browser window.
3. For each test user, check:

    | Test user | Expected result |
    |---|---|
    | Global brand manager | The launchpad with both spaces. Every template, project, and print order |
    | Brand marketer, Brand A | Straight into the Brand A space, with the **Campaigns** and **Internal** folders and the **Print orders** page. Brand A and shared templates |
    | Agency user, `studionorth.com` | Straight into the Brand A space, with the **Campaigns** folder but not **Internal** or **Print orders**. Brand A and shared templates, and only their own projects |
    | Print partner | The launchpad with both spaces, with the **Print orders** page but not **Campaigns** or **Internal**. The print orders of both brands, and no templates |

4. In **Admin Console** > **Users and groups** > **All users**, open each test user, and check their groups. SSO users show an **SSO** badge.

!!! abstract "Screenshot to add: `t3-10.png`"
    The Brand A space as the Studio North test user sees it, with the **Campaigns** folder and without **Internal** or **Print orders**.

SSO is ready when sign-in works and the groups match your directory. See [Test and go live](/GraFx-Experience/admin/single-sign-on/#5-test-and-go-live).

## What you set up

| You did | Learn more |
|---|---|
| Opened spaces with scope groups | [Spaces](/GraFx-Experience/admin/spaces/) |
| Filled groups from SSO claims | [Single Sign-On](/GraFx-Experience/admin/single-sign-on/) |
| Added scope groups by email domain | [Email domain mapping](/GraFx-Experience/admin/users-and-groups/#email-domain-mapping) |
| Limited folders and pages to some groups | [Visibility & access](/GraFx-Experience/admin/page-visibility/) |
| Combined four functions with one scope field | [Permission groups](/GraFx-Experience/admin/permission-groups/#example-setup) |
| Routed print orders to a partner | [Production channels](/GraFx-Experience/concepts/production-channels/) |
