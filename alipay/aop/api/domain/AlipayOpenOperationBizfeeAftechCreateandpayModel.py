#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationBizfeeAftechCreateandpayModel(AlipayModel):
    app_name: Optional[str] = None
    currency: Optional[str] = None
    customer: Optional[str] = None
    gmt_service: Optional[str] = None
    inst_code: Optional[str] = None
    order_amount: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    properties: Optional[str] = None
    refundable_amount: Optional[str] = None
    tnt_inst_id: Optional[str] = None
