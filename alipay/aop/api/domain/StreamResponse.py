#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AIStreamContent import AIStreamContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StreamResponse(AlipayModel):
    agent_id: Optional[str] = None
    biz_info: Optional[str] = None
    chat_id: Optional[str] = None
    contents: Optional[List[AIStreamContent]] = None
    out_biz_content: Optional[str] = None
    session_id: Optional[str] = None
    show_contents: Optional[str] = None
    turn: Optional[str] = None
