#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignSelfVoucherQueryModel(AlipayModel):
    scene_code: Optional[str] = None
    voucher_id: Optional[str] = None
