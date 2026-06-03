# Render .puml under SRS (and optional paths) to .png using local PlantUML + JDK in .tools/
# First run downloads JDK 17 and plantuml.jar (~100MB) into .tools/

param(
    [string[]]$Roots = @("SRS")
)

$RepoRoot = Split-Path -Parent $PSScriptRoot
$Tools = Join-Path $RepoRoot ".tools"
$Java = Join-Path $Tools "jdk\bin\java.exe"
$Jar = Join-Path $Tools "plantuml.jar"

if (-not (Test-Path $Java) -or -not (Test-Path $Jar)) {
    Write-Host "Run once: python scripts/render_puml_to_png.py (downloads .tools) or install Java + plantuml.jar manually."
    Write-Host "Or execute the JDK/plantuml download block in render_puml_to_png.py / project docs."
    exit 1
}

$Config = Join-Path $RepoRoot "scripts\plantuml.config"
$env:JAVA_TOOL_OPTIONS = "-Djava.awt.headless=true -Dfile.encoding=UTF-8"

foreach ($root in $Roots) {
    $dir = Join-Path $RepoRoot $root
    if (-not (Test-Path $dir)) { continue }
    Get-ChildItem -Path $dir -Recurse -Filter "*.puml" | Where-Object {
        $_.Name -notmatch "^_?korean-font\.puml$"
    } | ForEach-Object {
        Write-Host "Rendering $($_.FullName)..."
        & $Java -jar $Jar -config $Config -charset UTF-8 -tpng -o $_.DirectoryName $_.FullName
    }
}

Write-Host "Done. PNG files are next to each .puml file."
