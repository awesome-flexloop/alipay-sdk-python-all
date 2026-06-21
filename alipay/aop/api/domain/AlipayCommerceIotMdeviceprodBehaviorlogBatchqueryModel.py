#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMdeviceprodBehaviorlogBatchqueryModel(AlipayModel):
    behavior_type: Optional[str] = None
    device_sn: Optional[str] = None
    imei: Optional[str] = None
    item_id: Optional[str] = None
