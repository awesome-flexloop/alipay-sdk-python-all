#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignPromotionactivityCustomerReceiveModel(AlipayModel):
    activity_id: Optional[str] = None
    apdid: Optional[str] = None
    client_ip: Optional[str] = None
    merchant_pid: Optional[str] = None
    out_biz_no: Optional[str] = None
