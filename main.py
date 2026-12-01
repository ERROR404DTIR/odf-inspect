#!/usr/bin/env python3
"""Read-only inventory of OpenDocument ZIP packages."""
import argparse,json,sys,zipfile
from xml.etree import ElementTree as ET
def inspect(path):
 with zipfile.ZipFile(path) as z:
  names=z.namelist()
  bad=z.testzip()
  if bad:raise ValueError("ZIP CRC failure in "+bad)
  mime=z.read("mimetype").decode("ascii","replace").strip() if "mimetype" in names else None
  meta={};links=[];encrypted=False
  if "meta.xml" in names:
   root=ET.fromstring(z.read("meta.xml"))
   for n in root.iter():
    k=n.tag.rsplit("}",1)[-1]
    if k in ("title","creator","description","creation-date") and n.text:meta[k]=n.text.strip()
  if "content.xml" in names:
   root=ET.fromstring(z.read("content.xml"))
   for n in root.iter():
    for k,v in n.attrib.items():
     if k.rsplit("}",1)[-1]=="href" and v.startswith(("http://","https://","mailto:")):links.append(v)
  if "META-INF/manifest.xml" in names:
   root=ET.fromstring(z.read("META-INF/manifest.xml"))
   encrypted=any(n.tag.rsplit("}",1)[-1]=="encryption-data" for n in root.iter())
  return {"mimetype":mime,"files":len(names),"uncompressed_bytes":sum(x.file_size for x in z.infolist()),"metadata":meta,"external_links":sorted(set(links)),"embedded_items":[n for n in names if n.startswith(("Object","Pictures/","Media/"))],"encrypted_entries_present":encrypted,"members":names}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");p.add_argument("--json",action="store_true");a=p.parse_args()
 try:r=inspect(a.file)
 except (OSError,zipfile.BadZipFile,KeyError,ET.ParseError,ValueError) as e:print("odf-inspect:",e,file=sys.stderr);return 2
 if a.json:print(json.dumps(r,indent=2))
 else:
  print("MIME type:",r["mimetype"] or "unknown");print("Files:",r["files"]);print("Uncompressed bytes:",r["uncompressed_bytes"]);print("External links:",len(r["external_links"]));print("Embedded items:",len(r["embedded_items"]));print("Encryption markers:",int(r["encrypted_entries_present"]))
 return 0
if __name__=="__main__":raise SystemExit(main())
