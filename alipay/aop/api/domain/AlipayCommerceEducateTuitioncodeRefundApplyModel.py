#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundPaidDetail import RefundPaidDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodeRefundApplyModel(AlipayModel):
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    refund_paid_detail_list: Optional[List[RefundPaidDetail]] = None
    refund_reason: Optional[str] = None
    refund_type: Optional[str] = None
    request_id: Optional[str] = None
    smid: Optional[str] = None
    user_id: Optional[str] = None
