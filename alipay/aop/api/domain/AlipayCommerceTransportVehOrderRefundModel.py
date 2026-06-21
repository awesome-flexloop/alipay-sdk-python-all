#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubOrderRefundRequest import SubOrderRefundRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehOrderRefundModel(AlipayModel):
    alipay_order_no: Optional[str] = None
    open_id: Optional[str] = None
    order_type: Optional[str] = None
    out_request_no: Optional[str] = None
    refund_reason: Optional[str] = None
    sub_order_refund_list: Optional[List[SubOrderRefundRequest]] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
