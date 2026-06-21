#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CountControlConfig import CountControlConfig
from alipay.aop.api.domain.PrizePriceStrategy import PrizePriceStrategy
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignPrizepoolPrizeCreateModel(AlipayModel):
    budget_amount: Optional[str] = None
    budget_type: Optional[str] = None
    count_control_config: Optional[List[CountControlConfig]] = None
    ext_properties: Optional[str] = None
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    modulus: Optional[str] = None
    out_biz_id: Optional[str] = None
    owner: Optional[str] = None
    pool_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_price_strategy: Optional[PrizePriceStrategy] = None
    prize_sub_type: Optional[str] = None
    prize_type: Optional[str] = None
    source: Optional[str] = None
    template_id: Optional[str] = None
