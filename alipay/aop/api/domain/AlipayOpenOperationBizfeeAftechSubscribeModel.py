#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationBizfeeAftechSubscribeModel(AlipayModel):
    app_name: Optional[str] = None
    ar_no: Optional[str] = None
    customer: Optional[str] = None
    fee_amount: Optional[str] = None
    fee_currency: Optional[str] = None
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_service: Optional[str] = None
    inst_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    pkg_type: Optional[str] = None
    product_code: Optional[str] = None
    properties: Optional[str] = None
    rel_order_no: Optional[str] = None
    service_amount: Optional[str] = None
    tnt_inst_id: Optional[str] = None
