// HOST-only product composition: compile the bridge exactly once,
// then add native persistence/read APIs in the same private translation unit.
// A2 extends the same build-local source when the product composition selects it.
#include "f04_host_persistence.h"
#include "f04_host_navigation.h"
#include "nav_chart_data.h"
#include <corerpg/visibility.hpp>
#define F04_HOST_NAVIGATION 1
#include "f05_player_binding.h"

#if defined(F11_ENABLE_PROMOTIONS) || defined(F11_NATIVE_TEST_HOST)
#error "The HOST bridge only accepts its reviewed F11 read composition"
#endif
#ifdef F11_HOST_READ_ONLY
// Select the existing F11 vocabulary and archive validation in this unit.
// F11_HOST_READ_ONLY excludes the commit entry point and its write helpers.
#define F11_ENABLE_PROMOTIONS 1
#endif
#ifdef TREK_HOST_A2
#include "f04_navigation_bridge_a2.inc"
#else
#include "f04_navigation_bridge.inc"
#endif
#include "f04_host_snapshot.inc"
#include "../../f05/src/f05_player_binding.inc"
#include "f04_host_navigation.inc"
