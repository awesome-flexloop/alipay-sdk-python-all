#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiServindustryNatatoriumWaterqualityUploadModel(AlipayModel):
    commodity_id: Optional[str] = None
    current_num: Optional[str] = None
    currentnum_update_time: Optional[str] = None
    external_id: Optional[str] = None
    footpool_cl_qualified: Optional[str] = None
    footpool_cl_remain: Optional[str] = None
    footpool_cl_remain_standard: Optional[str] = None
    limit_num: Optional[str] = None
    mainpool_cl_qualified: Optional[str] = None
    mainpool_cl_remain: Optional[str] = None
    mainpool_cl_remain_standard: Optional[str] = None
    pool_volume: Optional[str] = None
    remark: Optional[str] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
    water_change: Optional[str] = None
    water_change_percent: Optional[str] = None
    water_change_qualified: Optional[str] = None
    water_change_standard: Optional[str] = None
    water_check_time: Optional[str] = None
    water_ph: Optional[str] = None
    water_ph_qualified: Optional[str] = None
    water_ph_standard: Optional[str] = None
    water_qualified: Optional[str] = None
    water_temperature: Optional[str] = None
    water_temperature_qualified: Optional[str] = None
    water_temperature_standard: Optional[str] = None
    water_update_time: Optional[str] = None
