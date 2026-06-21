#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryAgencyMerchantInfo import DeliveryAgencyMerchantInfo
from alipay.aop.api.domain.DeliveryConfig import DeliveryConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityDeliveryStopModel(AlipayModel):
    belong_merchant_info: Optional[DeliveryAgencyMerchantInfo] = None
    delivery_config_list: Optional[List[DeliveryConfig]] = None
    delivery_id: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
