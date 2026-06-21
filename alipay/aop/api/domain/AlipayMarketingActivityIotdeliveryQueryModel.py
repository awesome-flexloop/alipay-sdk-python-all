#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDeliveryAgencyMerchantInfo import IotDeliveryAgencyMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityIotdeliveryQueryModel(AlipayModel):
    belong_merchant_info: Optional[IotDeliveryAgencyMerchantInfo] = None
    delivery_id: Optional[str] = None
    out_biz_no: Optional[str] = None
