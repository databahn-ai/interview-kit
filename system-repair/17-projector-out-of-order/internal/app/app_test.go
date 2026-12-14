package app

import (
  "testing"
)

func TestProjectorIgnoresStaleVersion(t *testing.T) {
  v := &View{}
  Apply(v, 2, "new")
  Apply(v, 1, "old")
  if v.Name != "new" {
    t.Fatalf("name: got %q want new", v.Name)
  }
}
