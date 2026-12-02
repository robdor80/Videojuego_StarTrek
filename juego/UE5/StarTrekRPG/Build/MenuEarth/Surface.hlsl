// Reconstruct the radial normal and use the mesh UV tangent basis for local relief.
float3 N = normalize(Pws - Center);
float3 V = normalize(-Pws);
float3 L = normalize(SunDirection);
float ocean = saturate(Ocean);
float3 mapped = normalize(mul(float3(NormalTS.xy * Relief * (1.0 - ocean), 1.0),
                              Parameters.TangentToWorld));
float mu = dot(N, L);
float light = smoothstep(-0.075, 0.9, mu);
float diffuse = saturate(dot(mapped, L));
float waterSignal = dot(Day, float3(0.10, 0.42, 0.48));
float3 water = lerp(Day * float3(0.85, 1.18, 0.70),
                    waterSignal * float3(0.18, 0.66, 1.06), 0.78);
float3 color = lerp(Day, water * OceanGain, ocean);
float3 day = color * (0.024 + DayGain * (0.48 * light + 0.49 * diffuse));
float3 H = normalize(L + V);
float fresnel = 0.025 + 0.28 * pow(1.0 - saturate(dot(N, V)), 5.0);
float glint = WaterGlint * ocean * light * fresnel * pow(saturate(dot(N, H)), 42.0);
float3 city = Night * NightGain * (1.0 - smoothstep(-0.18, 0.02, mu));
return day + glint * float3(0.87, 0.95, 1.0) + city;
