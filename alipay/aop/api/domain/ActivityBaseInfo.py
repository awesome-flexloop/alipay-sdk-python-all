#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BelongMerchantInfo import BelongMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityBaseInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_operation_status: Optional[str] = None
    activity_product_type: Optional[str] = None
    activity_status: Optional[str] = None
    belong_merchant_info: Optional[BelongMerchantInfo] = None
    code_mode: Optional[str] = None
    out_activity_id: Optional[str] = None
