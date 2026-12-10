# Security policy engineering

PAN-OS evaluates security rules in order; the first matching rule determines the action. Specific business flows should precede broader rules. The default intrazone behavior differs from interzone behavior, so explicit rules are needed where same-zone isolation is required. The matrix is a design input, not a native PAN-OS import file.

The users network may reach an internal HTTPS application and an approved DNS resolver. Administrative SSH is limited to management sources. Public access terminates at the DMZ web service, not internal servers. Other interzone traffic is denied and logged. DNS over TCP is required for some responses and must be considered alongside UDP.

Validate both allowed and denied flows. A denial test must establish that routing and service availability are otherwise correct; a timeout alone does not prove policy enforcement. Correlate with the matching firewall rule and session logs.
