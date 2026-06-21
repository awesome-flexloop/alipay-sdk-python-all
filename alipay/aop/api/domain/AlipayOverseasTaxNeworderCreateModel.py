#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxNeworderCreateModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    doc_expire_date: Optional[str] = None
    doc_id: Optional[str] = None
    doc_print_date: Optional[str] = None
    extend_param: Optional[str] = None
    nationality: Optional[str] = None
    open_id: Optional[str] = None
    out_merchant_id: Optional[str] = None
    passport_name: Optional[str] = None
    passport_no: Optional[str] = None
    status: Optional[str] = None
    status_change_time: Optional[str] = None
    tax_payment_no: Optional[str] = None
    tax_refund_amount: Optional[str] = None
    tax_refund_country: Optional[str] = None
    tax_refund_currency: Optional[str] = None
