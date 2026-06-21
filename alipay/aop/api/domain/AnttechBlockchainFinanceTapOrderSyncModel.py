#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTapOrderSyncModel(AlipayModel):
    battery_life: Optional[str] = None
    battery_special: Optional[str] = None
    book_end_time: Optional[str] = None
    book_start_time: Optional[str] = None
    city_name: Optional[str] = None
    complete_price: Optional[str] = None
    complete_time: Optional[str] = None
    create_time: Optional[str] = None
    data_info: Optional[str] = None
    detail_address: Optional[str] = None
    district_name: Optional[str] = None
    isv_order_id: Optional[str] = None
    notify_type: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    province_name: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
