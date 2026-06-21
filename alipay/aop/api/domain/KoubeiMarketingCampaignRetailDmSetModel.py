#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignRetailDmSetModel(AlipayModel):
    campaign_end_time: Optional[str] = None
    content_id: Optional[str] = None
    operate_type: Optional[str] = None
