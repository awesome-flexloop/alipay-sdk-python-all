#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BroadcastReportItem(AlipayModel):
    biz_active_time: Optional[str] = None
    biz_touch_active_time: Optional[str] = None
    coop_mode: Optional[str] = None
    device_sn: Optional[str] = None
    first_marketing_broadcast: Optional[str] = None
    is_have_jl_coil: Optional[str] = None
    isv_pid: Optional[str] = None
    last_bind_merchant_id: Optional[str] = None
    merchant_city_name: Optional[str] = None
    merchant_district_name: Optional[str] = None
    merchant_province_name: Optional[str] = None
    monthly_marketing_count: Optional[str] = None
    monthly_touch_tx_count_above_2: Optional[str] = None
    monthly_tx_count_above_2: Optional[str] = None
    pay_count_and_current_month_n_pay_count_standard: Optional[str] = None
    pay_count_and_next_month_n_pay_count_standard: Optional[str] = None
    pay_count_standard: Optional[str] = None
    supplier_id: Optional[str] = None
    tag_id: Optional[str] = None
    work_date_range: Optional[str] = None
