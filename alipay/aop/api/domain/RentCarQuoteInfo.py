#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarQuoteInfo(AlipayModel):
    amt_rank_sort: Optional[str] = None
    car_type: Optional[str] = None
    diff_adv_quote_amt: Optional[str] = None
    end_address: Optional[str] = None
    end_city_name: Optional[str] = None
    end_latitude: Optional[str] = None
    end_longitude: Optional[str] = None
    end_time: Optional[str] = None
    isv_name: Optional[str] = None
    sku_actual_amt: Optional[str] = None
    sku_avg_amt: Optional[str] = None
    sku_id: Optional[str] = None
    sku_sname: Optional[str] = None
    sku_total_amt: Optional[str] = None
    spu_id: Optional[str] = None
    spu_name: Optional[str] = None
    start_address: Optional[str] = None
    start_city_name: Optional[str] = None
    start_latitude: Optional[str] = None
    start_longitude: Optional[str] = None
    start_time: Optional[str] = None
    trace_datetime: Optional[str] = None
