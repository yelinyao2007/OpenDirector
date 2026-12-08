export function acceptanceRecord({locale, scenario: name, projectId, jobId, assetId, path}) {
const scenario = {name}, job = {id: jobId, asset: {assetId}}, sent = {path};
return { locale, scenario: scenario.name, projectId, jobId: job.id, assetId: job.asset.assetId, path: sent.path };
}
