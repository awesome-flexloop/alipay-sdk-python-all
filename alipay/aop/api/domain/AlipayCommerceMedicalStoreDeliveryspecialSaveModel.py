#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Delivery import Delivery
from alipay.aop.api.domain.EffectivePeriodDTO import EffectivePeriodDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalStoreDeliveryspecialSaveModel(AlipayModel):
    delivery_area: Optional[Delivery] = None
    delivery_time: Optional[EffectivePeriodDTO] = None
    store_code: Optional[str] = None
