#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrendItemDTO import TrendItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrendDataDTO(AlipayModel):
    channel_exchange: Optional[str] = None
    items: Optional[List[TrendItemDTO]] = None
    symbol: Optional[str] = None
