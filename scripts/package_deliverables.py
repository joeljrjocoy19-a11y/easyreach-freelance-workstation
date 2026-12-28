#!/usr/bin/env python3
"""Create a ZIP package with a manifest, README, and SHA-256 checksums."""
import argparse,hashlib,json,zipfile
from datetime import datetime,timezone
from pathlib import Path
def package(files,output,label):
    resolved=[]
    for item in files:
        p=Path(item).resolve()
        if not p.is_file(): raise FileNotFoundError(f"Deliverable not found: {item}")
        if p==output.resolve(): raise ValueError("ZIP output cannot include itself.")
        if p.name.lower() in {".env","id_rsa","id_ed25519"} or ".git" in p.parts: raise ValueError(f"Sensitive or repository metadata file rejected: {p.name}")
        resolved.append(p)
    if not resolved: raise ValueError("At least one deliverable file is required.")
    names=[p.name for p in resolved]
    if len(set(names))!=len(names): raise ValueError("Input files must have unique filenames to avoid ZIP collisions.")
    manifest={"package":label,"created_utc":datetime.now(timezone.utc).isoformat(),"files":[]}; readme=["# Delivery Package","","Package: "+label,"","Included files:"]
    for p in resolved:
        digest=hashlib.sha256(p.read_bytes()).hexdigest(); manifest["files"].append({"name":p.name,"size_bytes":p.stat().st_size,"sha256":digest})
        readme.append(f"- {p.name} ({p.stat().st_size} bytes)")
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED) as zf:
        for p in resolved: zf.write(p,arcname=p.name)
        zf.writestr("DELIVERY_README.md","\n".join(readme)+"\n"); zf.writestr("manifest.json",json.dumps(manifest,indent=2))
    return output
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("output",type=Path); ap.add_argument("files",nargs="+",type=Path); ap.add_argument("--label",default="Approved project deliverables"); args=ap.parse_args()
    try:
        p=package(args.files,args.output,args.label); print(f"Created {p} ({p.stat().st_size} bytes)")
    except Exception as exc: ap.exit(1,f"ERROR: {exc}\n")
if __name__=="__main__": main()
