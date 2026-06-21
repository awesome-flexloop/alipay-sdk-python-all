#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTourVoucherRefundModel(AlipayModel):
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_refund_id: Optional[str] = None
    out_voucher_list: Optional[str] = None
    refund: Optional[str] = None
    refund_reason: Optional[str] = None
    user_id: Optional[str] = None
