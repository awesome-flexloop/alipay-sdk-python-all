#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignUnicardExcodeCreateModel(AlipayModel):
    card_template_id: Optional[str] = None
    city_code: Optional[str] = None
    out_biz_no: Optional[str] = None
