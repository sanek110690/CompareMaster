$ErrorActionPreference = "Stop"
$root = "C:\Users\alexb\AndroidStudioProjects\CompareMaster"

Write-Output "=== 1. build.gradle.kts: namespace + applicationId ==="
$gradle = Get-Content "$root\app\build.gradle.kts" -Raw
$gradle = $gradle -replace 'namespace = "com\.abvsoft\.quiz"', 'namespace = "com.abvsoft.compare"'
$gradle = $gradle -replace 'applicationId = "com\.abvsoft\.quiz"', 'applicationId = "com.abvsoft.compare"'
$gradle = $gradle -replace 'applicationId = "com\.abvsoft\.quiz\.', 'applicationId = "com.abvsoft.compare.'
$gradle = $gradle -replace 'quiz_master', 'compare_master'
$gradle | Set-Content "$root\app\build.gradle.kts"

Write-Output "=== 2. strings.xml: labels ==="
$strings = Get-Content "$root\app\src\main\res\values\strings.xml" -Raw
$strings = $strings -replace 'Quiz Master', 'Compare Master'
$strings -replace 'Квиз Мастер', 'Compare Master' | Set-Content "$root\app\src\main\res\values\strings.xml"

Write-Output "=== 3. AGENTS.md ==="
$agents = Get-Content "$root\AGENTS.md"
$agents = $agents -replace 'Quiz(\s|$)', 'CompareMaster '
$agents | Set-Content "$root\AGENTS.md"

Write-Output "=== 4. settings.gradle.kts ==="
$settings = Get-Content "$root\settings.gradle.kts" -Raw
$settings = $settings -replace 'name = "Quiz"', 'name = "CompareMaster"'
$settings = $settings -replace 'Quiz', 'CompareMaster'
$settings | Set-Content "$root\settings.gradle.kts"

Write-Output "=== 5. Kotlin files: package rename ==="
Get-ChildItem -Recurse -Filter "*.kt" -Path "$root\app\src\main" | ForEach-Object {
    $content = Get-Content $_.FullName -Raw
    # package declaration
    if ($content -match 'package com\.abvsoft\.quiz') {
        $newContent = $content -replace 'package com\.abvsoft\.quiz($|\s)', 'package com.abvsoft.compare'
        $newContent = $newContent -replace 'import com\.abvsoft\.quiz\.', 'import com.abvsoft.compare.'
        Set-Content $_.FullName $newContent
        Write-Output "  $($_.Name)"
    }
}

Write-Output "=== 6. AndroidManifest.xml ==="
$manifest = Get-Content "$root\app\src\main\AndroidManifest.xml" -Raw
$manifest = $manifest -replace 'com\.abvsoft\.quiz', 'com.abvsoft.compare'
$manifest | Set-Content "$root\app\src\main\AndroidManifest.xml"

Write-Output "=== 7. Test source dir ==="
Get-ChildItem -Recurse -Filter "*.kt" -Path "$root\app\src\test" | ForEach-Object {
    $content = Get-Content $_.FullName -Raw
    if ($content -match 'com\.abvsoft\.quiz') {
        $newContent = $content -replace 'com\.abvsoft\.quiz', 'com.abvsoft.compare'
        Set-Content $_.FullName $newContent
        Write-Output "  $($_.Name)"
    }
}

Write-Output ""
Write-Output "=== DONE ==="
Write-Output "Now move .kt files to folders com/abvsoft/compare/..."