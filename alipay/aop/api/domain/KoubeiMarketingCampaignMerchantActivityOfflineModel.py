#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignMerchantActivityOfflineModel(AlipayModel):
    activity_id: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    operator_type: Optional[str] = None
    out_request_no: Optional[str] = None
