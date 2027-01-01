@echo off
rem Native Windows Borland C++ 5.0 (BCC32 + TLINK32) build for MBMGEMP.DLL (Worldgroup 3.x NT)
if "%BC5%"=="" set BC5=C:\BC5
if "%WGDEV%"=="" set WGDEV=C:\WGDEV
if not exist obj mkdir obj
if not exist out mkdir out
copy ..\mbmgemp\MBMGEMSG.MSG obj\ >nul
copy ..\mbmgemp\MBMGEHLP.MSG obj\ >nul
copy ..\mbmgemp\MBMGESHP.MSG obj\ >nul
pushd obj
%WGDEV%\BIN\WGSMSX.EXE MBMGEMSG
if errorlevel 1 exit /b 1
%WGDEV%\BIN\WGSMSX.EXE MBMGEHLP
if errorlevel 1 exit /b 1
%WGDEV%\BIN\WGSMSX.EXE MBMGESHP
if errorlevel 1 exit /b 1
popd
copy obj\MBMGEMSG.MCV out\ >nul
copy obj\MBMGEHLP.MCV out\ >nul
copy obj\MBMGESHP.MCV out\ >nul
set CFLAGS=-c -3 -Od -k- -a4 -WM -D_RTLDLL -K -w- -DGCWINNT -DPHARLAP -Dbtvblk=dfablk -DBTVFILE=DFAFILE -Dfar= -D_far= -D__far= -Dnear= -Dhuge=
%BC5%\BIN\BCC32 %CFLAGS% -I.;obj;..\mbmgemp;%WGDEV%\INC;%BC5%\INCLUDE -nobj ..\mbmgemp\GEMAIN.C ..\mbmgemp\GEFUNCS.C ..\mbmgemp\GECMDS.C ..\mbmgemp\GECYBS.C ..\mbmgemp\GEDROIDS.C ..\mbmgemp\GEPLANET.C ..\mbmgemp\GELIB.C wg3_compat.c
if errorlevel 1 exit /b 1
%BC5%\BIN\TLINK32 -V3.10 -Tpd -ap -c -m -s -L%BC5%\LIB %BC5%\LIB\C0D32.OBJ+obj\GEMAIN.obj+obj\GEFUNCS.obj+obj\GECMDS.obj+obj\GECYBS.obj+obj\GEDROIDS.obj+obj\GEPLANET.obj+obj\GELIB.obj+obj\wg3_compat.obj,out\MBMGEMP.DLL,out\MBMGEMP.MAP,%BC5%\LIB\CW32MTI.LIB+%BC5%\LIB\IMPORT32.LIB+%WGDEV%\LIB\wgserver.lib+%WGDEV%\LIB\galgsbl.lib+%WGDEV%\LIB\galme.lib,MBMGEMP.DEF
if errorlevel 1 exit /b 1
echo Built out\MBMGEMP.DLL
