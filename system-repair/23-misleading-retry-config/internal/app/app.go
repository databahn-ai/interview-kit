package app

type Retry struct{ waits []int }

func Run(r *Retry, attempts int) {
  wait := 0 // bug: never increases
  for i := 0; i < attempts; i++ {
    r.waits = append(r.waits, wait)
  }
}
