#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalAppointmentOrderUploadExtInfo import MedicalAppointmentOrderUploadExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAppointmentorderUploadModel(AlipayModel):
    amount: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    ext_info: Optional[MedicalAppointmentOrderUploadExtInfo] = None
    merchant_order_status: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    pay_amount: Optional[str] = None
    platform_name: Optional[str] = None
    platform_type: Optional[str] = None
    source: Optional[str] = None
    tiny_app_id: Optional[str] = None
    trade_no: Optional[str] = None
