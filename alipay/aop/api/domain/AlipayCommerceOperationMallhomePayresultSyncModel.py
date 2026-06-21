#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationMallhomePayresultSyncModel(AlipayModel):
    barcode: Optional[str] = None
    order_status: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_channel: Optional[str] = None
