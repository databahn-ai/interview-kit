package cloud

import (
	"errors"
	"sync"
)

var ErrUnauthorized = errors.New("cloud: unauthorized")

type Client struct {
	mu      sync.Mutex
	created map[string]int
	Revoked bool
}

func New() *Client {
	return &Client{created: make(map[string]int)}
}

func (c *Client) CreateResource(assetID string) error {
	c.mu.Lock()
	defer c.mu.Unlock()
	if c.Revoked {
		return ErrUnauthorized
	}
	c.created[assetID]++
	return nil
}

func (c *Client) CreateCount(assetID string) int {
	c.mu.Lock()
	defer c.mu.Unlock()
	return c.created[assetID]
}