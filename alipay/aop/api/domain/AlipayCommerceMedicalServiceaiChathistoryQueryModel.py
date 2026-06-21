#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalServiceaiChathistoryQueryModel(AlipayModel):
    agent_id: Optional[str] = None
    chat_id: Optional[str] = None
    latest_time: Optional[str] = None
    open_id: Optional[str] = None
    page_size: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
