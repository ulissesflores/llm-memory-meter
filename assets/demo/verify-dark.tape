# Records the integrity check and the two-minute run. Run from the repository root: vhs assets/demo/verify-dark.tape
Output assets/demo/verify-dark.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 600
Set Padding 20
Set Theme "GitHub Dark"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 make_provenance.py --verify" Sleep 500ms Enter
Sleep 2s
Type "python3 medidor.py configs/Qwen3.8-27B.config.json | tail -8" Sleep 500ms Enter
Sleep 5s
