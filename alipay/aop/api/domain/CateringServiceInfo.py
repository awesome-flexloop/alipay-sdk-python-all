#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringServiceInfo(AlipayModel):
    service_sub_type: Optional[str] = None
    shop_id: Optional[str] = None
    store_address: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
