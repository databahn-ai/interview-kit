package app

import (
  "testing"
)

func TestKillSwitchBlocksWrites(t *testing.T) {
  sw := &Switch{on: true}
  api := &API{Switch: sw}
  if err := api.AdminWrite(); err == nil {
    t.Fatal("admin write should fail when kill switch on")
  }
}
