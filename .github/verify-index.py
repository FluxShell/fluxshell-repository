import sys,pathlib,hashlib,gzip,email.parser
root=pathlib.Path(sys.argv[1]).resolve()
dist=root/"dists/stable"
sha=lambda p: hashlib.file_digest(p.open("rb"),"sha256").hexdigest()
for line in (dist/"Release").read_text().split("SHA256:\n",1)[1].splitlines():
    digest,size,name=line.split(); f=dist/name
    assert f.stat().st_size==int(size) and sha(f)==digest,name
idx=dist/"main/binary-aarch64/Packages"
assert gzip.decompress(idx.with_suffix(".gz").read_bytes())==idx.read_bytes()
rows=[email.parser.Parser().parsestr(b) for b in idx.read_text().strip().split("\n\n")]
assert rows
assert len({(r["Package"],r["Version"],r["Architecture"]) for r in rows})==len(rows)
assert {r["Filename"].removeprefix("./") for r in rows}=={str(f.relative_to(root)) for f in (root/"pool/aarch64").glob("*.deb")}
for row in rows:
    f=(root/row["Filename"]).resolve()
    assert f.is_relative_to(root/"pool/aarch64") and f.is_file()
    assert f.stat().st_size==int(row["Size"]) and sha(f)==row["SHA256"],f.name
print("SIGNED INDEX AND PACKAGES: PASS",len(rows))
