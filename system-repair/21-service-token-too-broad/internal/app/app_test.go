package app

import (
  "testing"
)

func TestWriteRequiresWriteScope(t *testing.T) {
  if err := WriteAPI(Token{Scope: "read"}); err == nil {
    t.Fatal("read scope must not write")
  }
}
