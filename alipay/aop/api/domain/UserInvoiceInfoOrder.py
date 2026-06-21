#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecipientInfoOrder import RecipientInfoOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserInvoiceInfoOrder(AlipayModel):
    address: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    company_name: Optional[str] = None
    ip_role_id: Optional[str] = None
    recipient_info: Optional[RecipientInfoOrder] = None
    tax_no: Optional[str] = None
    telephone: Optional[str] = None
