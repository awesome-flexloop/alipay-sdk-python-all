#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceCompanyDTO(AlipayModel):
    area: Optional[str] = None
    bank_account_id: Optional[str] = None
    bank_name: Optional[str] = None
    business_license_img: Optional[str] = None
    city: Optional[str] = None
    company_name: Optional[str] = None
    company_type: Optional[str] = None
    default_item_name: Optional[str] = None
    default_tax_code: Optional[str] = None
    default_tax_rate: Optional[str] = None
    detailed_address: Optional[str] = None
    ext_json: Optional[str] = None
    invoice_disks: Optional[str] = None
    invoice_phone: Optional[str] = None
    payee_checker: Optional[str] = None
    payee_operator: Optional[str] = None
    payee_receiver: Optional[str] = None
    payee_register_no: Optional[str] = None
    province: Optional[str] = None
    tax_token: Optional[str] = None
    zero_tax_rate_flag: Optional[str] = None
