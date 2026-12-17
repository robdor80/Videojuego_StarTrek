#pragma once

#include <array>
#include <charconv>
#include <cmath>
#include <optional>
#include <string>
#include <string_view>

namespace trek::f06 {
enum class Availability { known, unknown, absent, unobservable };
enum class Unit { kelvin, delta_kelvin, celsius, delta_celsius, bar, kilopascal,
                  au, kilometre, metre, metre_per_second, kilometre_per_second,
                  kilometre_per_hour, kilogram, tonne, qa_energy, qa_effect };

template<Unit U>
class Quantity {
public:
    static Quantity known(double value) {
        if (!std::isfinite(value)) return missing(Availability::unknown);
        return Quantity{Availability::known, value};
    }
    static Quantity missing(Availability status) {
        return Quantity{status == Availability::known ? Availability::unknown : status, std::nullopt};
    }
    Availability status() const { return status_; }
    std::optional<double> value() const { return value_; }
private:
    Quantity(Availability status, std::optional<double> value) : status_{status}, value_{value} {}
    Availability status_;
    std::optional<double> value_;
};

namespace detail {
template<Unit To, Unit From>
    requires (To != Unit::qa_energy && To != Unit::qa_effect &&
              From != Unit::qa_energy && From != Unit::qa_effect)
Quantity<To> convert(Quantity<From> quantity, double scale, double offset = 0) {
    if (const auto value = quantity.value()) return Quantity<To>::known(*value * scale + offset);
    return Quantity<To>::missing(quantity.status());
}

} // namespace detail

inline auto celsius(Quantity<Unit::kelvin> q) { return detail::convert<Unit::celsius>(q, 1, -273.15); }
inline auto delta_celsius(Quantity<Unit::delta_kelvin> q) { return detail::convert<Unit::delta_celsius>(q, 1); }
inline auto kilopascal(Quantity<Unit::bar> q) { return detail::convert<Unit::kilopascal>(q, 100); }
inline auto kilometres(Quantity<Unit::au> q) { return detail::convert<Unit::kilometre>(q, 149597870.7); }
inline auto kilometres(Quantity<Unit::metre> q) { return detail::convert<Unit::kilometre>(q, 0.001); }
inline auto kilometres_per_second(Quantity<Unit::metre_per_second> q) {
    return detail::convert<Unit::kilometre_per_second>(q, 0.001);
}
inline auto kilometres_per_hour(Quantity<Unit::metre_per_second> q) {
    return detail::convert<Unit::kilometre_per_hour>(q, 3.6);
}
inline auto tonnes(Quantity<Unit::kilogram> q) { return detail::convert<Unit::tonne>(q, 0.001); }

inline std::string metric_text(double value, int decimals, std::string_view symbol) {
    std::array<char, 384> buffer{};
    if (!std::isfinite(value) || decimals < 0 || decimals > 9) return {};
    const auto result = std::to_chars(buffer.data(), buffer.data() + buffer.size(), value,
                                      std::chars_format::fixed, decimals);
    if (result.ec != std::errc{}) return {};
    std::string_view raw(buffer.data(), static_cast<std::size_t>(result.ptr - buffer.data()));
    bool negative = raw.front() == '-';
    if (negative) raw.remove_prefix(1);
    const auto dot = raw.find('.');
    const auto integer = raw.substr(0, dot);
    std::string out;
    if (negative && raw.find_first_not_of("0.") != std::string_view::npos) out += '-';
    for (std::size_t i = 0; i < integer.size(); ++i) {
        if (i && (integer.size() - i) % 3 == 0) out += ' ';
        out += integer[i];
    }
    if (dot != std::string_view::npos) {
        out += ',';
        out += raw.substr(dot + 1);
    }
    out += ' ';
    out += symbol;
    return out;
}
} // namespace trek::f06
