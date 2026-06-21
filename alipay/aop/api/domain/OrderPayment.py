#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderPayment(AlipayModel):
    company_account_id: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_no: Optional[str] = None
    pay_status: Optional[str] = None
    pay_status_message: Optional[str] = None
    payee_open_id: Optional[str] = None
    payee_user_id: Optional[str] = None
