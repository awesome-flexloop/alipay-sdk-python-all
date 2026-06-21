#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayInfoDTO(AlipayModel):
    disable_pay_channels: Optional[str] = None
    enable_pay_channels: Optional[str] = None
    payment_biz_type: Optional[str] = None
    payment_method: Optional[str] = None
