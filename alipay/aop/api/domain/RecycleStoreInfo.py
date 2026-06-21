#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleStoreInfo(AlipayModel):
    address: Optional[str] = None
    best_time: Optional[str] = None
    memo: Optional[str] = None
    mobile: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
