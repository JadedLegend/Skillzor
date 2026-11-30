param(
    [Parameter(Mandatory)]
    [ValidateSet('Configure', 'Status', 'Reserve', 'Release', 'Finish', 'Hook')]
    [string]$Action,

    [ValidateSet('build', 'brainstorm', 'review')]
    [string]$Mode,

    [ValidateSet('low', 'medium', 'high')]
    [string]$Level,

    [ValidateSet('on', 'off')]
    [string]$Reminder,

    [guid]$Slot
)

$ErrorActionPreference = 'Stop'
$caps = @{ low = 1; medium = 3; high = 5 }
$chatId = $env:CODEX_THREAD_ID

if ($Action -eq 'Hook') {
    try {
        $event = [Console]::In.ReadToEnd() | ConvertFrom-Json
    } catch {
        return
    }

    if ($event.hook_event_name -ne 'SessionStart' -or $event.source -ne 'compact') {
        return
    }
    $chatId = $event.session_id
}

if ($chatId -isnot [string] -or $chatId -cnotmatch '\A[A-Za-z0-9_-]{1,128}\z') {
    if ($Action -eq 'Hook') { return }
    throw 'A valid CODEX_THREAD_ID is required.'
}

$directory = Join-Path ([IO.Path]::GetTempPath()) 'codex-advisor'
$path = Join-Path $directory "chat-$chatId.json"
$state = $null
if ([IO.File]::Exists($path)) {
    $state = [IO.File]::ReadAllText($path) | ConvertFrom-Json
}

if ($Action -eq 'Hook') {
    if ($null -eq $state -or [DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -ge $state.reminderUntil) {
        return
    }
    $used = @($state.slots).Count
    @{
        hookSpecificOutput = @{
            hookEventName = 'SessionStart'
            additionalContext = "Advisor active. $($state.mode), $($state.level), $used of $($caps[$state.level]) slots used. Astra owns the final check."
        }
    } | ConvertTo-Json -Depth 3 -Compress
    return
}

if ($Action -eq 'Finish') {
    [IO.File]::Delete($path)
    return
}
if ($Action -eq 'Status' -and $null -eq $state) {
    '{"active":false}'
    return
}

if ($Action -eq 'Configure') {
    if ($null -eq $state) {
        if (-not $Mode) { throw 'Choose build, brainstorm, or review to start Advisor.' }
        $state = [pscustomobject]@{ mode = $Mode; level = 'medium'; slots = @(); reminderUntil = 0 }
    }
    if ($Mode) { $state.mode = $Mode }
    if ($Level) { $state.level = $Level }
    if ($Reminder -eq 'on') {
        $state.reminderUntil = [DateTimeOffset]::UtcNow.AddHours(24).ToUnixTimeSeconds()
    }
    if ($Reminder -eq 'off') { $state.reminderUntil = 0 }
}
if ($null -eq $state) {
    throw 'Start Advisor with Configure first.'
}

$slotId = $null
if ($Action -eq 'Reserve') {
    if (@($state.slots).Count -ge $caps[$state.level]) {
        throw 'The Advisor spawn cap has been reached.'
    }
    $slotId = [guid]::NewGuid().ToString()
    $state.slots = @($state.slots) + $slotId
}
if ($Action -eq 'Release') {
    if (-not $PSBoundParameters.ContainsKey('Slot')) { throw 'Provide the slot ID to release.' }
    $state.slots = @($state.slots | Where-Object { $_ -ne $Slot.ToString() })
}

if ($Action -ne 'Status') {
    [void][IO.Directory]::CreateDirectory($directory)
    $temporaryPath = Join-Path $directory ("write-" + [guid]::NewGuid().ToString() + ".tmp")
    try {
        [IO.File]::WriteAllText($temporaryPath, ($state | ConvertTo-Json -Compress))
        if ([IO.File]::Exists($path)) {
            [IO.File]::Replace($temporaryPath, $path, $null)
        } else {
            [IO.File]::Move($temporaryPath, $path)
        }
    } finally {
        [IO.File]::Delete($temporaryPath)
    }
}

@{
    active = $true
    mode = $state.mode
    level = $state.level
    used = @($state.slots).Count
    cap = $caps[$state.level]
    slot = $slotId
    reminderOn = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -lt $state.reminderUntil
} | ConvertTo-Json -Compress
