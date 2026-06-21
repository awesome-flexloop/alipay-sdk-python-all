#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignPrizepoolPrizeQueryModel(AlipayModel):
    camp_id: Optional[str] = None
    pool_id: Optional[str] = None
    prize_id: Optional[str] = None
