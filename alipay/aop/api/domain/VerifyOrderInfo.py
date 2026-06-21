#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifyOrderInfo(AlipayModel):
    channel: Optional[str] = None
    os_type: Optional[str] = None
    terminal_type: Optional[str] = None
