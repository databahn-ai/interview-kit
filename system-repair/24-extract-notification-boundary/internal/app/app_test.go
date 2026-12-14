package app

import (
  "testing"
)

func TestNotificationStillSends(t *testing.T) {
  m := &Email{}
  p := NewPlatform(m)
  p.BillAndNotify("u", "receipt")
  if len(m.Sent) != 1 {
    t.Fatalf("sent: got %d want 1", len(m.Sent))
  }
}

func TestPlatformWiresNotifier(t *testing.T) {
  p := NewPlatform(&Email{})
  if p.notifier == nil {
    t.Fatal("Platform must use a wired Notifier abstraction")
  }
}
