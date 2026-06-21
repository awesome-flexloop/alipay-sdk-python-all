#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseResourcepackageItempackageConsultModel(AlipayModel):
    biz_app_id: Optional[str] = None
    commodity_code: Optional[str] = None
    coupon_codes: Optional[str] = None
    effective_period_num: Optional[str] = None
    effective_period_type: Optional[str] = None
    purchase_number: Optional[str] = None
    spec_code: Optional[str] = None
