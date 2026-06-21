#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IntelligentGuideTradeDetail import IntelligentGuideTradeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntelligentGuideTradeInfo(AlipayModel):
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    trade_details: Optional[List[IntelligentGuideTradeDetail]] = None
