#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NDeliveryMerchantRule import NDeliveryMerchantRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeliveryTargetRule(AlipayModel):
    n_delivery_device_id: Optional[str] = None
    n_delivery_merchant_rule: Optional[NDeliveryMerchantRule] = None
