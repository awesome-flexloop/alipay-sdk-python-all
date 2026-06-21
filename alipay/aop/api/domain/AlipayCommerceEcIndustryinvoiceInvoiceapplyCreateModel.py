#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndustryInvoiceItemInfo import IndustryInvoiceItemInfo
from alipay.aop.api.domain.IndustryInvoiceRealPropertyBusiness import IndustryInvoiceRealPropertyBusiness
from alipay.aop.api.domain.IndustryInvoiceTradeInfo import IndustryInvoiceTradeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcIndustryinvoiceInvoiceapplyCreateModel(AlipayModel):
    buyer_address: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_bank_name: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_tax_no: Optional[str] = None
    buyer_tax_no_type: Optional[str] = None
    buyer_tel: Optional[str] = None
    checker: Optional[str] = None
    clerk: Optional[str] = None
    clerk_cert_no: Optional[str] = None
    clerk_cert_type: Optional[str] = None
    invoice_item_list: Optional[List[IndustryInvoiceItemInfo]] = None
    invoice_kind: Optional[str] = None
    invoice_red_reason: Optional[str] = None
    invoice_type: Optional[str] = None
    nature_person_cert_no: Optional[str] = None
    nature_person_cert_type: Optional[str] = None
    nature_person_country: Optional[str] = None
    nature_person_flag: Optional[str] = None
    outer_apply_id: Optional[str] = None
    payee: Optional[str] = None
    product_id: Optional[str] = None
    real_property_business_list: Optional[List[IndustryInvoiceRealPropertyBusiness]] = None
    related_blue_invoice_no: Optional[str] = None
    remark: Optional[str] = None
    seller_address: Optional[str] = None
    seller_bank_account: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_tel: Optional[str] = None
    show_buyer_bank_info: Optional[str] = None
    show_seller_bank_info: Optional[str] = None
    tax_no: Optional[str] = None
    trade_list: Optional[List[IndustryInvoiceTradeInfo]] = None
