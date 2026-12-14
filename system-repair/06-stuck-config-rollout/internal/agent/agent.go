package agent

import (
	"fmt"

	"github.com/databahn/interview/stuck-rollout/internal/cloud"
	"github.com/databahn/interview/stuck-rollout/internal/fleet"
	"github.com/databahn/interview/stuck-rollout/internal/store"
)

type Agent struct {
	ID             int
	CurrentVersion int
	Cloud          *cloud.Client
	Applied        *store.Applied
	// PostCloudFailuresLeft simulates crash after successful Create (tests).
	PostCloudFailuresLeft int
}

func (a *Agent) Apply(job fleet.Job) error {
	// Rollout guard (too strict during mixed fleet — see incident).
	if job.ConfigVersion != a.CurrentVersion {
		return nil
	}
	if !job.CompatibleWithV2 && a.CurrentVersion < job.ConfigVersion {
		return nil
	}

	if err := a.Cloud.CreateResource(job.AssetID); err != nil {
		return err
	}

	if a.PostCloudFailuresLeft > 0 {
		a.PostCloudFailuresLeft--
		return fmt.Errorf("simulated crash after cloud create")
	}

	a.Applied.Mark(job.AssetID)
	return nil
}