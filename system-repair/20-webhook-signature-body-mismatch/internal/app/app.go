package app

import (
  "crypto/hmac"
  "crypto/sha256"
  "encoding/hex"
  "encoding/json"
)

func Sign(secret []byte, body []byte) string {
  mac := hmac.New(sha256.New, secret)
  mac.Write(body)
  return hex.EncodeToString(mac.Sum(nil))
}

func Verify(secret []byte, body []byte, sig string, parsed map[string]any) bool {
  b, _ := json.Marshal(parsed) // bug: not raw body
  want := Sign(secret, b)
  return hmac.Equal([]byte(sig), []byte(want))
}
