#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BotAnswer import BotAnswer
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BotChatLog(AlipayModel):
    answer: Optional[BotAnswer] = None
    ask_time: Optional[str] = None
    chat_id: Optional[str] = None
    query: Optional[str] = None
    session_id: Optional[str] = None
    vote_type: Optional[str] = None
