"""Visibility check for method access: PRIVATE and PROTECTED rules."""

from gladlang.core.errors import RuntimeError
from gladlang.core.util.error_text import method_visibility_message


class ClassGetAttributeMethodVisibility:
    __slots__ = ()

    def _check_method_visibility(self, method, method_name, name_token, context):
        visibility = method.visibility
        defining_class = method.defining_class

        if visibility == "PRIVATE" and (
            not context or context.active_class != defining_class
        ):
            return RuntimeError(
                name_token.position_start,
                name_token.position_end,
                method_visibility_message("PRIVATE", method_name, defining_class),
                context,
            )

        if visibility == "PROTECTED":
            allowed = False
            if context and context.active_class:
                if (
                    defining_class in context.active_class.mro
                    or context.active_class in defining_class.mro
                ):
                    allowed = True

            if not allowed:
                return RuntimeError(
                    name_token.position_start,
                    name_token.position_end,
                    method_visibility_message("PROTECTED", method_name, defining_class),
                    context,
                )

        return None
