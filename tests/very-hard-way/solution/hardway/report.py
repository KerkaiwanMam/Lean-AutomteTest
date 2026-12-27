"""Lesson 10 — JUnit XML, the report format CI servers read."""
import xml.etree.ElementTree as ET


def write_junit(results, path, suite_name="hardway", elapsed=0.0):
    suite = ET.Element("testsuite", {
        "name": suite_name,
        "tests": str(len(results)),
        "failures": str(sum(r["outcome"] == "failed" for r in results)),
        "errors": str(sum(r["outcome"] == "error" for r in results)),
        "time": f"{elapsed:.3f}",
    })
    for r in results:
        file_part, _, name = r["id"].partition("::")
        case = ET.SubElement(suite, "testcase", {
            "classname": file_part.removesuffix(".py"),
            "name": name or file_part,
            "time": f"{r['time']:.3f}",
        })
        if r["outcome"] == "failed":
            ET.SubElement(case, "failure", {"message": r["message"]}).text = r["message"]
        elif r["outcome"] == "error":
            ET.SubElement(case, "error", {"message": r["message"]}).text = r["message"]
    ET.ElementTree(suite).write(path, encoding="utf-8", xml_declaration=True)
