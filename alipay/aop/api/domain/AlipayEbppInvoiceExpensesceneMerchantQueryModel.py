#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensesceneMerchantQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    pid: Optional[str] = None
    role_id: Optional[str] = None
    shop_id: Optional[str] = None
