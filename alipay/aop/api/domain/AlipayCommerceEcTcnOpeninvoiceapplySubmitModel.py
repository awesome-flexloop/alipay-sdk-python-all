#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenInvoiceApplyDetail import OpenInvoiceApplyDetail
from alipay.aop.api.domain.OpenInvoiceTravelInfo import OpenInvoiceTravelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcTcnOpeninvoiceapplySubmitModel(AlipayModel):
    apply_detail_list: Optional[List[OpenInvoiceApplyDetail]] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_tel: Optional[str] = None
    email: Optional[str] = None
    industry_type: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_type: Optional[str] = None
    phone: Optional[str] = None
    platform_apply_id: Optional[str] = None
    travel_info_list: Optional[List[OpenInvoiceTravelInfo]] = None
