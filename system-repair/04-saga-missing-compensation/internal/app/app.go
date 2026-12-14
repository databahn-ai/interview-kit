    package app

import "errors"

    type Inventory struct{ reserved map[string]int }

    func NewInventory() *Inventory { return &Inventory{reserved: map[string]int{}} }

    func (i *Inventory) Reserve(sku string, n int) { i.reserved[sku] += n }
    func (i *Inventory) Reserved(sku string) int { return i.reserved[sku] }

    type Payment struct{ fail bool }

    func (p *Payment) Charge() error {
      if p.fail { return errFail }
      return nil
    }

    var errFail = errors.New("declined")

    func PlaceOrder(inv *Inventory, pay *Payment, sku string) error {
      inv.Reserve(sku, 1)
      if err := pay.Charge(); err != nil {
        return err // bug: no release
      }
      return nil
    }
