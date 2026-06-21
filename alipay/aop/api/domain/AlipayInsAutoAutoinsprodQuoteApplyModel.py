#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsProduct import InsProduct
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoinsprodQuoteApplyModel(AlipayModel):
    business_product: Optional[InsProduct] = None
    check_code: Optional[str] = None
    check_code_id: Optional[str] = None
    check_type: Optional[str] = None
    company_id: Optional[str] = None
    company_ids: Optional[str] = None
    enquiry_biz_id: Optional[str] = None
    force_product: Optional[InsProduct] = None
    is_tong_rong: Optional[str] = None
    quote_type: Optional[str] = None
    tax_inst_code: Optional[str] = None
    tax_inst_name: Optional[str] = None
    tax_payment_code: Optional[str] = None
    tax_payment_date: Optional[str] = None
    tax_type: Optional[str] = None
