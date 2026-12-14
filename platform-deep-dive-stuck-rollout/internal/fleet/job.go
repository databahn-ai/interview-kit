package fleet

// Job is work assigned to an agent during rollout.
type Job struct {
	AssetID          string
	ConfigVersion    int
	CompatibleWithV2 bool // v2 agents may apply when true (rolling upgrade)
}