#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemInstallmentInfoDTO(AlipayModel):
    period_max_price: Optional[str] = None
    period_num: Optional[str] = None
    period_price: Optional[str] = None
