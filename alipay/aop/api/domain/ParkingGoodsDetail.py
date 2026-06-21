#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParkingGoodsDetail(AlipayModel):
    arg_date_week: Optional[str] = None
    arg_end_time: Optional[str] = None
    arg_start_time: Optional[str] = None
    biz_data: Optional[str] = None
    buy_end_date: Optional[str] = None
    buy_start_date: Optional[str] = None
    cost_price: Optional[str] = None
    count_num: Optional[str] = None
    current_price: Optional[str] = None
    date_num: Optional[str] = None
    desc: Optional[str] = None
    end_sell_time: Optional[str] = None
    goods_id: Optional[str] = None
    goods_num: Optional[str] = None
    goods_rent_type: Optional[str] = None
    goods_status: Optional[str] = None
    goods_type: Optional[str] = None
    keywords: Optional[str] = None
    name: Optional[str] = None
    out_id: Optional[str] = None
    parking_id: Optional[str] = None
    put_time: Optional[str] = None
    start_sell_time: Optional[str] = None
