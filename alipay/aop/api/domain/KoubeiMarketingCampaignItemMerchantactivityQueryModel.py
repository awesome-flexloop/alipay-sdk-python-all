#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignItemMerchantactivityQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    external_unique_id: Optional[str] = None
