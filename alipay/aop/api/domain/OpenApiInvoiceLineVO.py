#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiInvoiceLineVO(AlipayModel):
    amt: Optional[MultiCurrencyMoneyOpenApi] = None
    creator: Optional[str] = None
    duty_free_flag: Optional[str] = None
    duty_free_type: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_line_id: Optional[str] = None
    last_moder: Optional[str] = None
    measurement_unit: Optional[str] = None
    product_name: Optional[str] = None
    product_name_suffix: Optional[str] = None
    product_specification: Optional[str] = None
    quantity: Optional[str] = None
    tax_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    tax_classification_code: Optional[str] = None
    tax_classification_short_name: Optional[str] = None
    tax_exclusive_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    tax_rate: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    unit_amt: Optional[str] = None
