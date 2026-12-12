// Supplier check with the Lansary API (Node 18+, no dependencies).
//   LANSARY_API_KEY=lsk_live_... node supplier-check.mjs "Siemens Mobility"
// No key yet? Create one free (100 credits a month):
//   curl -X POST https://mcp.lansary.com/agent/v1/keys -H 'content-type: application/json' -d '{"email":"you@company.com"}'
const API = 'https://mcp.lansary.com/agent/v1';
const key = process.env.LANSARY_API_KEY;
const company = process.argv[2];
if (!company) { console.error('Usage: node supplier-check.mjs "<company name or UK company number>"'); process.exit(1); }
if (!key) { console.error('Set LANSARY_API_KEY first (free key: POST ' + API + '/keys with {"email":"..."}).'); process.exit(1); }

const get = async (path, auth) => {
  const r = await fetch(API + path, { headers: { Accept: 'application/json', ...(auth ? { Authorization: 'Bearer ' + key } : {}) } });
  return { status: r.status, body: await r.json() };
};

const found = await get('/search?' + new URLSearchParams({ q: company, limit: '5' }));
const co = (found.body.results ?? []).find((r) => r.company_number);
if (!co) { console.error('No UK registered company matched.'); process.exit(1); }
console.log(`${co.company_name} (company number ${co.company_number})`);

const held = await get(`/company/ref/${co.reference_token}/availability`);
if (held.body.unlock_preview) console.log('\n' + held.body.unlock_preview.message);

const check = await get('/assurance/status-check?' + new URLSearchParams({ company_number: co.company_number }), true);
if (check.status !== 200) { console.error('Status check not completed:', check.body.message ?? check.body.error); process.exit(1); }
const { credit_charge: charge, links, meta, ...result } = check.body;
console.log('\nSupplier Status Check:\n' + JSON.stringify(result, null, 2).slice(0, 3000));
console.log(`\nCharged ${charge?.credits_charged} credit(s); balance ${charge?.balance_after} credits.`);
