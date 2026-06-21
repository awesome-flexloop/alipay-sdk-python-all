#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StarUidAmountRatioDTO import StarUidAmountRatioDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RealAmountRatioIncentiveRule(AlipayModel):
    amount_min: Optional[str] = None
    default_ratio: Optional[str] = None
    isv_ratio: Optional[str] = None
    max_amount: Optional[str] = None
    max_count: Optional[str] = None
    reward_channel: Optional[str] = None
    star_uid_list: Optional[List[StarUidAmountRatioDTO]] = None
    trade_app_id: Optional[str] = None
