    package app

import "errors"

    type Token struct{ Scope string }

    func ReadAPI(t Token) error {
      if t.Scope == "read" || t.Scope == "write" { return nil }
      return errDenied
    }

    func WriteAPI(t Token) error {
      return ReadAPI(t) // bug: write allowed for read scope
    }

    var errDenied = errors.New("denied")
