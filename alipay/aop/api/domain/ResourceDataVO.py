#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResourceDataVO(AlipayModel):
    avg_stay_duration_per_user: Optional[str] = None
    avg_stay_duration_per_vst: Optional[str] = None
    clk_cnt: Optional[str] = None
    clk_user_cnt: Optional[str] = None
    commission: Optional[str] = None
    commission_per_pv: Optional[str] = None
    commission_per_uv: Optional[str] = None
    expo_cnt: Optional[str] = None
    expo_user_cnt: Optional[str] = None
    order_gmv: Optional[str] = None
    origin_name: Optional[str] = None
    platform_promotion_id: Optional[str] = None
    pv_rate: Optional[str] = None
    report_date: Optional[str] = None
    trade_cnt: Optional[str] = None
    trade_gmv_per_pv: Optional[str] = None
    trade_gmv_per_uv: Optional[str] = None
    uv_rate: Optional[str] = None
    vst_cnt: Optional[str] = None
    vst_user_cnt: Optional[str] = None
