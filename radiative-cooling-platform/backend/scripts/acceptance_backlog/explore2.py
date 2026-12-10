"""Exploration 2: export READMEs, estimate response, stored assisted-search strategies, screening request."""
import io
import json
import zipfile

from common import M5_BASE, R_BATCHES, client

c = client(300)

def listing(path, **params):
    items, offset = [], 0
    while True:
        page = c.get(path, params={"limit": 100, "offset": offset, **params}).json()
        items += page["items"]
        offset += len(page["items"])
        if not page["items"] or offset >= page.get("total", offset):
            return items

opts = listing("/api/v1/optimizations")
print("optimizations", len(opts), list(opts[0].keys()))
by_name = {}
for o in opts:
    by_name.setdefault(o["name"].split(" [")[0], []).append(o)
s12 = [o for o in opts if o["name"].startswith("S12-L2")]
y2a = [o for o in opts if o["name"].startswith("S21-Y2-GZ-Aug") and "assisted" in o["name"]]
print("S12-L2 jobs:", [(o["id"][:8], o["name"], o["status"]) for o in s12][:4])
print("Y2 assisted jobs:", [(o["id"][:8], o["name"]) for o in y2a][:3])

if s12:
    jid = s12[0]["id"]
    z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/v1/optimizations/{jid}/export").content))
    print("S12 export files:", [i.filename for i in z.infolist()])
    readme = [n for n in z.namelist() if n.lower().startswith("readme")][0]
    print(z.read(readme).decode("utf-8")[:1800])
    d = c.get(f"/api/v1/optimizations/{jid}").json()
    res = d["result"]
    print("detail result keys:", list(res.keys()))
    print("best:", json.dumps(res["best"])[:400])
    print("warnings:", json.dumps(res.get("warnings"))[:600])

if y2a:
    jid = y2a[0]["id"]
    z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/v1/optimizations/{jid}/export").content))
    readme = [n for n in z.namelist() if n.lower().startswith("readme")][0]
    text = z.read(readme).decode("utf-8")
    i = text.find("Search")
    print("Y2 assisted README Search section:\n", text[i - 20:i + 900])
    d = c.get(f"/api/v1/optimizations/{jid}").json()
    print("search:", json.dumps(d["result"].get("search"))[:900])

print("robustness exports")
studies = c.get("/api/v1/robustness-studies", params={"limit": 20}).json()["items"]
print([(s["id"][:8], s["name"]) for s in studies])
sid = studies[-1]["id"]
z = zipfile.ZipFile(io.BytesIO(c.get(f"/api/v1/robustness-studies/{sid}/export").content))
print("files:", [i.filename for i in z.infolist()])
readme = [n for n in z.namelist() if n.lower().startswith("readme")][0]
print(z.read(readme).decode("utf-8")[:1500])

print("estimate sample")
base = json.load(open("../../docs/acceptance/stage-21/Y2-base.json", encoding="utf-8"))
ctx = c.get(f"/api/v1/surrogate/models/{M5_BASE}/context").json()
print("context keys", list(ctx.keys()))
