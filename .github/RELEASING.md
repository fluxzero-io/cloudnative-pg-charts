# Fluxzero operator chart releases

The fork checks published operator releases every two hours. It combines the
latest operator with the newest compatible upstream chart. An unchanged pair
produces no release. The release PR regenerates the CRDs from the operator,
checks the images and waits for CI.

The chart has its own stable version, starting at 1.0.0. A new build or patch
increments the patch. A change to either upstream minor increments the minor.
A change to either upstream major increments the major. The original chart
version is recorded in the `fluxzero.io/upstream-chart-version` annotation.
`appVersion` remains the exact operator image tag.

Only this chart uses GitHub releases named `vX.Y.Z`. While the Pages index
updates, the package is downloadable as a prerelease. It becomes stable
after an exact Helm pull matches the published bytes. If publication fails,
rerun the publisher on the same commit to reuse the existing package.
Consumers select stable releases and decide when to deploy them.
