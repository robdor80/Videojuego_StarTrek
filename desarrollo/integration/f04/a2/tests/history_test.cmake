# Each test receives a fresh disposable history directory.
string(RANDOM LENGTH 16 sufx)
set(campaign "${ROOT}/history-a2-${sufx}")
execute_process(COMMAND "${PROGRAM}" T13 "${campaign}" COMMAND_ERROR_IS_FATAL ANY)
file(REMOVE_RECURSE "${campaign}")
