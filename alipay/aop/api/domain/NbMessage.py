#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NbMessage(AlipayModel):
    agent_id: Optional[str] = None
    answer: Optional[str] = None
    conversation_id: Optional[str] = None
    create_time: Optional[str] = None
    id: Optional[str] = None
    inputs: Optional[str] = None
    media_type: Optional[str] = None
    query: Optional[str] = None
    related_questions: Optional[str] = None
    request_id: Optional[str] = None
    status: Optional[str] = None
