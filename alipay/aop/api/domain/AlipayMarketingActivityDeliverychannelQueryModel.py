#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryAgencyMerchantInfo import DeliveryAgencyMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityDeliverychannelQueryModel(AlipayModel):
    belong_merchant_info: Optional[DeliveryAgencyMerchantInfo] = None
    booth_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
