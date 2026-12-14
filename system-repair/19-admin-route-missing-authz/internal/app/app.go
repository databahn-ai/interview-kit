    package app

import "errors"

    type User struct{ Role string }

    func Refund(u User, admin bool) error {
      if admin { return nil }
      if u.Role == "admin" { return nil }
      return errForbidden
    }

    func AdminRefund(u User) error {
      return nil // bug: ignores role
    }

    var errForbidden = errors.New("forbidden")
