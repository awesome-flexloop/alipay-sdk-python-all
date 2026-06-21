#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignGroupBatchqueryModel(AlipayModel):
    bid_type: Optional[str] = None
    charge_type: Optional[str] = None
    current: Optional[str] = None
    first_market_target_code: Optional[str] = None
    group_status_list: Optional[str] = None
    market_target_code: Optional[str] = None
    page_size: Optional[str] = None
    plan_id: Optional[str] = None
    principal_tag: Optional[str] = None
    scene_code: Optional[str] = None
    search_keywords: Optional[str] = None
