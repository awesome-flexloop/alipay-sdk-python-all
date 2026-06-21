#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IoTBPaaSKeyValue import IoTBPaaSKeyValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IoTBPaaSMerchantOrderItemInfo(AlipayModel):
    attrs: Optional[List[IoTBPaaSKeyValue]] = None
    item_name: Optional[str] = None
    item_num: Optional[str] = None
    item_price: Optional[str] = None
    specs: Optional[List[IoTBPaaSKeyValue]] = None
