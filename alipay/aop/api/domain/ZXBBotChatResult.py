#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZXBBotChatResult(AlipayModel):
    answer: Optional[str] = None
    channel: Optional[str] = None
    success: Optional[str] = None
