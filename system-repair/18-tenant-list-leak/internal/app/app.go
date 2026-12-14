package app

type Invoice struct{ ID, Tenant string }

type DB struct{ rows []Invoice }

func (d *DB) ListInvoices(tenant string) []Invoice {
  out := []Invoice{}
  for _, r := range d.rows {
    out = append(out, r) // bug: no tenant filter
  }
  return out
}
