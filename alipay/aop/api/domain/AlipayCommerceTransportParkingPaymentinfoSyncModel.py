#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParkingPaymentDiscountInfo import ParkingPaymentDiscountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingPaymentinfoSyncModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_information: Optional[List[ParkingPaymentDiscountInfo]] = None
    free_exit_minutes: Optional[str] = None
    inactive_user: Optional[str] = None
    is_encrypt_plate_no: Optional[str] = None
    mobile_number: Optional[str] = None
    node_type: Optional[str] = None
    open_appid: Optional[str] = None
    open_id: Optional[str] = None
    order_create_time: Optional[str] = None
    out_order_no: Optional[str] = None
    out_serial_no: Optional[str] = None
    pay_frequency: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_time: Optional[str] = None
    payment_type: Optional[str] = None
    payment_user_open_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    service_url: Optional[str] = None
    total_amount: Optional[str] = None
