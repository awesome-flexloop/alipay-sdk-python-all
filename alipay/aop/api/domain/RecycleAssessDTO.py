#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleMerchantInfo import RecycleMerchantInfo
from alipay.aop.api.domain.RecyclePriceInfo import RecyclePriceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAssessDTO(AlipayModel):
    estimate_bill_id: Optional[str] = None
    estimate_result_id: Optional[str] = None
    merchant_info: Optional[RecycleMerchantInfo] = None
    price_info_list: Optional[List[RecyclePriceInfo]] = None
    price_type: Optional[str] = None
