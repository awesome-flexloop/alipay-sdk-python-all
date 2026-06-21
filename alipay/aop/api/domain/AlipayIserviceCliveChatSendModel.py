#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCliveChatSendModel(AlipayModel):
    content: Optional[str] = None
    content_type: Optional[str] = None
    conversation_id: Optional[str] = None
    message_type_code: Optional[str] = None
    msg_id: Optional[str] = None
    reference_message_id: Optional[str] = None
    src: Optional[str] = None
    visitor_id: Optional[str] = None
    visitor_name: Optional[str] = None
    visitor_token: Optional[str] = None
    visitor_type: Optional[str] = None
