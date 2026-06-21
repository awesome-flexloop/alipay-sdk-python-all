#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnterpriseInvoiceItemDTO import EnterpriseInvoiceItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseInvoiceInfoDTO(AlipayModel):
    anti_fake_code: Optional[str] = None
    batch_id: Optional[str] = None
    checker: Optional[str] = None
    collect_source: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    file_download_url: Optional[str] = None
    file_type: Optional[str] = None
    industry_specific_infos: Optional[str] = None
    invoice_check_result: Optional[str] = None
    invoice_check_time: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_item_list: Optional[List[EnterpriseInvoiceItemDTO]] = None
    invoice_kind: Optional[str] = None
    invoice_memo: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_type: Optional[str] = None
    operator: Optional[str] = None
    payee: Optional[str] = None
    payee_address: Optional[str] = None
    payee_bank_account: Optional[str] = None
    payee_bank_name: Optional[str] = None
    payee_mobile: Optional[str] = None
    payee_name: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bank_account: Optional[str] = None
    payer_bank_name: Optional[str] = None
    payer_mobile: Optional[str] = None
    payer_name: Optional[str] = None
    payer_register_no: Optional[str] = None
    reimburse_status: Optional[str] = None
    related_to_consume: Optional[str] = None
    specific_factor: Optional[str] = None
    sum_amount: Optional[str] = None
    tax_amount: Optional[str] = None
    without_tax_amount: Optional[str] = None
