package agent_test

import (
	"testing"

	"github.com/databahn/interview/stuck-rollout/internal/agent"
	"github.com/databahn/interview/stuck-rollout/internal/cloud"
	"github.com/databahn/interview/stuck-rollout/internal/config"
	"github.com/databahn/interview/stuck-rollout/internal/fleet"
	"github.com/databahn/interview/stuck-rollout/internal/store"
)

func TestMixedFleet_NoDuplicateApply(t *testing.T) {
	c := cloud.New()
	applied := store.NewApplied()
	a := &agent.Agent{
		ID:             3,
		CurrentVersion: config.V3,
		Cloud:          c,
		Applied:        applied,
		PostCloudFailuresLeft: 1,
	}

	job := fleet.Job{AssetID: "aa-11", ConfigVersion: config.V3, CompatibleWithV2: true}

	if err := a.Apply(job); err == nil {
		t.Fatal("expected first apply to fail after cloud create")
	}
	if err := a.Apply(job); err != nil {
		t.Fatalf("retry apply: %v", err)
	}

	if got := c.CreateCount("aa-11"); got != 1 {
		t.Fatalf("duplicate CreateResource: got %d want 1", got)
	}
}

func TestMixedFleet_v2AgentEventuallyAppliesWhenCompatible(t *testing.T) {
	c := cloud.New()
	applied := store.NewApplied()
	a := &agent.Agent{
		ID:             7,
		CurrentVersion: config.V2,
		Cloud:          c,
		Applied:        applied,
	}

	job := fleet.Job{
		AssetID:          "bb-22",
		ConfigVersion:    config.V3,
		CompatibleWithV2: true,
	}

	if err := a.Apply(job); err != nil {
		t.Fatalf("apply: %v", err)
	}
	if !applied.Has("bb-22") {
		t.Fatal("v2 agent should apply v2-compatible v3 job during rollout")
	}
	if c.CreateCount("bb-22") != 1 {
		t.Fatal("expected exactly one cloud create")
	}
}