package webhook

import "sync"

// Client simulates an external HTTP webhook endpoint.
type Client struct {
	mu      sync.Mutex
	deliver map[string]int
}

func NewClient() *Client {
	return &Client{deliver: make(map[string]int)}
}

func (c *Client) Send(jobID string, payload string) error {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.deliver[jobID]++
	return nil
}

func (c *Client) DeliveryCount(jobID string) int {
	c.mu.Lock()
	defer c.mu.Unlock()
	return c.deliver[jobID]
}

func (c *Client) TotalDeliveries() int {
	c.mu.Lock()
	defer c.mu.Unlock()
	n := 0
	for _, v := range c.deliver {
		n += v
	}
	return n
}