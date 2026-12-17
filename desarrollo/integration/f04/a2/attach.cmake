# Compose over the chosen bridge in the build tree. Existing source and history
# manifests stay available at their frozen paths for the original oracles.
function(f04_attach_a2 target source output)
  find_package(Python3 REQUIRED COMPONENTS Interpreter)
  set(a2 "${CMAKE_CURRENT_FUNCTION_LIST_DIR}")
  get_filename_component(repo "${a2}/../../../.." ABSOLUTE)
  set(s05 "${repo}/sistemas/catalogo_sistemas/S05_NPC_Tripulacion")
  get_filename_component(output_dir "${output}" DIRECTORY)
  set(catalog "${output_dir}/f04_ag02_generated.h")
  add_custom_command(
    OUTPUT "${output}" "${catalog}"
    COMMAND "${Python3_EXECUTABLE}" "${a2}/compose_bridge.py"
      --source "${source}" --out "${output}"
    COMMAND "${Python3_EXECUTABLE}" "${a2}/generate_ag02.py" --out "${catalog}"
    DEPENDS "${source}" "${a2}/compose_bridge.py" "${a2}/generate_ag02.py"
      "${a2}/../src/f04_bridge.cpp"
      "${a2}/../tests/fixtures/history_reference_v2.json"
      "${s05}/exportaciones/S05_CATALOGO_GENERAL_PLAZAS.csv"
      "${s05}/enterprise_d_valhalla_bridge_watch_policy.v0.1.json"
    VERBATIM)
  add_custom_target("${target}_a2" DEPENDS "${output}" "${catalog}")
  add_dependencies("${target}" "${target}_a2")
  target_include_directories("${target}" PRIVATE "${a2}" "${a2}/../src" "${output_dir}")
  # An .inc is consumed by the HOST bridge; all other builds replace the
  # sole bridge translation unit with the composed implementation.
  if(output MATCHES "\\.cpp$")
    set_property(TARGET "${target}" PROPERTY SOURCES "${output}")
  endif()
endfunction()
