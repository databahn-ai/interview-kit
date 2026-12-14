package app

import (
  "testing"
)

func TestWebhookRejectsWrongSignature(t *testing.T) {
  secret := []byte("sek")
  body := []byte(`{"amount":100}`)
  sig := Sign(secret, body)
  parsed := map[string]any{"amount": 100.0}
  if Verify(secret, body, sig, parsed) {
    t.Fatal("re-marshaled body must not verify against raw-body signature")
  }
}
