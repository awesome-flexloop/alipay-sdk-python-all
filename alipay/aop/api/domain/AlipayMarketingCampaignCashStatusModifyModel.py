#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignCashStatusModifyModel(AlipayModel):
    camp_status: Optional[str] = None
    crowd_no: Optional[str] = None
