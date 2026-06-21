#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxSingleTaxdataSendModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    available_day: Optional[str] = None
    barcode_no: Optional[str] = None
    confirm_date: Optional[str] = None
    country_code: Optional[str] = None
    departure_point: Optional[str] = None
    doc_expire_date: Optional[str] = None
    doc_id: Optional[str] = None
    final_refund_amount: Optional[str] = None
    final_refund_currency: Optional[str] = None
    memo: Optional[str] = None
    merchant_notify_url: Optional[str] = None
    nationality: Optional[str] = None
    out_order_no: Optional[str] = None
    passport_name: Optional[str] = None
    passport_no: Optional[str] = None
    phone_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_company_name: Optional[str] = None
    refund_currency: Optional[str] = None
    refund_print_date: Optional[str] = None
    refund_scene_type: Optional[str] = None
    sales_amount: Optional[str] = None
    sales_currency: Optional[str] = None
    sales_date: Optional[str] = None
    sub_trsp_id: Optional[str] = None
    user_id_open_id: Optional[str] = None
