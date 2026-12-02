// Project the camera ray, keeping the panorama at optical infinity.
float3 ray = normalize(Pws);
float3 dir = float3(dot(ray, Forward), dot(ray, Right), dot(ray, Up));
float2 uv = float2(atan2(dir.y, dir.x) * (0.5 / PI) + 0.5,
                   acos(clamp(dir.z, -1.0, 1.0)) / PI);
float2 dx = ddx(uv);
float2 dy = ddy(uv);
// Take the short derivative across the longitude seam before selecting mips.
dx.x -= round(dx.x);
dy.x -= round(dy.x);
float3 radiance = Texture2DSampleGrad(Panorama, PanoramaSampler, uv, dx, dy).rgb * Gain;
// Preserve dim detail and limit bright stars before the fixed scene tonemapper.
return radiance / (1.0 + max(radiance.r, max(radiance.g, radiance.b)));
