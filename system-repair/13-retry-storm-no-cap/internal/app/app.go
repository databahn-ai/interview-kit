    package app

import "errors"

    type Downstream struct{ fail bool }

    func (d *Downstream) Call() error {
      if d.fail { return errDown }
      return nil
    }

    var errDown = errors.New("down")

    func CallWithRetry(d *Downstream) error {
      for { // bug: no cap
        if err := d.Call(); err == nil { return nil }
      }
    }
