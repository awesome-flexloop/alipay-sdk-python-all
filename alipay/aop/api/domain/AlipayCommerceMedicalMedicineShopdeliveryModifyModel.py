#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalShopDeliveryInfo import MedicalShopDeliveryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedicineShopdeliveryModifyModel(AlipayModel):
    delivery_info: Optional[List[MedicalShopDeliveryInfo]] = None
    out_store_id: Optional[str] = None
    shop_id: Optional[str] = None
