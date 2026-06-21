#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NDeliveryMerchantInfos import NDeliveryMerchantInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeliveryMerchantRule(AlipayModel):
    n_delivery_merchant_infos: Optional[List[NDeliveryMerchantInfos]] = None
    n_delivery_merchant_mode: Optional[str] = None
