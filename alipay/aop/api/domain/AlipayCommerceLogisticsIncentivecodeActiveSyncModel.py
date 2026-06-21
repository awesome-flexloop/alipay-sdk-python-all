#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsIncentivecodeActiveSyncModel(AlipayModel):
    active_area: Optional[str] = None
    active_city: Optional[str] = None
    active_code_open_id: Optional[str] = None
    active_code_user_id: Optional[str] = None
    active_detail_address: Optional[str] = None
    active_latitude: Optional[str] = None
    active_longitude: Optional[str] = None
    active_out_shop_id: Optional[str] = None
    active_province: Optional[str] = None
    active_shop_name: Optional[str] = None
    active_street: Optional[str] = None
    active_time: Optional[str] = None
    active_type: Optional[str] = None
    incentive_code: Optional[str] = None
    log_ext_info: Optional[str] = None
    logistics_code: Optional[str] = None
    material_type: Optional[str] = None
