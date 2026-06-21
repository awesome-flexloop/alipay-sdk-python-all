#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatMessage(AlipayModel):
    message_content: Optional[str] = None
    message_type: Optional[str] = None
    send_time: Optional[str] = None
    user_name: Optional[str] = None
    user_type: Optional[str] = None
