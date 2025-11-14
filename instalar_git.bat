@echo off
REM Script para instalar Git e configurar repositório GitHub

echo ================================
echo Instalando Git para Windows...
echo ================================

REM Download do Git
powershell -Command "& {
    $gitUrl = 'https://github.com/git-for-windows/git/releases/download/v2.42.0.windows.2/Git-2.42.0.2-64-bit.exe'
    $output = '%TEMP%\Git-Installer.exe'
    Write-Host 'Baixando Git...' -ForegroundColor Green
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    Invoke-WebRequest -Uri $gitUrl -OutFile $output
    Write-Host 'Download concluído. Iniciando instalação...' -ForegroundColor Green
    Start-Process -FilePath $output -ArgumentList '/VERYSILENT /NORESTART' -Wait
    Write-Host 'Git instalado com sucesso!' -ForegroundColor Green
}"

echo.
echo ================================
echo Git pronto para usar!
echo ================================
pause
