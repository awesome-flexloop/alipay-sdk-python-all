#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignUserAssetQueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scope: Optional[str] = None
    shop_id: Optional[str] = None
