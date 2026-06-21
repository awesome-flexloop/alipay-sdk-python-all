#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LlmChatHistoryVO(AlipayModel):
    agent_id: Optional[str] = None
    biz_info: Optional[str] = None
    chat_id: Optional[str] = None
    chat_type: Optional[str] = None
    content: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    query_type: Optional[str] = None
    session_id: Optional[str] = None
    template_data: Optional[str] = None
    template_id: Optional[str] = None
    template_type: Optional[str] = None
    time: Optional[str] = None
    user_id: Optional[str] = None
