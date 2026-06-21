#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HmAppointInfo import HmAppointInfo
from alipay.aop.api.domain.HmPayInfo import HmPayInfo
from alipay.aop.api.domain.HmProductInfo import HmProductInfo
from alipay.aop.api.domain.HmRefundInfo import HmRefundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHmEquityorderCreateModel(AlipayModel):
    appoint_info_list: Optional[List[HmAppointInfo]] = None
    benefit_code: Optional[str] = None
    biz_serial_no: Optional[str] = None
    biz_type: Optional[str] = None
    certificate_no: Optional[str] = None
    certificate_type: Optional[str] = None
    equity_package_code: Optional[str] = None
    hm_uid: Optional[str] = None
    order_source: Optional[str] = None
    order_time: Optional[str] = None
    order_type: Optional[str] = None
    out_uid: Optional[str] = None
    pay_info_list: Optional[List[HmPayInfo]] = None
    product_info_list: Optional[List[HmProductInfo]] = None
    refund_info_list: Optional[List[HmRefundInfo]] = None
    supplier_order_id: Optional[str] = None
    total_amount: Optional[str] = None
    uid: Optional[str] = None
    uid_open_id: Optional[str] = None
    user_name: Optional[str] = None
    user_phone: Optional[str] = None
