#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NbConversation(AlipayModel):
    agent_id: Optional[str] = None
    create_time: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    outer_user_id: Optional[str] = None
