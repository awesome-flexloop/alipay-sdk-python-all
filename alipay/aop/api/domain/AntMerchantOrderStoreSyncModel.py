#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantOrderStoreSyncModel(AlipayModel):
    description: Optional[str] = None
    event_type: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene: Optional[str] = None
    store_open_id: Optional[str] = None
