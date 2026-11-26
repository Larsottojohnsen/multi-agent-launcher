"""Profile-list validation and additive upgrades shared by setup and launch."""

DEFAULT_PROFILES = ["Profile 1", "Profile 2", "Profile 3"]


def validate_profiles(profiles):
    if (
        not isinstance(profiles, list)
        or not profiles
        or any(not isinstance(name, str) or not name.strip() for name in profiles)
        or len({name.casefold() for name in profiles}) != len(profiles)
    ):
        raise ValueError("Choose one or more distinct, nonempty profile names.")
    return profiles


def resolve_profiles(previous, names=None, count=None, additional=None):
    if names is not None:
        return validate_profiles(list(names))
    profiles = list(validate_profiles(previous.get("profiles", DEFAULT_PROFILES)))
    if additional is not None:
        return validate_profiles(profiles + list(additional))
    if count is None:
        return profiles
    if count < 1:
        raise ValueError("--count must be at least 1.")
    profiles = profiles[:count]
    existing = {name.casefold() for name in profiles}
    number = len(profiles) + 1
    while len(profiles) < count:
        name = f"Profile {number}"
        if name.casefold() not in existing:
            profiles.append(name)
            existing.add(name.casefold())
        number += 1
    return profiles
