#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReferenceId import ReferenceId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundOrder(AlipayModel):
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_currency: Optional[str] = None
    order_expiry_time: Optional[str] = None
    order_type: Optional[str] = None
    out_order_id: Optional[str] = None
    payee_out_member_id: Optional[ReferenceId] = None
    payer_out_member_id: Optional[ReferenceId] = None
    remark: Optional[str] = None
