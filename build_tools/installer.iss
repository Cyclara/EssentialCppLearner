; ============================================================
;  Essential C++ 学习器  ·  Inno Setup 安装脚本
;  Inno Setup 6+  https://jrsoftware.org/isdl.php
;  编译：build_all.bat 会自动调用 ISCC 把这个脚本编成安装器
; ============================================================

#ifndef MyAppVersion
  #define MyAppVersion "1.1"
#endif

#define MyAppName "Essential C++ 学习器"
#define MyAppExeName "EssentialCppLearner.exe"
#define MyAppPublisher "Essential C++ Learner"
#define MyAppURL ""

[Setup]
AppId={{9F2C8E91-4A1D-4C5B-A8E2-5F3D9B7A0C01}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\EssentialCppLearner
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
OutputDir=..\dist
OutputBaseFilename=EssentialCppLearner-Setup-v{#MyAppVersion}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible
ArchitecturesAllowed=x64compatible
PrivilegesRequired=admin
UninstallDisplayIcon={app}\{#MyAppExeName}
SetupLogging=yes

[Languages]
Name: "chinesesimp"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "创建桌面快捷方式"; GroupDescription: "附加选项："; Flags: checkedonce
Name: "quicklaunchicon"; Description: "创建任务栏快捷方式"; GroupDescription: "附加选项："; Flags: unchecked

[Files]
; 把 PyInstaller 产出的整个 onedir 目录都打进安装器
Source: "..\dist\EssentialCppLearner\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\卸载 {#MyAppName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "立即启动 {#MyAppName}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
; 卸载时询问是否清理用户数据（进度、设置、最近文件）
Type: filesandordirs; Name: "{userappdata}\EssentialCppLearner"

[Code]
var
  KeepProgressPage: TInputOptionWizardPage;

procedure InitializeWizard;
begin
  KeepProgressPage := CreateInputOptionPage(wpSelectTasks,
    '用户数据', '卸载时是否保留你的学习进度？',
    '本程序把进度、经验值、成就等数据保存在 %APPDATA%\EssentialCppLearner\。',
    True, False);
  KeepProgressPage.Add('保留进度数据（推荐；重装后能继续上次学到的地方）');
  KeepProgressPage.Add('完全清除（干净卸载）');
  KeepProgressPage.SelectedValueIndex := 0;
end;

function ShouldRemoveUserData: Boolean;
begin
  Result := KeepProgressPage.SelectedValueIndex = 1;
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  UserData: string;
begin
  if CurUninstallStep = usPostUninstall then begin
    UserData := ExpandConstant('{userappdata}\EssentialCppLearner');
    if DirExists(UserData) then begin
      if MsgBox('是否同时删除你的学习进度数据？' + #13#10 +
               '位置：' + UserData + #13#10 + #13#10 +
               '选择"是"会彻底清除进度、设置和最近文件记录。' + #13#10 +
               '选择"否"以后重新安装可以继续上次学到的地方。',
               mbConfirmation, MB_YESNO) = IDYES then
        DelTree(UserData, True, True, True);
    end;
  end;
end;
