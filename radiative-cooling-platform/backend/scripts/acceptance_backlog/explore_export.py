"""Exploration: export zip layout and batch detail keys."""
import io
import json
import zipfile

from common import R_BATCHES, client

c = client(300)
r = c.get(f"/api/v1/global-batches/{R_BATCHES['R0']}/export")
print("export", r.status_code, len(r.content))
z = zipfile.ZipFile(io.BytesIO(r.content))
for info in z.infolist():
    print(" ", info.filename, info.file_size)
readme = z.read("README.md").decode("utf-8") if "README.md" in z.namelist() else ""
print(readme[:1500])
for name in z.namelist():
    if name.endswith(".csv"):
        print("---", name)
        print(z.read(name).decode("utf-8")[:700])
d = c.get(f"/api/v1/global-batches/{R_BATCHES['R0']}").json()
print("detail keys", list(d.keys()))
print("request keys", list(d.get("request", {}).keys()))
