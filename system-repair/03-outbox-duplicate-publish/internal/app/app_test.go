package app

import (
  "testing"
)

func TestOutboxPublishesOnce(t *testing.T) {
  o := &Outbox{Pending: []string{"evt-1"}}
  pub := &Publisher{}
  Flush(o, pub)
  Flush(o, pub) // retry flush after partial crash shouldn't double-send
  if len(pub.Deliveries) != 1 {
    t.Fatalf("deliveries: got %d want 1", len(pub.Deliveries))
  }
}
