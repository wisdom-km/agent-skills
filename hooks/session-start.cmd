:<<"::CMDLIT"
@ECHO OFF
GOTO :win
::CMDLIT
# Prints a fixed bootstrap message. No runtime needed, reads nothing else, writes nothing.
[ -n "${WKM_SKILLS_NO_HOOK:-}" ] && exit 0
dir=$(dirname "$0")
case "${1:-}" in
  portable|native) cat "$dir/context-$1.json" 2>/dev/null ;;
esac
exit 0
:win
IF DEFINED WKM_SKILLS_NO_HOOK EXIT /B 0
IF "%~1"=="portable" TYPE "%~dp0context-portable.json"
IF "%~1"=="native" TYPE "%~dp0context-native.json"
EXIT /B 0
