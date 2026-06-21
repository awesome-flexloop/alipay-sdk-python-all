#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenChatContent import OpenChatContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReplyChatContent(AlipayModel):
    chat_id: Optional[str] = None
    content: Optional[OpenChatContent] = None
    content_type: Optional[str] = None
    context: Optional[str] = None
    role_type: Optional[str] = None
    session_id: Optional[str] = None
    unit_id: Optional[str] = None
