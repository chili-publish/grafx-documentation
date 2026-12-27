---
title: "Service disruption: GraFx Platform"
hide:
  - navigation
  - toc
---

<!--
  Unlisted incident page. For each update:
  1. Change the status and "Last updated" time in the box below.
  2. Add the new entry at the TOP of the timeline. Don't rewrite old entries.
  Statuses: Investigating, Identified, Monitoring, Resolved.
-->

# Service disruption: GraFx Platform

!!! success "Status: Services restored, some functionality limited"

    **Last updated: 27 December 2026 at 23:30 CET**

**All systems have been restored and are back online.** Some functionality is still limited. See the [known limitations](/landing/service-restoration-guide/#known-limitations). Additional security monitoring is in place.

!!! tip "Service restoration guide: steps, known limitations, and FAQ"

    Follow the steps in the guide before you resume normal operations. The guide also answers frequently asked questions and describes known limitations. For example, [the SOAP API for GraFx Publisher is not available](/landing/service-restoration-guide/publisher/#move-from-soap-to-rest).

    **[Open the service restoration guide](/landing/service-restoration-guide/)**

## Recommended actions

- **Now:** If you use the same credentials on other systems, change them there.
- **Now:** Watch for suspicious login attempts and phishing messages, including messages that claim to come from CHILI publish.
- **Now:** Involve your security and privacy teams in reviewing these actions.
- **Before you resume normal operations:** Existing API keys and integrations may not work unchanged. Replace API keys, reset credentials, and reconnect integrations. We will provide environment-specific instructions where needed.

**Need help?** Contact us through the [Support Portal](https://mysupport.chili-publish.com/). You can also email [support@chili-publish.com](mailto:support@chili-publish.com).

## Recovery plan

We are working with external cybersecurity specialists and coordinating with the relevant authorities. The recovery plan has four stages:

1. ✅ **Initial containment:** Services were taken offline and logs were isolated.
2. ✅ **Remediation and secrets rotation:** We have revoked the unauthorized access we identified, applied security fixes, strengthened access controls, and rotated platform API keys and credentials across our environments.
3. ✅ **Independent security validation:** External experts and our internal teams have completed the security validation required before services are restored.
4. ✅ **Phased restoration:** All systems are back online. Additional security monitoring is in place and will remain after the restoration period.

Some functionality is still limited. Work continues to restore full functionality and resolve the [known limitations](/landing/service-restoration-guide/#known-limitations).

**What happens next:** More detailed written security information, informed by independent security validation, will be available through our customer teams for customers who need it. We will update this page when limitations are resolved or new information is available. If the investigation identifies new information relevant to your organization, we will contact you directly.

## What happened

On 22 December 2026, we identified unauthorized access to multiple parts of the GraFx Platform. As a precaution, we took services offline while we investigated. The following were affected:

- GraFx Platform
- GraFx Studio
- GraFx Media
- GraFx Experience
- GraFx Publisher
- Kadanza DAM instances
- Support Portal

## Timeline

All times are in CET, latest first. This page refreshes automatically.

- **27 December, 23:30:** Security updates have been applied, and all systems, including the Support Portal, have been restored and are back online. Some functionality is still limited. See the [known limitations](/landing/service-restoration-guide/#known-limitations). Our teams continue to restore full functionality, with additional security monitoring in place. Follow the [service restoration guide](/landing/service-restoration-guide/) before you resume normal operations.
- **27 December, 21:15:** The independent security validation is complete, and we are progressively bringing customer environments back online. Not all environments or functionality will be available at the same time, and some features may be limited at first. We will share restoration progress on this page first, and provide environment-specific instructions where needed. Follow the [service restoration guide](/landing/service-restoration-guide/) before you resume normal operations. We have added to the recommended actions above.
- **27 December, 17:30:** We are in the final step of the independent security validation. Once it is successfully completed, we will start bringing customer environments back online in phases. Not all environments or functionality will be available at the same time, and some features may be limited at first. We will keep you informed as services return and provide environment-specific instructions where needed. The recommended actions have not changed.
- **26 December, 22:30:** Services remain offline, and no environments have been restored so far. Our teams are working hard to complete the remaining security work, and independent security testing continues. We will only bring services back online when it is safe to do so. The recommended actions have not changed.
- **26 December, 16:15:** We have emailed customers an update on our recovery. Services remain offline. We aim to restore as much as we safely can towards the end of the weekend, and some environments may only become available after the weekend. The written security update will follow once we have the results of the independent security testing. The recommended actions have not changed.
- **26 December, 12:00:** Services remain offline. Our teams continue to work on the recovery plan above, and independent security validation is underway. We will begin phased restoration once validation is successfully completed. The recommended actions have not changed.
- **26 December, 00:20:** There is no change to service availability since our last update. Services remain offline, and work on the recovery plan above continues. Phased restoration will begin only once security validation is successfully completed. We will post here as soon as we have confirmed news. The recommended actions have not changed.
- **25 December, 16:32:** We have emailed customers an update on our recovery. Services remain offline, and we are still targeting Saturday, 26 December to begin phased restoration, subject to security validation. Some functionality may be limited at first. We aim to provide a written security update, including the independent third-party assessment, on 26 December. We will contact customers separately with instructions for their environments.
- **25 December, 05:08:** Services remain offline. Our teams are continuing to work on the recovery plan above through the holidays. The timeline has not changed at this time: we still expect to begin phased restoration on Saturday, 26 December, subject to security validation. We will continue to update this page less often during this time, and will post as soon as there is significant news. The recommended actions have not changed.
- **24 December, 15:00:** Services remain offline. Our teams continue to work on the recovery plan above, and we still aim to begin phased restoration on Saturday, 26 December, subject to security validation. This work continues today and tomorrow, and we do not expect to have significant news to share during most of that time. We will therefore update this page less often, and will post as soon as there is news. The recommended actions have not changed.
- **24 December, 13:00:** There are no material updates since our last message. Services remain offline, and work on the recovery plan above continues. The recommended actions have not changed. Expect the next update at 15:00 CET.
- **24 December, 11:00:** Services remain offline, and work on the recovery plan above continues. The recommended actions have not changed. Expect the next update at 13:00 CET.
- **24 December, 09:00:** Services remain offline. Remediation is underway, and the recovery plan above has not changed. We still expect to begin phased restoration on Saturday, 26 December, subject to security validation. The recommended actions have not changed. Expect the next update at 11:00 CET.
- **24 December, 01:00:** Services remain offline. We have updated this page with our four-stage recovery plan and the expected start of phased restoration on Saturday, 26 December (subject to security validation). The recommended actions have not changed. Expect the next update at 09:00 CET.
- **23 December, 21:30:** We have informed our customers by email, with more details in their email. Services remain offline, and we do not have a restoration time to share yet. The next update will follow when more information is available.
- **23 December, 16:15:** Services remain offline. The investigation and the work to restore services safely are still ongoing. We do not have a restoration time to share yet. The recommended actions above have not changed. Our teams are preparing more detailed communication by email. All customers and partners will receive an email, whatever the level of impact on their environment. We will therefore update this page less often. The next update will follow when more information is available.
- **23 December, 14:00:** There is no change to service availability since our last update. Services remain offline, and the investigation and restoration work continue. We do not have a restoration time to share yet. Expect the next update at 16:00 CET.
- **23 December, 12:00:** Services remain offline. Our teams continue the investigation and the preparations for restoring services safely. We do not have a restoration time to share yet. The recommended actions above have been clarified. Expect the next update at 14:00 CET.
- **23 December, 10:25:** Services remain offline. Our teams are preparing the steps that need to happen when systems are restored. We do not have a restoration time to share yet. Expect the next update at 12:00 CET.
- **23 December, 09:37:** Impacted services scope updated to include GraFx Studio and the Support Portal.
- **23 December, 08:23:** Teams worked through the night, and are gathering further evidence of the incident. Services remain offline. We cannot give a restoration time yet. We will restore them only when it is safe to do so. The teams are looking into the plan to reinstate the services. Expect next update at 10:00 CET
- **23 December, 07:34:** There is no change to service availability since our last update. Services remain offline, and the investigation and restoration work continue. Please continue to follow the recommended actions above.
- **23 December, 05:25:** Services remain offline. The investigation and the work to restore services safely are still ongoing. We do not have a restoration time to share yet. The recommended actions above have not changed.
- **23 December, 03:00:** Services remain offline while restoration work continues. We do not have a restoration time to share yet. The recommended actions above have not changed.
- **23 December, 01:00:** Our teams are continuing to work through the night on the investigation and on restoring services safely. We will share further updates on this page as we have them.
- **22 December, 23:55:** We are still assessing in detail which services and environments are affected. Work on security fixes continues. In a few hours, we expect to have a clearer view of the situation and of when we can restore services.
- **22 December, 20:31:** Further investigation has determined that unauthorized access was not limited to Publisher, other services under the GraFx Platform were also accessed.
- **22 December, 19:46:** Impacted services scope increased to include Kadanza DAM instances
- **22 December, 19:10:** Investigation is ongoing. Root causes of unauthorized access, and appropriate resolution steps, have been identified and implementation is in progress.
- **22 December, 17:22:** Services around GraFx Platform and GraFx Studio taken offline.
- **22 December, 17:00:** Some services taken offline for further investigation.

<script>
  setTimeout(function () { window.location.reload(); }, 60000);
</script>
