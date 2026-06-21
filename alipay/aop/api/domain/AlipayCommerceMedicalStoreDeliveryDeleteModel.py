#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalStoreDeliveryDeleteModel(AlipayModel):
    app_delivery_code: Optional[str] = None
    store_code: Optional[str] = None
