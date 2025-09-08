\
!define APPNAME "TeleBotStudio"
!define EXE "TeleBotStudio.exe"
OutFile "TeleBotStudio-Setup.exe"
InstallDir "$PROGRAMFILES\${APPNAME}"
Page directory
Page instfiles
Section "Install"
  SetOutPath "$INSTDIR"
  File "dist\${EXE}"
  CreateShortCut "$DESKTOP\${APPNAME}.lnk" "$INSTDIR\${EXE}"
SectionEnd
