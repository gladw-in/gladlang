"""Visibility errors – explain why a private or protected method cannot be called."""


def method_visibility_message(visibility, method_name, defining_class):
    owner = getattr(defining_class, "name", "the class")
    if visibility == "PRIVATE":
        return (
            f"Cannot access private method '{method_name}' declared in '{owner}'; "
            f"only code inside '{owner}' can call it"
        )

    return (
        f"Cannot access protected method '{method_name}' declared in '{owner}'; "
        f"only '{owner}' and its subclasses can call it"
    )
