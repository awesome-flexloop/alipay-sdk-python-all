#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DTAgentChatContent import DTAgentChatContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DTAgentChatResult(AlipayModel):
    chat_contents: Optional[List[DTAgentChatContent]] = None
    chat_message_id: Optional[str] = None
