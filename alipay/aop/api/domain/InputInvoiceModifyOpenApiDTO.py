#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceModifyOpenApiDTO(AlipayModel):
    amount: Optional[str] = None
    authorized_dealer: Optional[str] = None
    check_sum: Optional[str] = None
    cipher_text: Optional[str] = None
    currency: Optional[str] = None
    effective_tax_amount: Optional[str] = None
    excluding_tax_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_remark: Optional[str] = None
    issued_seller_name: Optional[str] = None
    issued_tax_no: Optional[str] = None
    machine_code: Optional[str] = None
    purchaser_bank_info: Optional[str] = None
    purchaser_code: Optional[str] = None
    purchaser_contact_info: Optional[str] = None
    purchaser_country_code: Optional[str] = None
    purchaser_name: Optional[str] = None
    purchaser_region_code: Optional[str] = None
    purchaser_tax_no: Optional[str] = None
    qr_code_flag: Optional[str] = None
    related_order: Optional[str] = None
    seller_bank_info: Optional[str] = None
    seller_code: Optional[str] = None
    seller_contact_info: Optional[str] = None
    seller_country_code: Optional[str] = None
    seller_name: Optional[str] = None
    seller_region_code: Optional[str] = None
    seller_tax_no: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_rate: Optional[str] = None
    waybill_no: Optional[str] = None
