#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftSkuCampaignCreateModel(AlipayModel):
    camp_biz_type: Optional[str] = None
    camp_name: Optional[str] = None
    end_time: Optional[str] = None
    group_id: Optional[str] = None
    sku_id: Optional[str] = None
    start_time: Optional[str] = None
