#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentSendRule(AlipayModel):
    allow_repeat_send: Optional[str] = None
    min_cost: Optional[str] = None
    send_budget: Optional[str] = None
    send_num: Optional[str] = None
