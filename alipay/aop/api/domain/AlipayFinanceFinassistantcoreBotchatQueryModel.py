#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinanceFinassistantcoreBotchatQueryModel(AlipayModel):
    chat: Optional[str] = None
    question: Optional[str] = None
    session_id: Optional[str] = None
    user_type: Optional[str] = None
