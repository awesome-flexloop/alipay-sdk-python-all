#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncApbillCustviewBatchqueryModel(AlipayModel):
    ar_no: Optional[str] = None
    bill_invoice_link_statuses: Optional[str] = None
    bill_types: Optional[str] = None
    biz_type: Optional[str] = None
    ccy: Optional[str] = None
    end_month: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_type: Optional[str] = None
    ip_role_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    pay_statuses: Optional[str] = None
    pd_codes: Optional[str] = None
    price_id: Optional[str] = None
    price_policy_id: Optional[str] = None
    settle_type: Optional[str] = None
    start_month: Optional[str] = None
