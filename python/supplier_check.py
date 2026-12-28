#!/usr/bin/env python3
"""Supplier check with the Lansary API: find a UK company, see what is held (free), then run a
Supplier Status Check (1 credit, US$0.002). Standard library only.

    export LANSARY_API_KEY=lsk_live_...        # or pass --email to create a free key (100 credits a month)
    python3 supplier_check.py "Siemens Mobility"
    python3 supplier_check.py 00016033 --dossier   # also buy the full dossier (10 credits, US$0.02)
"""
import argparse, json, os, sys, urllib.error, urllib.parse, urllib.request

API = "https://mcp.lansary.com/agent/v1"


def call(method, path, key=None, body=None):
    headers = {"Accept": "application/json", "User-Agent": "lansary-agent-examples/1.0"}
    if key:
        headers["Authorization"] = "Bearer " + key
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode()
    req = urllib.request.Request(API + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("company", help="Company name or UK company number")
    ap.add_argument("--email", help="Create a free API key for this email if LANSARY_API_KEY is not set")
    ap.add_argument("--dossier", action="store_true", help="Also buy the full company dossier (10 credits)")
    args = ap.parse_args()

    key = os.environ.get("LANSARY_API_KEY", "")
    if not key and args.email:
        status, body = call("POST", "/keys", body={"email": args.email, "label": "agent-examples"})
        if status != 201:
            sys.exit("Could not create a key: " + str(body.get("error")))
        key = body["api_key"]
        print("Created API key (store it now, it is shown once):", key)
        print("Balance:", body["balance_credits"], "credits. Top up by card from US$5:", body["top_up"]["url"])
    if not key:
        sys.exit("Set LANSARY_API_KEY, or pass --email you@company.com to create a free key.")

    # 1. Free: find the company and pick the registered UK entity.
    status, found = call("GET", "/search?" + urllib.parse.urlencode({"q": args.company, "limit": 5}))
    if status != 200:
        sys.exit("Search failed: " + json.dumps(found)[:300])
    uk = [r for r in found.get("results", []) if r.get("company_number")]
    if not uk:
        sys.exit("No UK registered company matched. Candidates: " + ", ".join(r.get("company_name", "?") for r in found.get("results", [])))
    co = uk[0]
    print(f"\n{co['company_name']} (company number {co['company_number']})")

    # 2. Free: what Lansary holds on this company, and what each paid call would return.
    status, held = call("GET", f"/company/ref/{co['reference_token']}/availability")
    preview = (held.get("unlock_preview") or {}).get("message")
    if preview:
        print("\n" + preview)

    # 3. Paid, 1 credit: Supplier Status Check (filing position, sanctions and debarment, conduct flags, recent awards).
    status, check = call("GET", "/assurance/status-check?" + urllib.parse.urlencode({"company_number": co["company_number"]}), key)
    if status != 200:
        sys.exit(f"Status check not completed ({status}): " + str(check.get("message") or check.get("error")))
    print("\nSupplier Status Check:")
    print(json.dumps({k: v for k, v in check.items() if k not in ("credit_charge", "links", "meta")}, indent=2)[:3000])
    charge = check.get("credit_charge") or {}
    print(f"\nCharged {charge.get('credits_charged')} credit(s); balance {charge.get('balance_after')} credits.")

    # 4. Optional, 10 credits: the full source-linked dossier.
    if args.dossier:
        status, dossier = call("GET", f"/company/ref/{co['reference_token']}/dossier", key)
        if status != 200:
            sys.exit(f"Dossier not completed ({status}): " + str(dossier.get("message") or dossier.get("error")))
        with open(f"dossier-{co['company_number']}.json", "w") as f:
            json.dump(dossier, f, indent=2)
        charge = dossier.get("credit_charge") or {}
        print(f"Dossier saved to dossier-{co['company_number']}.json; charged {charge.get('credits_charged')} credits, balance {charge.get('balance_after')}.")


if __name__ == "__main__":
    main()
