// HOST-only product composition: compile the bridge exactly once,
// then add native persistence/read APIs in the same private translation unit.
// Other F04/F05/F11 compositions retain their frozen historical sources.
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
#ifdef F04_HOST_B11_TESTING
#include <bit>
#include "metric.h"
#include <chrono>
#include <iostream>
#include "f04_b11_bridge.inc"
#else
#include "f04_navigation_bridge.inc"
#endif
#include "f04_host_snapshot.inc"
#include "../../f05/src/f05_player_binding.inc"
#include "f04_host_navigation.inc"

#ifdef F04_HOST_B11_TESTING
#include "world_tests.inc"
#endif
