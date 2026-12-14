package app

type Email struct{ Sent []string }

func (e *Email) Notify(user, msg string) {
  e.Sent = append(e.Sent, user+":"+msg)
}

type Notifier interface {
  Notify(user, msg string)
}

type Platform struct {
  mail     *Email
  notifier Notifier // candidate must wire this in NewPlatform and use it
}

func NewPlatform(mail *Email) *Platform { return &Platform{mail: mail} }

func (p *Platform) BillAndNotify(user, msg string) {
  // bug: bypasses notifier interface
  p.mail.Sent = append(p.mail.Sent, user+":"+msg)
}
