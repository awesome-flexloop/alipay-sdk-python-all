#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsMktCouponConfigDTO import InsMktCouponConfigDTO
from alipay.aop.api.domain.InsMktObjectDTO import InsMktObjectDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsMktCampaignDTO(AlipayModel):
    campaign_id: Optional[str] = None
    circulation: Optional[str] = None
    coupon_config: Optional[InsMktCouponConfigDTO] = None
    end_time: Optional[str] = None
    memo: Optional[str] = None
    mkt_objects: Optional[List[InsMktObjectDTO]] = None
    name: Optional[str] = None
    send_algorithm: Optional[str] = None
    send_frqnc_type: Optional[str] = None
    send_frqnc_value: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
