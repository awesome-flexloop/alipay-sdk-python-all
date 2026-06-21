#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountInfoOpenApiOrder(AlipayModel):
    account_code: Optional[str] = None
    account_desc: Optional[str] = None
    accounting_date: Optional[str] = None
    accounting_month: Optional[str] = None
    accounting_type_code: Optional[str] = None
    amount: Optional[str] = None
    amount_beq: Optional[str] = None
    budget_dept_code: Optional[str] = None
    budget_dept_desc: Optional[str] = None
    company_code: Optional[str] = None
    company_desc: Optional[str] = None
    cost_center_code: Optional[str] = None
    cost_center_desc: Optional[str] = None
    currency: Optional[str] = None
    currency_beq: Optional[str] = None
    detail_code: Optional[str] = None
    detail_desc: Optional[str] = None
    industry_code: Optional[str] = None
    industry_desc: Optional[str] = None
    inter_company_code: Optional[str] = None
    inter_company_desc: Optional[str] = None
    je_line_desc: Optional[str] = None
    product_code: Optional[str] = None
    product_desc: Optional[str] = None
    project_code: Optional[str] = None
    project_desc: Optional[str] = None
    region_code: Optional[str] = None
    region_desc: Optional[str] = None
    spare_code_1: Optional[str] = None
    spare_code_2: Optional[str] = None
    spare_desc_1: Optional[str] = None
    spare_desc_2: Optional[str] = None
    voucher_no: Optional[str] = None
