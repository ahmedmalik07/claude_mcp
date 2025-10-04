param()

Write-Host "Running demo: starting server, registering with CLI, listing tools and calling tools..."

# Start server in a job
$uvicorn = Start-Process -FilePath python -ArgumentList '-m uvicorn app.main:app --host 127.0.0.1 --port 8000' -WindowStyle Hidden -PassThru
Start-Sleep -Seconds 1

$outFile = Join-Path -Path (Get-Location) -ChildPath 'demo_output.txt'
"Demo run at: $(Get-Date -Format o)" | Out-File $outFile -Encoding utf8

Write-Host "Registering server with cli.py as alias 'local'"
python cli.py register --alias local --url http://127.0.0.1:8000 | Out-File -Append $outFile

Write-Host "Listing servers"
python cli.py list | Out-File -Append $outFile

Write-Host "Listing tools from server"
python cli.py tools --alias local | Out-File -Append $outFile

Write-Host "Calling echo tool"
python cli.py call --alias local --tool echo --input '{"text":"hello from demo script"}' | Out-File -Append $outFile

Write-Host "Calling sum tool"
python cli.py call --alias local --tool sum --input '{"numbers": [1,2,3.5]}' | Out-File -Append $outFile

Write-Host "Stopping server"
Stop-Process -Id $uvicorn.Id -Force

Write-Host "Demo finished. Output saved to demo_output.txt"
