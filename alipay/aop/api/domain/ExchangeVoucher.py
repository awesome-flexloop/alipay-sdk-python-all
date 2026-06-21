#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExchangeVoucher(AlipayModel):
    amount: Optional[str] = None
    biz_type: Optional[str] = None
    customer_service_mobile: Optional[str] = None
    customer_service_url: Optional[str] = None
    floor_amount: Optional[str] = None
    overdue_refundable: Optional[str] = None
    payee_pid: Optional[str] = None
    refundable: Optional[str] = None
    sale_amount: Optional[str] = None
    settle_type: Optional[str] = None
    voucher_detail_url: Optional[str] = None
    voucher_name: Optional[str] = None
