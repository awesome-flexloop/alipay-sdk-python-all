#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserServiceCardConsultModel(AlipayModel):
    context: Optional[str] = None
    context_id: Optional[str] = None
    intent: Optional[str] = None
    message_id: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    user_id: Optional[str] = None
