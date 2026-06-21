#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAuthTokenGetModel(AlipayModel):
    auth_code: Optional[str] = None
    fulfillment_id: Optional[str] = None
    scene_type: Optional[str] = None
    trade_order_id: Optional[str] = None
