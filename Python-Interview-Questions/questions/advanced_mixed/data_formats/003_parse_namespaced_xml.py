"""Question: How can Python find elements in XML when their tags include an XML namespace?

Solution: The example below shows one safe, practical approach.

Explanation: Register a short prefix for the namespace URI in a namespace dictionary, then use that prefix in ElementTree’s search path. The prefix is a local alias; the full URI is what identifies the namespace.

Why useful: XML feeds often use namespaces, and ignoring them can make valid elements appear to be missing.
"""

import xml.etree.ElementTree as ET

def read_titles(xml_text):
    root = ET.fromstring(xml_text)
    namespace = {"book": "https://example.test/book"}
    return [node.text for node in root.findall("book:item/book:title", namespace)]

sample = '<root xmlns="https://example.test/book"><item><title>Python</title></item></root>'
print(read_titles(sample))
