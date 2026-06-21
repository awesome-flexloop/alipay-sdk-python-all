#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryAIChatSessionConfigRequest(AlipayModel):
    need_agent_content: Optional[str] = None
    need_agent_info: Optional[str] = None
    need_customer_like: Optional[str] = None
    need_guess_question: Optional[str] = None
    need_welcome_message: Optional[str] = None
