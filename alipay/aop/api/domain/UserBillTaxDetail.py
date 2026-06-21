#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserBillTaxDetail(AlipayModel):
    alipay_uid: Optional[str] = None
    amount_tax: Optional[str] = None
    bill_city_tax: Optional[str] = None
    bill_edu_tax: Optional[str] = None
    bill_iit_tax: Optional[str] = None
    bill_local_edu_tax: Optional[str] = None
    bill_vat_tax: Optional[str] = None
    open_id: Optional[str] = None
    tax_fail_reason: Optional[str] = None
    tax_status: Optional[str] = None
    user_bill_no: Optional[str] = None
