# Network Security Measures (Template)

Describe **what**, **how to implement**, and **risk reduced** for each:

## 1) Segmentation / Zero Trust
- **What:** Enforce least-privilege network access between tiers.
- **How:** VPCs/subnets, security groups/NSGs, deny-by-default ACLs, micro-segmentation.
- **Risk Reduced:** Limits lateral movement and data exfiltration.

## 2) WAF + IDS/IPS
- **What:** Block/detect exploit attempts and anomalous traffic.
- **How:** Managed WAF rulesets; tune signatures; integrate with SIEM for triage.
- **Risk Reduced:** Stops commodity attacks and provides visibility.

## 3) Egress Filtering
- **What:** Restrict outbound to approved destinations/ports.
- **How:** Firewall/NACL rules; DNS policies; proxy allow-lists.
- **Risk Reduced:** Disrupts command-and-control and data exfiltration.

_Optional additions_: NAC, TLS everywhere, honeypots, network DLP.
