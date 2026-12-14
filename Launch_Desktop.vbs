Set shell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

folder = fso.GetParentFolderName(WScript.ScriptFullName)

shell.CurrentDirectory = folder

python = folder & "\.venv\Scripts\pythonw.exe"
script = folder & "\desktop_app.py"

shell.Run Chr(34) & python & Chr(34) & " " & Chr(34) & script & Chr(34), 0, False