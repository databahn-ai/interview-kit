package app

type Flags struct {
  global string
  regional map[string]string
}

func (f *Flags) Price(region string) string {
  if f.global != "" {
    return f.global // bug: ignores regional when global set
  }
  return f.regional[region]
}
