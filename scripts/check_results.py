import sys
import xml.etree.ElementTree as ET

root = ET.parse("tb/results.xml").getroot()
cases = root.findall(".//testcase")
bad = root.findall(".//failure") + root.findall(".//error")
print(f"{len(cases)} tests, {len(bad)} failures")
sys.exit(1 if bad or not cases else 0)