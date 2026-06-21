#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntelligentPromoEffect(AlipayModel):
    avg_prize_increase: Optional[str] = None
    cost: Optional[str] = None
    current_total_amount: Optional[str] = None
    effect_id: Optional[str] = None
    gmt_from: Optional[str] = None
    gmt_to: Optional[str] = None
    gmv: Optional[str] = None
    remain_stock_num: Optional[str] = None
    repay_rate_increase: Optional[str] = None
    send_count_increase: Optional[str] = None
    take_count: Optional[str] = None
    type: Optional[str] = None
    use_count: Optional[str] = None
