#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreVO(AlipayModel):
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    store_code: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    store_phone: Optional[str] = None
