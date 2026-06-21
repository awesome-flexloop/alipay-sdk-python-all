#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceItembookingUnbindModel(AlipayModel):
    item_code: Optional[str] = None
    room_ids: Optional[str] = None
    service_ids: Optional[str] = None
    sku_code: Optional[str] = None
    technician_ids: Optional[str] = None
