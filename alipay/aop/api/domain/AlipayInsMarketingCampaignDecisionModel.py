#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingCampaignDecisionModel(AlipayModel):
    business_type: Optional[str] = None
    market_types: Optional[str] = None
    mkt_obj_id: Optional[str] = None
    mkt_obj_type: Optional[str] = None
    request_id: Optional[str] = None
