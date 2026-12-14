package app

type View struct{ Name string; Ver int }

func Apply(v *View, ver int, name string) {
  v.Name = name // bug: no version guard
  v.Ver = ver
}
