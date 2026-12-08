import glob
import sys
import xml.etree.ElementTree as ET

files = sorted(glob.glob("tb/results_*.xml"))
cases = bad = 0
for f in files:
    root = ET.parse(f).getroot()
    cases += len(root.findall(".//testcase"))
    bad += len(root.findall(".//failure")) + len(root.findall(".//error"))
print(f"{len(files)} modules, {cases} tests, {bad} failures")
sys.exit(1 if bad or not cases else 0)