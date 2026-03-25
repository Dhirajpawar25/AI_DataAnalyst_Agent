# Automated startup script for AI Analytics application
# PowerShell version - more reliable and flexible

param(
    [switch]$Test,
    [switch]$Logs,
    [switch]$Open
)

# Configuration
$projectDir = $PSScriptRoot
$venvPath = Join-Path $projectDir "LLmPro"
$flaskUrl = "http://localhost:5000"
$ollamaUrl = "http://localhost:11434"
$flaskPort = 5000
$ollamaPort = 11434

# Colors
$colors = @{
    Green  = [System.ConsoleColor]::Green
    Red    = [System.ConsoleColor]::Red
    Yellow = [System.ConsoleColor]::Yellow
    Blue   = [System.ConsoleColor]::Blue
    Gray   = [System.ConsoleColor]::Gray
}

function Write-Header {
    param([string]$Text)
    Write-Host "`n" -ForegroundColor Gray
    Write-Host "=" * 60 -ForegroundColor $colors.Blue
    Write-Host "  $Text" -ForegroundColor $colors.Blue
    Write-Host "=" * 60 -ForegroundColor $colors.Blue
    Write-Host ""
}

function Write-Success {
    param([string]$Text)
    Write-Host "✓ $Text" -ForegroundColor $colors.Green
}

function Write-Error {
    param([string]$Text)
    Write-Host "✗ $Text" -ForegroundColor $colors.Red
}

function Write-Info {
    param([string]$Text)
    Write-Host "ℹ $Text" -ForegroundColor $colors.Yellow
}

function Check-Port {
    param([int]$Port)
    try {
        $tcpClient = New-Object System.Net.Sockets.TcpClient
        $tcpClient.Connect("127.0.0.1", $Port)
        $tcpClient.Close()
        return $true
    }
    catch {
        return $false
    }
}

function Start-Application {
    Write-Header "AI ANALYTICS - AUTOMATED STARTUP"
    
    # Check virtual environment
    if (-not (Test-Path "$venvPath\Scripts\Activate.ps1")) {
        Write-Error "Virtual environment not found at $venvPath"
        Write-Info "Create it with: python -m venv LLmPro"
        return $false
    }
    
    # Activate virtual environment
    Write-Info "Activating virtual environment..."
    & "$venvPath\Scripts\Activate.ps1"
    
    # Check dependencies
    Write-Info "Checking dependencies..."
    $pip = python -m pip --version 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Error "Pip not found. Installing dependencies..."
        python -m pip install -r "$projectDir\requirements.txt"
    } else {
        Write-Success "Pip is available"
    }
    
    # Check Flask
    Write-Info ""
    if (Check-Port $flaskPort) {
        Write-Success "Flask is already running on port $flaskPort"
    } else {
        Write-Info "Flask not running. Would you like to start it?"
        $start = Read-Host "Start Flask? (Y/n)"
        if ($start -ne "n") {
            Write-Info "Starting Flask in new window..."
            Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$projectDir'; . '.\LLmPro\Scripts\Activate.ps1'; python app_flask.py"
            Start-Sleep -Seconds 2
            
            if (Check-Port $flaskPort) {
                Write-Success "Flask started successfully"
            } else {
                Write-Error "Flask failed to start"
                return $false
            }
        }
    }
    
    # Check Ollama
    Write-Info ""
    if (Check-Port $ollamaPort) {
        Write-Success "Ollama is running on port $ollamaPort"
    } else {
        Write-Info "Ollama not running. Start it manually with: ollama serve"
        Write-Info "Or skip if you don't have Ollama installed"
    }
    
    Write-Header "STARTUP COMPLETE"
    Write-Success "Flask: $flaskUrl"
    Write-Success "Ollama: $ollamaUrl (if running)"
    
    return $true
}

function Run-Tests {
    Write-Header "RUNNING AUTOMATED TESTS"
    
    if (-not (Test-Path "$projectDir\test_application.py")) {
        Write-Error "Test script not found"
        return
    }
    
    & python "$projectDir\test_application.py"
}

function Show-Logs {
    Write-Header "APPLICATION LOGS"
    
    if (Test-Path "$projectDir\app.log") {
        Get-Content "$projectDir\app.log" -Tail 50
    } else {
        Write-Info "No log file found. Run the application first."
    }
}

function Open-Browser {
    Write-Info "Opening application in default browser..."
    Start-Process $flaskUrl
}

# Main execution
if ($Test) {
    Start-Application
    Run-Tests
}
elseif ($Logs) {
    Show-Logs
}
elseif ($Open) {
    Start-Application
    Open-Browser
}
else {
    # Interactive mode
    Start-Application
    
    Write-Header "MAIN MENU"
    Write-Host "1. Run automated tests" -ForegroundColor Gray
    Write-Host "2. Open application in browser" -ForegroundColor Gray
    Write-Host "3. View application logs" -ForegroundColor Gray
    Write-Host "4. Exit" -ForegroundColor Gray
    
    $choice = Read-Host "`nEnter choice (1-4)"
    
    switch ($choice) {
        "1" { Run-Tests }
        "2" { Open-Browser }
        "3" { Show-Logs }
        "4" { Write-Info "Exiting..."; exit 0 }
        default { Write-Error "Invalid choice" }
    }
}
