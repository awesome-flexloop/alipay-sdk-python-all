#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntInvoiceItem import AntInvoiceItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntInvoiceResult(AlipayModel):
    anti_fake_code: Optional[str] = None
    biz_error_code: Optional[str] = None
    biz_error_msg: Optional[str] = None
    ciphertext: Optional[str] = None
    device_no: Optional[str] = None
    file_data_type: Optional[str] = None
    file_path: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_items: Optional[List[AntInvoiceItem]] = None
    invoice_kind: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_time: Optional[str] = None
    invoice_type: Optional[str] = None
    normal_invoice_code: Optional[str] = None
    normal_invoice_no: Optional[str] = None
    nvoice_amount: Optional[str] = None
    payee_checker: Optional[str] = None
    payee_name: Optional[str] = None
    payee_operator: Optional[str] = None
    payee_receive: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bankaccount: Optional[str] = None
    payer_name: Optional[str] = None
    payer_phone: Optional[str] = None
    payer_register_no: Optional[str] = None
    platform_code: Optional[str] = None
    platform_tid: Optional[str] = None
    retrying: Optional[str] = None
    serial_no: Optional[str] = None
    status: Optional[str] = None
    sum_price: Optional[str] = None
    sum_tax: Optional[str] = None
