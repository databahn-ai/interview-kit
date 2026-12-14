package app

import (
  "testing"
)

func TestSearchIndexUpdatedWithSQL(t *testing.T) {
  sql := &SQL{}
  search := &Search{}
  Update(sql, search, "widget")
  _, idx := Titles(sql, search)
  if idx != "widget" {
    t.Fatalf("search title: got %q want widget", idx)
  }
}
