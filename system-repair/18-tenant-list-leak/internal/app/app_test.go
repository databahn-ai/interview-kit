package app

import (
  "testing"
)

func TestListInvoicesTenantScoped(t *testing.T) {
  db := &DB{rows: []Invoice{
    {ID: "i-1", Tenant: "a"},
    {ID: "i-2", Tenant: "b"},
  }}
  got := db.ListInvoices("a")
  for _, inv := range got {
    if inv.Tenant != "a" {
      t.Fatalf("leak: %+v", inv)
    }
  }
  if len(got) != 1 { t.Fatalf("count: got %d want 1", len(got)) }
}
