#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceItem import InvoiceItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceApplyInvUploadModel(AlipayModel):
    anti_fake_code: Optional[str] = None
    apply_id: Optional[str] = None
    biz_error_code: Optional[str] = None
    biz_error_msg: Optional[str] = None
    business_type: Optional[str] = None
    check_code: Optional[str] = None
    create_result: Optional[str] = None
    device_no: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_file_content: Optional[str] = None
    invoice_file_type: Optional[str] = None
    invoice_items: Optional[InvoiceItem] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_type: Optional[str] = None
    levy_type: Optional[str] = None
    normal_invoice_code: Optional[str] = None
    normal_invoice_no: Optional[str] = None
    payee_address: Optional[str] = None
    payee_bank_account_id: Optional[str] = None
    payee_bank_name: Optional[str] = None
    payee_checker: Optional[str] = None
    payee_name: Optional[str] = None
    payee_operator: Optional[str] = None
    payee_phone: Optional[str] = None
    payee_receiver: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bank_account_id: Optional[str] = None
    payer_bank_name: Optional[str] = None
    payer_email: Optional[str] = None
    payer_name: Optional[str] = None
    payer_phone: Optional[str] = None
    payer_register_no: Optional[str] = None
    platform_code: Optional[str] = None
    platform_tid: Optional[str] = None
    platform_user_id: Optional[str] = None
    qr_code: Optional[str] = None
    receive_mobile: Optional[str] = None
    red_notice_no: Optional[str] = None
    serial_no: Optional[str] = None
    source: Optional[str] = None
    special_flag: Optional[str] = None
    sum_price: Optional[str] = None
    sum_tax: Optional[str] = None
