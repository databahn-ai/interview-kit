package app

type Request struct{ ID string }
type Client struct{ LastID string }

func (c *Client) Call(req Request) {
  c.LastID = "" // bug: drops req.ID
}
