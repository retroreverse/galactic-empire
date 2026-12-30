@echo off
path b:\bin;p:\bin;k:\
k:\bbsmsx MBMGEMSG -OINC
k:\bbsmsx MBMGEHLP -OINC
k:\bbsmsx MBMGESHP -OINC
b:\bin\bcc @MAKDLL.CFG @INC.CFG GEMAIN.C > GEMAIN.LOG
b:\bin\bcc @MAKDLL.CFG @INC.CFG GEFUNCS.C > GEFUNCS.LOG
b:\bin\bcc @MAKDLL.CFG @INC.CFG GECMDS.C > GECMDS.LOG
b:\bin\bcc @MAKDLL.CFG @INC.CFG m:\GECYBS.C > GECYBS.LOG
b:\bin\bcc @MAKDLL.CFG @DRD.CFG m:\GEDROIDS.C > GEDROIDS.LOG
b:\bin\bcc @MAKDLL.CFG @INC.CFG m:\GEPLANET.C > GEPLANET.LOG
b:\bin\bcc @MAKDLL.CFG @INC.CFG m:\GELIB.C > GELIB.LOG
b:\bin\bcc @MAKDLL.CFG @INC.CFG SECURE.C > SECURE.LOG
b:\bin\tlink @BUILD.LNK > LINK.LOG
if errorlevel 1 goto failed
echo 0 > LINK.RC
goto done
:failed
echo 1 > LINK.RC
:done
exit
