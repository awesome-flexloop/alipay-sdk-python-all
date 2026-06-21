#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointPrizeInfo(AlipayModel):
    end_time: Optional[str] = None
    exchange_point: Optional[str] = None
    intro: Optional[str] = None
    pic_url: Optional[str] = None
    prize_name: Optional[str] = None
    prize_no: Optional[str] = None
    prize_type: Optional[str] = None
    start_time: Optional[str] = None
    stock: Optional[str] = None
