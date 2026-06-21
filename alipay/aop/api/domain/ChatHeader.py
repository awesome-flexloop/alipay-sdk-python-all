#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChatReference import ChatReference
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatHeader(AlipayModel):
    biz_trans_data: Optional[str] = None
    question: Optional[str] = None
    references: Optional[List[ChatReference]] = None
    related_questions: Optional[str] = None
    request_id: Optional[str] = None
