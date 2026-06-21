#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantCbuorderChangeSyncModel(AlipayModel):
    biz_source: Optional[str] = None
    change_data: Optional[str] = None
    change_time: Optional[str] = None
    order_id: Optional[str] = None
