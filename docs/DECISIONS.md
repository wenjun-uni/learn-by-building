# Decision log
- D001: Choose Python standard-library HTTP server + SQLite + vanilla JavaScript instead of the initial Next.js/React/TypeScript proposal. Rationale: no package install, lower setup complexity for a local beginner MVP. Tradeoff: less modern component structure; revisit for production.
- D002: Demo first, clearly labeled generic templates. Live mode optional with one configurable compatible API. No credentials available for verification. No automatic retries for possibly billed calls; on restart running calls become uncertain.
- D003: Derive stage from approved artifacts. SQLite transaction/unique constraints enforce one running generation per project and replay by request ID. No claim of exactly-once external billing. Draft regeneration creates versions. Approved plans locked to avoid version drift; reopening deferred.
- D004: Local single-user only. Bind loopback, check Host and Origin, enforce JSON, render text safely. Not a public production service. No autonomous code execution. Progress is self-reported and evidence-required.
- D005: No separate microservices, account system, agent orchestration, billing, or remote deployment. User may choose these later.
- D006: Browser testing attempted but current Chromium policy blocked loopback navigation. Include test for local execution. No claim of actual browser verification.
