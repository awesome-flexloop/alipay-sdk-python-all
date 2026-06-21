#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeBaseInfo(AlipayModel):
    fix_price: Optional[str] = None
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    modulus: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None
