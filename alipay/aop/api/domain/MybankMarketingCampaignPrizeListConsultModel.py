#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankMarketingCampaignPrizeListConsultModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_amt: Optional[str] = None
    biz_context: Optional[str] = None
    biz_id: Optional[str] = None
    channel: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    product_code: Optional[str] = None
    type_list: Optional[str] = None
