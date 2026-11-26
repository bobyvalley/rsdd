[CmdletBinding()]
param(
    [string]$Target = ".",

    [ValidateSet("minimal", "standard", "full")]
    [string]$Profile = "standard",

    [switch]$Force
)

$ErrorActionPreference = "Stop"

$scriptDir = $PSScriptRoot
$repoRoot = Split-Path -Parent $scriptDir
$templateDir = Join-Path $repoRoot "templates"

if (-not (Test-Path -LiteralPath $templateDir)) {
    throw "No se encuentra el directorio de plantillas: $templateDir"
}

New-Item -ItemType Directory -Path $Target -Force | Out-Null
$targetRoot = (Resolve-Path -LiteralPath $Target).Path
$specDir = Join-Path $targetRoot "spec"

function Copy-RsTemplate {
    param(
        [Parameter(Mandatory = $true)][string]$Name,
        [Parameter(Mandatory = $true)][string]$Destination
    )

    $source = Join-Path $templateDir $Name
    $destPath = Join-Path $targetRoot $Destination
    $destDir = Split-Path -Parent $destPath
    New-Item -ItemType Directory -Path $destDir -Force | Out-Null

    if ((Test-Path -LiteralPath $destPath) -and -not $Force) {
        Write-Warning "Se omite (ya existe): $Destination"
        return
    }

    Copy-Item -LiteralPath $source -Destination $destPath -Force
    Write-Host "  + $Destination"
}

function Write-RsFile {
    param(
        [Parameter(Mandatory = $true)][string]$Destination,
        [Parameter(Mandatory = $true)][string]$Content
    )

    $destPath = Join-Path $targetRoot $Destination
    $destDir = Split-Path -Parent $destPath
    New-Item -ItemType Directory -Path $destDir -Force | Out-Null

    if ((Test-Path -LiteralPath $destPath) -and -not $Force) {
        Write-Warning "Se omite (ya existe): $Destination"
        return
    }

    Set-Content -LiteralPath $destPath -Value $Content -Encoding UTF8
    Write-Host "  + $Destination"
}

Write-Host "Inicializando R-SDD en: $targetRoot (perfil: $Profile)"

New-Item -ItemType Directory -Path (Join-Path $specDir "specs") -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $specDir "changes") -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $specDir "archive") -Force | Out-Null

Copy-RsTemplate -Name "constitution.md" -Destination "spec/CONSTITUTION.md"
Copy-RsTemplate -Name "project.md" -Destination "spec/PROJECT.md"
Copy-RsTemplate -Name "state.md" -Destination "spec/STATE.md"
Copy-RsTemplate -Name "glossary.md" -Destination "spec/GLOSSARY.md"
Copy-RsTemplate -Name "agents.md" -Destination "AGENTS.md"

Write-RsFile -Destination "spec/specs/README.md" -Content @"
# Specs vivas

Crea una carpeta por dominio: ``spec/specs/<dominio>/spec.md`` y usa la plantilla
``templates/spec-viva.md`` como base.

- Una spec viva describe el sistema **tal como es hoy**.
- Los requisitos llevan ID estable (``DOM-R01``, ``DOM-NF01``).
- Cada requisito tiene al menos un escenario Given/When/Then.
- Al cerrar un cambio, fusiona aquí sus deltas.
"@

Write-RsFile -Destination "spec/changes/README.md" -Content @"
# Cambios en curso

Cada cambio vive en ``spec/changes/<NNN-slug>/`` con:

- ``proposal.md`` (Nivel 1+)
- ``tasks.md`` (Nivel 1+)
- ``log.md`` (Nivel 1+)
- ``design.md`` (Nivel 2+)
- ``specs/<dominio>/spec.md`` (deltas, Nivel 2+)
- ``evidence.md`` (Nivel 2+)

Usa las plantillas de ``templates/``. Al cerrar, fusiona los deltas, mueve la
carpeta a ``spec/archive/`` y actualiza ``spec/STATE.md``.
"@

Write-RsFile -Destination "spec/archive/README.md" -Content @"
# Archivo

Solo lectura. Contiene cambios cerrados (``MERGED``) y abandonados
(``ABANDONED``), con su ``log.md`` y, si aplica, su postmortem.

Nunca dejes cambios zombis en ``spec/changes/``.
"@

if ($Profile -ne "minimal") {
    New-Item -ItemType Directory -Path (Join-Path $specDir "decisions") -Force | Out-Null
    New-Item -ItemType Directory -Path (Join-Path $specDir "architecture") -Force | Out-Null
    New-Item -ItemType Directory -Path (Join-Path $targetRoot "contracts") -Force | Out-Null

    Write-RsFile -Destination "spec/architecture/README.md" -Content @"
# Arquitectura

Visión de arquitectura, dominios, puertos, adaptadores y contratos entre módulos
(Nivel 2–3). Las decisiones relevantes se registran como ADRs en
``spec/decisions/``.
"@

    Write-RsFile -Destination "contracts/README.md" -Content @"
# Contratos públicos compartidos

APIs, eventos y esquemas que otros servicios consumen. Un cambio aquí es Nivel 2
mínimo y requiere aprobación de los equipos consumidores, versionado y periodo de
convivencia.
"@
}

if ($Profile -eq "full") {
    New-Item -ItemType Directory -Path (Join-Path $specDir "product") -Force | Out-Null
    Copy-RsTemplate -Name "roadmap.md" -Destination "spec/ROADMAP.md"

    Write-RsFile -Destination "spec/product/README.md" -Content @"
# Producto

Solo Nivel 3. Contiene el brief y el PRD: problema, usuarios, outcomes medibles,
riesgos, épicas y requisitos priorizados.
"@
}

Write-Host ""
Write-Host "R-SDD inicializado."
Write-Host ""
Write-Host "Siguientes pasos:"
Write-Host "  1. Rellena spec/CONSTITUTION.md, spec/PROJECT.md, spec/STATE.md y AGENTS.md."
Write-Host "  2. Crea una spec viva por dominio en spec/specs/<dominio>/spec.md."
Write-Host "  3. Clasifica el primer trabajo con los ejes A-E."
Write-Host "  4. Ejecuta el primer cambio Nivel 2 (esqueleto andante), define las puertas en CI y completa evidence.md."
Write-Host ""
Write-Host "Validacion:"
Write-Host "  python scripts/rsdd_check.py --spec-dir `"$specDir`""
