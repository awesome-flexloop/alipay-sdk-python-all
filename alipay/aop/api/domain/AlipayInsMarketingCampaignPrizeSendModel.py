#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsMktFactorDTO import InsMktFactorDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingCampaignPrizeSendModel(AlipayModel):
    account_id: Optional[str] = None
    account_type: Optional[str] = None
    campaign_id: Optional[str] = None
    factors: Optional[List[InsMktFactorDTO]] = None
    out_biz_no: Optional[str] = None
    request_id: Optional[str] = None
