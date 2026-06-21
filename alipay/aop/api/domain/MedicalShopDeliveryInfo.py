#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalShopDeliveryPoint import MedicalShopDeliveryPoint
from alipay.aop.api.domain.MedicalShopDeliverySpecialTimePrice import MedicalShopDeliverySpecialTimePrice
from alipay.aop.api.domain.MedicalShopTimePeriod import MedicalShopTimePeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalShopDeliveryInfo(AlipayModel):
    delivery_area: Optional[List[MedicalShopDeliveryPoint]] = None
    delivery_area_type: Optional[str] = None
    delivery_fee: Optional[str] = None
    delivery_radius: Optional[str] = None
    effective_period: Optional[List[MedicalShopTimePeriod]] = None
    start_price: Optional[str] = None
    time_ext_fee: Optional[List[MedicalShopDeliverySpecialTimePrice]] = None
    time_ext_price: Optional[List[MedicalShopDeliverySpecialTimePrice]] = None
