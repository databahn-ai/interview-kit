package queue

import "sync"

type Job struct {
	ID      string
	Payload string
	attempt int
}

// Queue is an at-least-once in-memory queue with retry on handler error.
type Queue struct {
	mu      sync.Mutex
	pending []Job
}

func New() *Queue {
	return &Queue{}
}

func (q *Queue) Enqueue(id, payload string) {
	q.mu.Lock()
	defer q.mu.Unlock()
	q.pending = append(q.pending, Job{ID: id, Payload: payload})
}

// ProcessOne runs handler; on error re-enqueues the same job (retry).
func (q *Queue) ProcessOne(handler func(job Job) error) bool {
	q.mu.Lock()
	if len(q.pending) == 0 {
		q.mu.Unlock()
		return false
	}
	job := q.pending[0]
	q.pending = q.pending[1:]
	q.mu.Unlock()

	err := handler(job)
	if err != nil {
		q.mu.Lock()
		job.attempt++
		q.pending = append(q.pending, job)
		q.mu.Unlock()
	}
	return true
}

func (q *Queue) Drain(handler func(job Job) error) {
	for q.ProcessOne(handler) {
	}
}