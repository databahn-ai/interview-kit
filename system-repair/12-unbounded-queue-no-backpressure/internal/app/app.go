package app

type Queue struct {
  cap int
  items []string
}

func (q *Queue) Enqueue(item string) error {
  q.items = append(q.items, item) // bug: ignores cap
  return nil
}
