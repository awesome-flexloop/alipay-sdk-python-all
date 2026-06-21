#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeDetail(AlipayModel):
    gmt_time: Optional[str] = None
    out_prize_id: Optional[str] = None
    price: Optional[str] = None
    prize_id: Optional[str] = None
