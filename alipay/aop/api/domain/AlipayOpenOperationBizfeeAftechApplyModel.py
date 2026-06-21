#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationBizfeeAftechApplyModel(AlipayModel):
    app_name: Optional[str] = None
    ar_no: Optional[str] = None
    biz_no: Optional[str] = None
    customer: Optional[str] = None
    fee_amount: Optional[str] = None
    fee_currency: Optional[str] = None
    gmt_charge: Optional[str] = None
    gmt_receive: Optional[str] = None
    gmt_service: Optional[str] = None
    op_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    properties: Optional[str] = None
    service_amount: Optional[str] = None
    settle_period: Optional[str] = None
    settle_postponed_time: Optional[str] = None
    settle_type: Optional[str] = None
    tnt_inst_id: Optional[str] = None
