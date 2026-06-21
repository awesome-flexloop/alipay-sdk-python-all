#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayInstEquitySendResult(AlipayModel):
    campaign_id: Optional[str] = None
    code: Optional[str] = None
    msg: Optional[str] = None
    send_order_id: Optional[str] = None
