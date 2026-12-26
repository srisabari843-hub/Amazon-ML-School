# Day 4 – Command Line and File Navigation (Completed)

## Commands practised
| Purpose | Windows Command Prompt | PowerShell |
|---|---|---|
| Show current folder | `cd` | `Get-Location` |
| List files | `dir` | `Get-ChildItem` |
| Create folder | `mkdir practice` | `New-Item -ItemType Directory practice` |
| Move into folder | `cd practice` | `Set-Location practice` |
| Create text file | `echo Hello > note.txt` | `Set-Content note.txt 'Hello' |
| Display file | `type note.txt` | `Get-Content note.txt` |

## Practice sequence
1. Display the current working directory.
2. List its contents.
3. Create a folder named `practice`.
4. Enter the folder.
5. Create `note.txt` containing `Hello`.
6. Display the file contents.
7. Return to the parent folder.

## Expected result
The `practice` folder contains `note.txt`, and displaying the file prints `Hello`.
