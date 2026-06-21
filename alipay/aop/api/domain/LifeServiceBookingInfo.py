#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeServiceBookingInfo(AlipayModel):
    auto_confirm_deduction_time: Optional[str] = None
    booking_attrs: Optional[List[LifeServiceAttr]] = None
    booking_create_time: Optional[str] = None
    booking_date: Optional[str] = None
    booking_deduction_status: Optional[str] = None
    booking_id: Optional[str] = None
    deduction_order_id: Optional[str] = None
    end_time: Optional[str] = None
    item_id: Optional[str] = None
    nick: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_item_id: Optional[str] = None
    out_room_id: Optional[str] = None
    out_service_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    out_technician_id: Optional[str] = None
    phone: Optional[str] = None
    remark: Optional[str] = None
    room_id: Optional[str] = None
    service_id: Optional[str] = None
    shop_id: Optional[str] = None
    sku_id: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    technician_id: Optional[str] = None
    user_id: Optional[str] = None
