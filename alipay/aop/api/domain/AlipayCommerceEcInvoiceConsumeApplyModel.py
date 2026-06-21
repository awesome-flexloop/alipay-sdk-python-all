#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceMerchantItem import InvoiceMerchantItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcInvoiceConsumeApplyModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_tel: Optional[str] = None
    enterprise_id: Optional[str] = None
    invoice_item_list: Optional[List[InvoiceMerchantItem]] = None
    invoice_kind: Optional[str] = None
    invoice_red_reason: Optional[str] = None
    invoice_type: Optional[str] = None
    outer_apply_id: Optional[str] = None
    related_blue_invoice_no: Optional[str] = None
    remark: Optional[str] = None
    seller_enterprise_id: Optional[str] = None
