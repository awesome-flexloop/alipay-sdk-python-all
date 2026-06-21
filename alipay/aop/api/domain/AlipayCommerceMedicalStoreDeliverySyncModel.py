#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryPointDTO import DeliveryPointDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalStoreDeliverySyncModel(AlipayModel):
    delivery_area_list: Optional[List[DeliveryPointDTO]] = None
    store_code: Optional[str] = None
