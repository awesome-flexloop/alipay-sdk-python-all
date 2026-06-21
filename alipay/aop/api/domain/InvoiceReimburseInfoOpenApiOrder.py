#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccountInfoOpenApiOrder import AccountInfoOpenApiOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceReimburseInfoOpenApiOrder(AlipayModel):
    account_info_order_list: Optional[List[AccountInfoOpenApiOrder]] = None
    bill_no: Optional[str] = None
    currency: Optional[str] = None
    line_no: Optional[str] = None
    use_amt: Optional[str] = None
