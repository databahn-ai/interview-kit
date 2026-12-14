# Reference solution (interviewers only)

## Fix 1 — duplicate cloud creates

Check applied state before cloud, or mark before cloud (same pattern as screening).

## Fix 2 — mixed fleet version gate

Replace strict equality with rollout-aware rule:

```go
func (a *Agent) canApply(job fleet.Job) bool {
	if job.ConfigVersion == a.CurrentVersion {
		return true
	}
	// v3 job staged as compatible while half the fleet is still on v2
	if job.CompatibleWithV2 && a.CurrentVersion == config.V2 && job.ConfigVersion == config.V3 {
		return true
	}
	return false
}

func (a *Agent) Apply(job fleet.Job) error {
	if !a.canApply(job) {
		return nil
	}
	if a.Applied.Has(job.AssetID) {
		return nil
	}

	a.Applied.Mark(job.AssetID)

	if err := a.Cloud.CreateResource(job.AssetID); err != nil {
		return err
	}

	if a.PostCloudFailuresLeft > 0 {
		a.PostCloudFailuresLeft--
		return fmt.Errorf("simulated crash after cloud create")
	}

	return nil
}
```

Verify: `go test ./...` and `go test ./... -race`