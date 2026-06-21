#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIsvDeviceBindModel(AlipayModel):
    biz_type: Optional[str] = None
    device_sn: Optional[str] = None
    item_id: Optional[str] = None
    memo: Optional[str] = None
    order_no: Optional[str] = None
    shop_id: Optional[str] = None
    supplier_no: Optional[str] = None
