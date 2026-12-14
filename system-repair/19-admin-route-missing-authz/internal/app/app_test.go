package app

import (
  "testing"
)

func TestAdminRefundForbiddenForUser(t *testing.T) {
  u := User{Role: "user"}
  if err := AdminRefund(u); err == nil {
    t.Fatal("expected forbidden")
  }
}
