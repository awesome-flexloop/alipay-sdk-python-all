#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarOutorderSyncModel(AlipayModel):
    carlife_vehicle_id: Optional[str] = None
    drop_off_store_name: Optional[str] = None
    drop_off_time: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    out_order_id: Optional[str] = None
    out_order_time: Optional[str] = None
    pick_up_store_name: Optional[str] = None
    pick_up_time: Optional[str] = None
    total_amount: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
