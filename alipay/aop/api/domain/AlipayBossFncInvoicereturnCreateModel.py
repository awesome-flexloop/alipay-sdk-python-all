#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ArInvoiceReturnDetailOrder import ArInvoiceReturnDetailOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoicereturnCreateModel(AlipayModel):
    ar_invoice_return_apply_detail_orders: Optional[List[ArInvoiceReturnDetailOrder]] = None
    memo: Optional[str] = None
    modified_item: Optional[str] = None
    operator: Optional[str] = None
    operator_type: Optional[str] = None
    return_order_type: Optional[str] = None
    return_reason_type: Optional[str] = None
    tracking_no: Optional[str] = None
