package app

type Authz struct {
  allowed map[string]bool
  cache map[string]bool
}

func NewAuthz() *Authz {
  return &Authz{allowed: map[string]bool{}, cache: map[string]bool{}}
}

func (a *Authz) Grant(user string) { a.allowed[user] = true }
func (a *Authz) Revoke(user string) { delete(a.allowed, user) } // bug: cache stale

func (a *Authz) CanAccess(user string) bool {
  if v, ok := a.cache[user]; ok { return v }
  v := a.allowed[user]
  a.cache[user] = v
  return v
}
