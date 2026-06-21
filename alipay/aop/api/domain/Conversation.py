#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Conversation(AlipayModel):
    content: Optional[str] = None
    create_time: Optional[str] = None
    role: Optional[str] = None
