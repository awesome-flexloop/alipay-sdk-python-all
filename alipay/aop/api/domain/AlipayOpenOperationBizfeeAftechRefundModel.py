#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationBizfeeAftechRefundModel(AlipayModel):
    app_name: Optional[str] = None
    currency: Optional[str] = None
    fee_order_no: Optional[str] = None
    gmt_service: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_no: Optional[str] = None
    tnt_inst_id: Optional[str] = None
