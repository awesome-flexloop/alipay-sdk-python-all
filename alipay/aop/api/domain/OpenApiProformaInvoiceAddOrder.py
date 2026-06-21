#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiBuyerInvoiceInfoOrder import OpenApiBuyerInvoiceInfoOrder
from alipay.aop.api.domain.OpenApiPaymentMethodOrder import OpenApiPaymentMethodOrder
from alipay.aop.api.domain.OpenApiProductInfoOrder import OpenApiProductInfoOrder
from alipay.aop.api.domain.OpenApiSellerInvoiceInfoOrder import OpenApiSellerInvoiceInfoOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiProformaInvoiceAddOrder(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    buyer_contact_email: Optional[str] = None
    buyer_country: Optional[str] = None
    buyer_info: Optional[OpenApiBuyerInvoiceInfoOrder] = None
    buyer_inst_id: Optional[str] = None
    collect_ccy: Optional[str] = None
    duty_free: Optional[str] = None
    fee_end_dt: Optional[str] = None
    fee_interval_format_str: Optional[str] = None
    fee_start_dt: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_type: Optional[str] = None
    local_ccy: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    order_way: Optional[str] = None
    payment_method_order: Optional[OpenApiPaymentMethodOrder] = None
    price_ccy: Optional[str] = None
    product_info_orders: Optional[List[OpenApiProductInfoOrder]] = None
    received: Optional[str] = None
    seller_info: Optional[OpenApiSellerInvoiceInfoOrder] = None
    tax_rate: Optional[str] = None
    tax_type: Optional[str] = None
    without_bill: Optional[str] = None
