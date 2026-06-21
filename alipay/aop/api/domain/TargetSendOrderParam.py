#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TargetSendOrderParam(AlipayModel):
    camp_order_id: Optional[str] = None
    interest_id: Optional[str] = None
    send_order_id: Optional[str] = None
