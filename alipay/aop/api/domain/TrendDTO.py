#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrendDTO(AlipayModel):
    amount: Optional[str] = None
    averagePrice: Optional[str] = None
    date: Optional[str] = None
    iopv: Optional[str] = None
    price: Optional[str] = None
    snapshot_date: Optional[str] = None
    volume: Optional[str] = None
