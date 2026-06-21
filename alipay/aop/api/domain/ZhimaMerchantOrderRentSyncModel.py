#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantOrderRentSyncModel(AlipayModel):
    out_order_no: Optional[str] = None
    out_trans_no: Optional[str] = None
    overdue_time: Optional[str] = None
    product_code: Optional[str] = None
    sync_type: Optional[str] = None
    zm_order_no: Optional[str] = None
