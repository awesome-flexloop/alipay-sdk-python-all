#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrendDTO import TrendDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjTrendDTO(AlipayModel):
    symbol: Optional[str] = None
    trend_list: Optional[List[TrendDTO]] = None
