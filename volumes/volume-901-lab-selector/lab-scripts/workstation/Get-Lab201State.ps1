# Get-Lab201State.ps1
# Read-only. Answers the start-up questions for the Lab 201 walkthrough by checking the
# machines and the switches, so nobody has to be asked. It changes nothing: it only reads
# the manifest, looks for the VMX files, runs vmrun list, readVariable and listSnapshots,
# and sends a ping and a TCP connection test to the switches. Without -VmRoot it also
# reads the preferences file of Workstation, to find the folder that the build script
# uses when it gets no -VmRoot. With -NoSwitches it sends nothing to a switch.
#
# Usage (from this folder):
#   pwsh -ExecutionPolicy Bypass -File .\Get-Lab201State.ps1
#   pwsh -ExecutionPolicy Bypass -File .\Get-Lab201State.ps1 -VmRoot 'E:\VMs\lab201'
#   pwsh -ExecutionPolicy Bypass -File .\Get-Lab201State.ps1 -SwitchA 'sw-648f-1=10.200.0.11' -SwitchB 'sw-2048f-1=10.200.0.12'
#   pwsh -ExecutionPolicy Bypass -File .\Get-Lab201State.ps1 -NoSwitches
#
# Output: one line per answer, then a NEXT line that says which step comes next.

param(
  # The folder that holds the machines, with one folder for each machine. Without it, the script looks where
  # Deploy-Lab201-Workstation.ps1 builds them without -VmRoot: in a lab201 folder inside Workstation's default folder
  # for virtual machines. The CLAUDE.md of a build passes the folder that was typed on the Lab Selector, if one was,
  # which is the folder that RUN.txt gives the build script.
  [string] $VmRoot = '',
  [string] $WorkstationDir = '',
  [string] $Manifest = (Join-Path $PSScriptRoot 'common\lab201-vms.json'),
  [string] $SnapshotName = 'baseline-201',
  # Each switch as name=address: its host name and its out-of-band management address, which LAB-VALUES.md lists
  # under "Switches under test". The defaults are the names and the addresses of Chapter 999. The CLAUDE.md of a
  # build passes the ones of that build, so a build with other switch models, subnets, or addresses needs them.
  # Plain strings, because a table parameter cannot be passed with -File.
  [string] $SwitchA = 'sw-648f-1=10.200.0.11',
  [string] $SwitchB = 'sw-2048f-1=10.200.0.12',
  # For a build with no lab set on the switches: nothing is sent to a switch, and -SwitchA and -SwitchB are not read.
  # The CLAUDE.md of such a build passes it.
  [switch] $NoSwitches,
  [int] $TcpTimeoutMs = 2000
)

$ErrorActionPreference = 'Stop'

function Get-DefaultVmRoot {
  # The default of Deploy-Lab201-Workstation.ps1, so that both scripts look in one folder: a lab201 folder inside
  # Workstation's default folder for virtual machines, which is the one set in Preferences, or Documents\Virtual Machines.
  $vmHome = $null
  $prefs = Join-Path $env:APPDATA 'VMware\preferences.ini'
  if (Test-Path $prefs) {
    $line = Get-Content $prefs | Where-Object { $_ -match '^\s*prefvmx\.defaultVMPath\s*=\s*"(.+)"\s*$' } | Select-Object -First 1
    if ($line) { $vmHome = $line -replace '^\s*prefvmx\.defaultVMPath\s*=\s*"(.+)"\s*$', '$1' }
  }
  if (-not $vmHome) { $vmHome = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Virtual Machines' }
  return (Join-Path $vmHome 'lab201')
}

function Find-Vmrun {
  param([string] $Dir)
  $candidates = @()
  if ($Dir) { $candidates += $Dir }
  $candidates += @(
    'C:\Program Files (x86)\VMware\VMware Workstation',
    'C:\Program Files\VMware\VMware Workstation'
  )
  foreach ($c in $candidates) {
    if ($c -and (Test-Path (Join-Path $c 'vmrun.exe'))) { return (Join-Path $c 'vmrun.exe') }
  }
  return $null
}

function Test-TcpPort {
  param([string] $Address, [int] $Port, [int] $TimeoutMs)
  $client = New-Object System.Net.Sockets.TcpClient
  try {
    $async = $client.BeginConnect($Address, $Port, $null, $null)
    if (-not $async.AsyncWaitHandle.WaitOne($TimeoutMs)) { return $false }
    $client.EndConnect($async)
    return $client.Connected
  } catch {
    return $false
  } finally {
    $client.Close()
  }
}

$answers = [ordered]@{}
$vmrun = Find-Vmrun $WorkstationDir

# 1. Workstation
if ($vmrun) {
  $answers['workstation'] = "found ($vmrun)"
} else {
  $answers['workstation'] = 'not found'
  Write-Output 'workstation=not found'
  Write-Output 'NEXT=Install VMware Workstation Pro, or pass -WorkstationDir with its install folder. Nothing else can be checked without it.'
  exit 1
}

# 2. Manifest and machine list
if (-not (Test-Path $Manifest)) {
  Write-Output "manifest=missing ($Manifest)"
  Write-Output 'NEXT=Download the lab zip again from the Lab Selector. The manifest is missing.'
  exit 1
}
$lab = Get-Content -Raw -Path $Manifest | ConvertFrom-Json
$names = @($lab.vms | ForEach-Object { $_.name })
$total = $names.Count
Write-Output "machines_in_manifest=$total"

# 3. Machines present, running, built and baselined
# Without -VmRoot the folder is a guess, as it is for the build script: the machines may be in another folder.
$vmRootGiven = [bool] $VmRoot
if (-not $VmRoot) { $VmRoot = Get-DefaultVmRoot }
$running = @(& $vmrun -T ws list 2>$null)
$present = @(); $missing = @(); $runningNames = @(); $baselined = @(); $noBaseline = @()
$states = [ordered]@{}
$newestOf = @{}
foreach ($name in $names) {
  $vmx = Join-Path $VmRoot "$name\$name.vmx"
  if (-not (Test-Path $vmx)) { $missing += $name; continue }
  $present += $name
  if ($running -contains $vmx) {
    $runningNames += $name
    $raw = (& $vmrun -T ws readVariable $vmx guestVar 'lab201' 2>$null | Out-String).Trim()
    if ($raw -match '^lab201 (\S+)') { $states[$name] = $Matches[1] } else { $states[$name] = 'not-reported' }
  } else {
    $states[$name] = 'stopped'
  }
  # The build script numbers a new baseline when one exists (baseline-201-2, -3, and so on), so any of them counts.
  $snaps = @(& $vmrun -T ws listSnapshots $vmx 2>$null)
  $mine = @($snaps | Where-Object { $_ -eq $SnapshotName -or $_ -match "^$([regex]::Escape($SnapshotName))-\d+$" })
  if ($mine.Count) {
    $baselined += $name
    $newest = $mine | Sort-Object { if ($_ -match '-(\d+)$' -and $_ -ne $SnapshotName) { [int]$Matches[1] } else { 1 } } | Select-Object -Last 1
    $newestOf[$name] = $newest
  } else { $noBaseline += $name }
}

Write-Output "machines_present=$($present.Count)/$total in $VmRoot"
if ($missing.Count) { Write-Output "machines_missing=$($missing -join ',')" }
Write-Output "machines_running=$($runningNames.Count)/$($present.Count)"
Write-Output "first_boot=$(( $states.GetEnumerator() | ForEach-Object { "$($_.Key):$($_.Value)" } ) -join ' ')"
Write-Output "baseline_$SnapshotName=$($baselined.Count)/$total"
$newestNames = @($newestOf.Values | Sort-Object -Unique)
if ($newestNames.Count) { Write-Output "newest_baseline=$($newestNames -join ',')" }
if ($noBaseline.Count -and $baselined.Count) { Write-Output "no_baseline=$($noBaseline -join ',')" }

$notDone = @($states.GetEnumerator() | Where-Object { $_.Value -in 'not-reported', 'running', 'unknown' } | ForEach-Object { $_.Key })
$failed  = @($states.GetEnumerator() | Where-Object { $_.Value -eq 'failed' } | ForEach-Object { $_.Key })

# 4. Switches (this PC only; the lab network is not routed to this PC, so a failure here does not mean the switch is down)
# A value that is not name=address is said in a line of its own, and nothing is sent for it. The line names the part
# that is missing. It calls the address malformed when the part behind the first equals sign holds a second equals
# sign or a blank, as two values pasted into one do. The script does not check an address further.
$switchList = @()
$switchValuesBad = 0
$pairs = @($SwitchA, $SwitchB)
if ($NoSwitches) {
  # No lab of the build runs on the switches, so no value is read and nothing is sent.
  $pairs = @()
  Write-Output 'switches=not tested (-NoSwitches: this build has no lab set on the switches)'
}
foreach ($pair in $pairs) {
  $name, $addr = "$pair" -split '=', 2
  $name = "$name".Trim(); $addr = "$addr".Trim()
  $addrBad = $addr -match '[=\s]'
  if (-not $name -or -not $addr -or $addrBad) {
    $what = @()
    if (-not $name) { $what += 'name=missing' }
    if (-not $addr) { $what += 'address=missing' }
    if ($addrBad) { $what += 'address=malformed' }
    Write-Output "switch=$pair $($what -join ' ') ping=no ssh22=no (write each switch as name=address, such as sw-648f-1=10.200.0.11)"
    $switchValuesBad++
    continue
  }
  $switchList += [pscustomobject]@{ Key = $name; Value = $addr }
}
# A switch counts when it answers, whatever its host name is, also when both values give one name.
$switchesReachable = $false
foreach ($sw in $switchList) {
  $ping = $false
  try { $ping = Test-Connection -ComputerName $sw.Value -Count 1 -Quiet -ErrorAction SilentlyContinue } catch { $ping = $false }
  $ssh  = Test-TcpPort -Address $sw.Value -Port 22 -TimeoutMs $TcpTimeoutMs
  $p = if ($ping) { 'yes' } else { 'no' }
  $s = if ($ssh) { 'yes' } else { 'no' }
  Write-Output "switch=$($sw.Key) address=$($sw.Value) ping=$p ssh22=$s"
  if ($ping -or $ssh) { $switchesReachable = $true }
}

# 5. The next step, decided from the answers above
if ($present.Count -eq 0) {
  # Before a build, the reader should know which folder was looked in: the machines of a lab that was built into
  # another folder are found with -VmRoot, and a second build would not find them either.
  $where = if ($vmRootGiven) { 'the folder that -VmRoot names' } else { 'the default folder of the build script' }
  $next = "No lab machine is in $VmRoot, $where. If the lab was built into another folder, run this script again with that folder as -VmRoot. If it was not built yet, build the machines: RUN.txt step 1 (-WhatIf preview) first, then step 2 after the user gives the go-ahead. The build changes the machines."
} elseif ($missing.Count) {
  $next = "Some machines are missing ($($missing -join ', ')). Show the preview from RUN.txt step 1, then ask for the go-ahead before step 2."
} elseif ($failed.Count) {
  $next = "These machines report a failed first boot: $($failed -join ', '). Log in to one and run lab201-status before any lab."
} elseif ($notDone.Count) {
  $next = "First boot not finished on: $($notDone -join ', '). Run RUN.txt step 3 (Status with -Wait) and wait."
} elseif ($baselined.Count -lt $total) {
  $next = "Baseline not complete ($($baselined.Count)/$total). Check RUN.txt steps 4 and 5 (remove build adapters, then baseline) before any lab."
} else {
  # Where the walk stands comes from PROGRESS.md: the last row of its step table, if it has one.
  $progress = Join-Path $PSScriptRoot 'PROGRESS.md'
  $last = $null
  if (Test-Path $progress) {
    $rows = @(Get-Content $progress | Where-Object { $_ -match '^\s*\|\s*(Lab\s*)?([a-z][a-z0-9]*-)?\d+(\.\d+)?\s*\|' })
    if ($rows.Count) { $last = ($rows[-1] -split '\|' | ForEach-Object { $_.Trim() }) }
    # FortiSwitch Labs 4.3 to 4.9 became Labs 4.2 to 4.8 on 2026-12-10, and the old Lab 4.2 was removed. As in the Lab
    # Selector, a log without the line of the numbers has the old ones, and so has a row dated before that day.
    if ($last -and $last[1] -match '^(?:Lab\s*)?4\.([2-9])$') {
      $oldDigit = [int]$Matches[1]
      $oldLog = -not (Select-String -Path $progress -SimpleMatch 'FortiSwitch lab numbers: as of 2026-12-10' -Quiet)
      $oldRow = $last[4] -match '^[\s`*_]*(\d{4}-\d{2}-\d{2})(?!\d)' -and [string]::CompareOrdinal($Matches[1], '2026-12-10') -lt 0
      if ($oldLog -or $oldRow) {
        $last[1] = if ($oldDigit -eq 2) { '4.2 (the old number of a lab that was removed)' } else { "4.$($oldDigit - 1) (4.$oldDigit in the log, an old number)" }
      }
    }
  }
  if ($last) {
    Write-Output "progress_last=Lab $($last[1]) step $($last[2]) $($last[3]) ($($last[4]))"
    $next = "Machines are built, booted and baselined. PROGRESS.md last logs Lab $($last[1]) step $($last[2]) as $($last[3]). Read PROGRESS.md (its open items too) and go on from there."
  } else {
    $next = 'Machines are built, booted and baselined. Start Lab 999.1 step 1 in walkthroughs\999-shared-lab.md.'
  }
}
if ($switchValuesBad) {
  $next += " Not every switch value could be read ($switchValuesBad of 2): write each switch as name=address, as the switch lines above say, and run this script again."
}
if ($switchList.Count -and -not $switchesReachable) {
  # With one value that could not be read, the script tested one switch only, and the sentence is about that one.
  if ($switchList.Count -eq 2) {
    $next += ' The switches are not reachable from this PC: the switch labs (999.3 onward) must wait until they are cabled and reachable.'
  } else {
    $next += " The one switch that was tested, $($switchList[0].Key), is not reachable from this PC: the switch labs (999.3 onward) must wait until both switches are cabled and reachable."
  }
}
Write-Output "NEXT=$next"
