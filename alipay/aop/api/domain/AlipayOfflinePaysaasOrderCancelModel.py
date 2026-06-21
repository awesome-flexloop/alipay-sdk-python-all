#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflinePaysaasOrderCancelModel(AlipayModel):
    biz_tid: Optional[str] = None
    isv_out_order_no: Optional[str] = None
    merchant_type: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
