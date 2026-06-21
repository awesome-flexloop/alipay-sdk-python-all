#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeliveryMerchantInfoDTO import DeliveryMerchantInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsInfoDTO(AlipayModel):
    delivery_end_time: Optional[str] = None
    delivery_merchant_info: Optional[DeliveryMerchantInfoDTO] = None
    delivery_start_time: Optional[str] = None
    delivery_time: Optional[str] = None
    delivery_type: Optional[str] = None
