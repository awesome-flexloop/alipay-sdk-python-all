#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndustryTradeSettleDetail import IndustryTradeSettleDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryTradeSettleInfo(AlipayModel):
    trade_settle_detail_list: Optional[List[IndustryTradeSettleDetail]] = None
    trade_unsettled_amount: Optional[str] = None
