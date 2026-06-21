#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentUnit import ContentUnit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StreamMessage(AlipayModel):
    api_chat_id: Optional[str] = None
    chat_id: Optional[str] = None
    contents: Optional[List[ContentUnit]] = None
    create_time: Optional[str] = None
    intention: Optional[str] = None
    msg_id: Optional[str] = None
    org_id: Optional[str] = None
    reply_cmd: Optional[str] = None
    session_id: Optional[str] = None
    turn: Optional[str] = None
