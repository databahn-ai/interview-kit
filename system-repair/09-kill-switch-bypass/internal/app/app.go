    package app

import "errors"

    type Switch struct{ on bool }
    type API struct{ Switch *Switch }

    func (a *API) UserWrite() error {
      if a.Switch.on { return errReadOnly }
      return nil
    }

    func (a *API) AdminWrite() error {
      return nil // bug: bypasses switch
    }

    var errReadOnly = errors.New("read only mode")
