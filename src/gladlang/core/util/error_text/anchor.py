"""Error anchoring – move an error's position onto a node."""


def anchor_error(error, node):
    if node is not None:
        error.position_start = node.position_start
        error.position_end = node.position_end
