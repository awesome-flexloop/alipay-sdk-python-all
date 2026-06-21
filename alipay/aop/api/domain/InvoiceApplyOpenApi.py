#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceApplyOpenApi(AlipayModel):
    amount: Optional[MultiCurrencyMoneyOpenApi] = None
    arrangement_no: Optional[str] = None
    duty_free_type: Optional[str] = None
    fee_interval_format_str: Optional[str] = None
    inst_id: Optional[str] = None
    inv_dt: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_line_measurement_unit: Optional[str] = None
    invoice_line_quantity: Optional[str] = None
    invoice_line_unit_amount: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_product_name: Optional[str] = None
    invoice_product_name_suffix: Optional[str] = None
    invoice_specification: Optional[str] = None
    invoice_split_key: Optional[str] = None
    invoice_type: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    product_code: Optional[str] = None
    received: Optional[str] = None
    register_country: Optional[str] = None
    service_mth: Optional[str] = None
    source: Optional[str] = None
    specify_apply_amount: Optional[str] = None
    tax_classification_code: Optional[str] = None
    tax_rate: Optional[str] = None
    tax_rate_tags: Optional[str] = None
    tax_type: Optional[str] = None
