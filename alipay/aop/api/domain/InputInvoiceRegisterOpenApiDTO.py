#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InputInvoiceLineRegisterOpenApiDTO import InputInvoiceLineRegisterOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceRegisterOpenApiDTO(AlipayModel):
    amount: Optional[str] = None
    ant_group_register_flag: Optional[str] = None
    authorized_dealer: Optional[str] = None
    certify_deduct_flag: Optional[str] = None
    check_sum: Optional[str] = None
    cipher_text: Optional[str] = None
    currency: Optional[str] = None
    development_fund: Optional[str] = None
    effective_tax_amount: Optional[str] = None
    electronic_type: Optional[str] = None
    excluding_tax_amount: Optional[str] = None
    fare: Optional[str] = None
    file_download_http_url: Optional[str] = None
    fuel_surcharge: Optional[str] = None
    full_elc_flag: Optional[str] = None
    image_file_name: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_remark: Optional[str] = None
    invoice_type: Optional[str] = None
    issue_country_type: Optional[str] = None
    issued_seller_name: Optional[str] = None
    issued_tax_no: Optional[str] = None
    line_list: Optional[List[InputInvoiceLineRegisterOpenApiDTO]] = None
    machine_code: Optional[str] = None
    operator: Optional[str] = None
    platform_code: Optional[str] = None
    purchaser_bank_info: Optional[str] = None
    purchaser_code: Optional[str] = None
    purchaser_contact_info: Optional[str] = None
    purchaser_country_code: Optional[str] = None
    purchaser_name: Optional[str] = None
    purchaser_region_code: Optional[str] = None
    purchaser_tax_no: Optional[str] = None
    qr_code_flag: Optional[str] = None
    reg_biz_identity_code: Optional[str] = None
    reg_platform_code: Optional[str] = None
    reg_user: Optional[str] = None
    register_channel: Optional[str] = None
    related_order: Optional[str] = None
    request_no: Optional[str] = None
    scan_account: Optional[str] = None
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
