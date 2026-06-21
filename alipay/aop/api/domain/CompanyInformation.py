#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyInformation(AlipayModel):
    business_category_code: Optional[str] = None
    company_cert_effective_date: Optional[str] = None
    company_cert_expiration_date: Optional[str] = None
    company_cert_no: Optional[str] = None
    company_cert_type: Optional[str] = None
    company_english_name: Optional[str] = None
    company_name: Optional[str] = None
    company_registered_address: Optional[str] = None
    company_registered_capital_amount: Optional[str] = None
    company_registered_capital_amount_currency: Optional[str] = None
    company_registered_country: Optional[str] = None
    company_size: Optional[str] = None
    economic_category_code: Optional[str] = None
