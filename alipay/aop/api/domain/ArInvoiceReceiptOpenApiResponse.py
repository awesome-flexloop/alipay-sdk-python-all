#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArInvoiceReceiptOpenApiResponse(AlipayModel):
    arrangement_no: Optional[str] = None
    id: Optional[str] = None
    inst_id: Optional[str] = None
    inv_dt: Optional[str] = None
    inv_mode: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoiced_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_moder: Optional[str] = None
    link_invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    pay_way: Optional[str] = None
    prod_code: Optional[str] = None
    settle_type: Optional[str] = None
    status: Optional[str] = None
    tax_rate: Optional[str] = None
    tax_type: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    type: Optional[str] = None
