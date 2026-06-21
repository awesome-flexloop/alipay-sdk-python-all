#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDeliveryAgencyMerchantInfo import IotDeliveryAgencyMerchantInfo
from alipay.aop.api.domain.IotDeliveryBaseInfo import IotDeliveryBaseInfo
from alipay.aop.api.domain.IotDeliveryPlayConfig import IotDeliveryPlayConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityIotdeliveryCreateModel(AlipayModel):
    belong_merchant_info: Optional[IotDeliveryAgencyMerchantInfo] = None
    delivery_base_info: Optional[IotDeliveryBaseInfo] = None
    delivery_booth_code: Optional[str] = None
    delivery_play_config: Optional[IotDeliveryPlayConfig] = None
    out_biz_no: Optional[str] = None
