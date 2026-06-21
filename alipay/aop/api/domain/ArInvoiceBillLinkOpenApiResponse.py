#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArInvoiceBillLinkOpenApiResponse(AlipayModel):
    amt: Optional[MultiCurrencyMoneyOpenApi] = None
    bill_no: Optional[str] = None
    creator: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    inv_rcpt_month: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_receipt_id: Optional[str] = None
    last_moder: Optional[str] = None
    link_id: Optional[str] = None
    out_biz_type: Optional[str] = None
    ret_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    status: Optional[str] = None
    tnt_inst_id: Optional[str] = None
