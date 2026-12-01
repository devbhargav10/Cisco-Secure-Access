# Identity, authorisation and posture

Keep four questions separate:
1. Authentication — who are you?
2. Provisioning — which users, groups and attributes are synchronised?
3. Authorisation — which resource/action is this identity allowed to use?
4. Device posture — does the endpoint meet required security conditions?

A successful login is not blanket permission. An HR user should reach the HR portal only when the correct group context and private-resource policy permit it. Review overlapping group membership, stale sync, incorrect mapping and broad rules.

Posture examples include OS version/patch level, disk encryption, host firewall, endpoint protection, MDM compliance and root/jailbreak state where supported. Verify exact platform signals before deployment.