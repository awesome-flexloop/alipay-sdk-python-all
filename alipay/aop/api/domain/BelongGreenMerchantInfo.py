#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BelongGreenMerchantInfo(AlipayModel):
    business_type: Optional[str] = None
    merchant_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
