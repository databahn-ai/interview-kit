package app

type Offset struct{ n int }
type Handler struct{ seen map[string]int }

func NewHandler() *Handler { return &Handler{seen: map[string]int{}} }

func (h *Handler) Apply(id string) { h.seen[id]++ }

func Process(off *Offset, h *Handler, id string) {
  off.n++ // bug: commit before apply
  h.Apply(id)
}
