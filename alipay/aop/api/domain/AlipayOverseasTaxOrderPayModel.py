#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxOrderPayModel(AlipayModel):
    available_day: Optional[str] = None
    biz_mode: Optional[str] = None
    company_name: Optional[str] = None
    confirm_date: Optional[str] = None
    country_code: Optional[str] = None
    departure_point: Optional[str] = None
    doc_expire_date: Optional[str] = None
    doc_id: Optional[str] = None
    extend_param: Optional[str] = None
    identify_account_no: Optional[str] = None
    identify_account_type: Optional[str] = None
    nationality: Optional[str] = None
    out_order_no: Optional[str] = None
    passport_name: Optional[str] = None
    passport_no: Optional[str] = None
    sales_amount: Optional[str] = None
    sales_currency: Optional[str] = None
    sales_date: Optional[str] = None
    tax_refund_amount: Optional[str] = None
    tax_refund_currency: Optional[str] = None
    tax_refund_print_date: Optional[str] = None
    tax_refund_scene_type: Optional[str] = None
    user_received_amount: Optional[str] = None
    user_received_currency: Optional[str] = None
