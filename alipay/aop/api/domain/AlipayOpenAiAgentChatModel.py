#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChatPayload import ChatPayload
from alipay.aop.api.domain.ChatSpecifications import ChatSpecifications
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAiAgentChatModel(AlipayModel):
    chat_payload: Optional[ChatPayload] = None
    ext_params: Optional[str] = None
    initiator_id: Optional[str] = None
    initiator_open_id: Optional[str] = None
    initiator_type: Optional[str] = None
    session_id: Optional[str] = None
    specifications: Optional[ChatSpecifications] = None
