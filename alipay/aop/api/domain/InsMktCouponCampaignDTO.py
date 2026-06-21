#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsMktCouponCampaignDTO(AlipayModel):
    campaign_end_time: Optional[str] = None
    campaign_id: Optional[str] = None
    campaign_memo: Optional[str] = None
    campaign_name: Optional[str] = None
    campaign_start_time: Optional[str] = None
    coupon_type: Optional[str] = None
    coupon_upper_value: Optional[str] = None
    coupon_value: Optional[str] = None
