#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceItembookingBatchqueryModel(AlipayModel):
    item_code: Optional[str] = None
    room_id: Optional[str] = None
    service_id: Optional[str] = None
    sku_code: Optional[str] = None
    technician_id: Optional[str] = None
