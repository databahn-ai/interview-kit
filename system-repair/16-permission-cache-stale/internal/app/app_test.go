package app

import (
  "testing"
)

func TestRevokeImmediateDeny(t *testing.T) {
  az := NewAuthz()
  az.Grant("u1")
  if !az.CanAccess("u1") { t.Fatal("expected allow") }
  az.Revoke("u1")
  if az.CanAccess("u1") {
    t.Fatal("expected deny after revoke")
  }
}
