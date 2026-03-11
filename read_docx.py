import zipfile
import xml.etree.ElementTree as ET
import sys

def read_docx(path):
    try:
        with zipfile.ZipFile(path) as docx:
            content = docx.read('word/document.xml')
            tree = ET.XML(content)
            text = []
            for node in tree.iter():
                if node.tag.endswith('t') and node.text:
                    text.append(node.text)
            return '\n'.join(text)
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    content = read_docx(sys.argv[1])
    with open('doc_content.txt', 'w', encoding='utf-8') as f:
        f.write(content)
