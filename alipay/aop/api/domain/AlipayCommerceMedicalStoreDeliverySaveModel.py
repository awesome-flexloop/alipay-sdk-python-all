#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Delivery import Delivery
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalStoreDeliverySaveModel(AlipayModel):
    delivery_area: Optional[Delivery] = None
    store_code: Optional[str] = None
