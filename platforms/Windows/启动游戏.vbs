Option Explicit
Dim shell, files, folder, game
Set shell = CreateObject("WScript.Shell")
Set files = CreateObject("Scripting.FileSystemObject")
folder = files.GetParentFolderName(WScript.ScriptFullName)
game = files.BuildPath(folder, "Native\byow_native.exe")
If files.FileExists(game) Then
    shell.CurrentDirectory = files.GetParentFolderName(game)
    shell.Run Chr(34) & game & Chr(34), 1, False
Else
    MsgBox "Native game is not installed. See README.md for build instructions.", 48, "Flower Sanctuary"
End If
