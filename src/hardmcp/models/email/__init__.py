"""Email domain models."""

from hardmcp.models.email.attachment import Attachment
from hardmcp.models.email.draft import Draft
from hardmcp.models.email.filter_rule import FilterRule
from hardmcp.models.email.folder import Folder
from hardmcp.models.email.message import Message
from hardmcp.models.email.profile import Profile
from hardmcp.models.email.thread import Thread

__all__ = [
    "Folder",
    "Message",
    "Draft",
    "Thread",
    "Attachment",
    "FilterRule",
    "Profile",
]
