// Integrate an exponential density profile along the visible segment of the ray.
// All distances are in units of the ground radius so a uniform actor scale is safe.
float groundRadius = length(Pws - Center) * GroundFraction;
float3 start = (Pws - Center) / groundRadius;
float3 ray = normalize(Pws);
float3 L = normalize(SunDirection);
float closest = -dot(start, ray);
float impactSq = max(0.0, dot(start, start) - closest * closest);
float lengthInAir = 2.0 * closest;
if (impactSq < 1.0)
{
    lengthInAir = closest - sqrt(1.0 - impactSq);
}
float stepLength = max(0.0, lengthInAir) / 12.0;
float optical = 0.0;
[unroll] for (int i = 0; i < 12; ++i)
{
    float3 pos = start + ray * (i + 0.5) * stepLength;
    float altitude = max(0.0, length(pos) - 1.0);
    float mu = dot(normalize(pos), L);
    float sun = smoothstep(-0.14, 0.40, mu);
    optical += exp(-altitude / ScaleHeight) * sun;
}
float angle = dot(ray, L);
float phase = 0.74 + 0.26 * angle * angle;
return Scattering * (optical * stepLength) * Intensity * phase;
