"""Offline XML validation; never execute a JMeter sampler."""
from pathlib import Path
import xml.etree.ElementTree as ET

plans = sorted(Path(".").rglob("*.jmx"))
if not plans:
    raise SystemExit("No JMeter plans found")
for plan in plans:
    root = ET.parse(plan).getroot()
    if root.tag != "jmeterTestPlan":
        raise SystemExit(f"Invalid JMeter root: {plan}")
    external = sum(
        bool(node.text and node.text.strip() not in {"localhost", "127.0.0.1", "::1"})
        for node in root.findall(".//stringProp[@name='HTTPSampler.domain']")
    )
    print(f"{plan}: valid XML; {external} non-loopback sampler declarations; no load executed")
