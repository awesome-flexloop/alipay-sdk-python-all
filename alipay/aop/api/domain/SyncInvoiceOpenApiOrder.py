#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceReimburseInfoOpenApiOrder import InvoiceReimburseInfoOpenApiOrder
from alipay.aop.api.domain.SyncInvoiceLineOpenApiOrder import SyncInvoiceLineOpenApiOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SyncInvoiceOpenApiOrder(AlipayModel):
    boarding_time: Optional[str] = None
    buyer_address_tel: Optional[str] = None
    buyer_bank_info: Optional[str] = None
    buyer_company_name: Optional[str] = None
    buyer_ou_code: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    certify_state: Optional[str] = None
    check_code: Optional[str] = None
    check_state: Optional[str] = None
    city: Optional[str] = None
    currency: Optional[str] = None
    drive_date: Optional[str] = None
    end_station: Optional[str] = None
    file_name: Optional[str] = None
    file_url: Optional[str] = None
    fuel_surcharge: Optional[str] = None
    invoice_amt: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_reimburse_info_order_list: Optional[List[InvoiceReimburseInfoOpenApiOrder]] = None
    invoice_type: Optional[str] = None
    off_time: Optional[str] = None
    platform_code: Optional[str] = None
    reimburse_state: Optional[str] = None
    seat: Optional[str] = None
    seller_address_tel: Optional[str] = None
    seller_bank_info: Optional[str] = None
    seller_company_name: Optional[str] = None
    seller_tax_no: Optional[str] = None
    start_station: Optional[str] = None
    sync_invoice_line_order_list: Optional[List[SyncInvoiceLineOpenApiOrder]] = None
    tax_amt: Optional[str] = None
    tax_exclusive_amt: Optional[str] = None
