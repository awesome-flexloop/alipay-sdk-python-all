#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountInfoDTO(AlipayModel):
    ceiling_amount: Optional[Amount] = None
    discount: Optional[str] = None
    floor_amount: Optional[Amount] = None
    origin_amount: Optional[Amount] = None
