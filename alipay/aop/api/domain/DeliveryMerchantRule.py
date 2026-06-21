#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryMerchantInfo import DeliveryMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryMerchantRule(AlipayModel):
    brand_id_list: Optional[str] = None
    delivery_merchant_infos: Optional[List[DeliveryMerchantInfo]] = None
    delivery_merchant_mode: Optional[str] = None
