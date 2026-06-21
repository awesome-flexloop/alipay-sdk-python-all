#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaoInvoiceDetail(AlipayModel):
    acceptance_count: Optional[str] = None
    acceptance_date: Optional[str] = None
    acceptance_status: Optional[str] = None
    commodity_code: Optional[str] = None
    commodity_count: Optional[str] = None
    commodity_name: Optional[str] = None
    first_year_warranty_end_date: Optional[str] = None
    first_year_warranty_start_date: Optional[str] = None
    invoice_no: Optional[str] = None
    name: Optional[str] = None
    node_count: Optional[str] = None
    price: Optional[str] = None
    product_category: Optional[str] = None
    product_name: Optional[str] = None
    selling_unit: Optional[str] = None
    sku_name: Optional[str] = None
    sku_no: Optional[str] = None
    tax_rate: Optional[str] = None
    years_count: Optional[str] = None
