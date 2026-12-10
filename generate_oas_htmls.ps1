# Use when an `*.openapi.yaml` file has been updated. Script will generate the
# accompanying `*.openapi.html` file.

$schemas = @(
    '.\demo\schema.openapi.yaml'
    '.\exercises\01-align-both-ways\schema.openapi.yaml'
    '.\exercises\02-green-not-correct\schema.openapi.yaml'
)

foreach ($schema in $schemas) {
    npx openapi-generate-html `
        -i $schema `
        -o ($schema -replace '\.yaml$', '.html') `
        --ui=swagger --theme=dark
}
