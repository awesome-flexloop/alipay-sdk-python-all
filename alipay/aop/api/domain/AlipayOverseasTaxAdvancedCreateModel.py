#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxAdvancedCreateModel(AlipayModel):
    doc_id: Optional[str] = None
    extend_param: Optional[str] = None
    identify_account_no: Optional[str] = None
    identify_account_type: Optional[str] = None
    nationality: Optional[str] = None
    out_merchant_id: Optional[str] = None
    out_tax_refund_no: Optional[str] = None
    passport_name: Optional[str] = None
    passport_no: Optional[str] = None
    pay_timeout: Optional[str] = None
    tax_refund_amount: Optional[str] = None
    tax_refund_country: Optional[str] = None
    tax_refund_currency: Optional[str] = None
    tax_refund_scene_type: Optional[str] = None
    user_received_amount: Optional[str] = None
    user_received_currency: Optional[str] = None
