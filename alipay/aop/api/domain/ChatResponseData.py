#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChatUsage import ChatUsage
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatResponseData(AlipayModel):
    agent_id: Optional[str] = None
    agent_version: Optional[str] = None
    bot_id: Optional[str] = None
    bot_version: Optional[str] = None
    business_data: Optional[str] = None
    chat_id: Optional[str] = None
    completed_time: Optional[str] = None
    content: Optional[str] = None
    content_type: Optional[str] = None
    conversation_id: Optional[str] = None
    created_time: Optional[str] = None
    last_error: Optional[str] = None
    message_id: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    updated_time: Optional[str] = None
    usage: Optional[ChatUsage] = None
