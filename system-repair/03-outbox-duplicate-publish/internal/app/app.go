package app

type Outbox struct {
  Pending []string
  Published []string
}

type Publisher struct {
  Deliveries []string
}

func (p *Publisher) Send(id string) { p.Deliveries = append(p.Deliveries, id) }

func Flush(o *Outbox, pub *Publisher) {
  for _, id := range o.Pending {
    pub.Send(id)
    o.Published = append(o.Published, id)
  }
  // bug: forget to clear pending → retry duplicates
}
