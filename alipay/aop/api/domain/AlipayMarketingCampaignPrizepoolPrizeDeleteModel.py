#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignPrizepoolPrizeDeleteModel(AlipayModel):
    out_biz_id: Optional[str] = None
    pool_id: Optional[str] = None
    prize_id: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
