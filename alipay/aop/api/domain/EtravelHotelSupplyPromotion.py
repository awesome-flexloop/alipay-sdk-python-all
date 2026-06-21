#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtravelHotelSupplyPromotion(AlipayModel):
    desc: Optional[str] = None
    discount_type: Optional[str] = None
    tag: Optional[str] = None
    tag_code: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None
