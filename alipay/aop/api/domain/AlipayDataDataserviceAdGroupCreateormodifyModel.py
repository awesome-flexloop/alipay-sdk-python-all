#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OuterTargetingItem import OuterTargetingItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdGroupCreateormodifyModel(AlipayModel):
    biz_token: Optional[str] = None
    conversion_data_id_list: Optional[str] = None
    conversion_id: Optional[str] = None
    conversion_id_list: Optional[str] = None
    conversion_type: Optional[str] = None
    extend_info: Optional[str] = None
    group_charge: Optional[str] = None
    group_name: Optional[str] = None
    group_outer_id: Optional[str] = None
    group_status: Optional[str] = None
    item_id_list: Optional[str] = None
    ocpx_switch: Optional[str] = None
    plan_outer_id: Optional[str] = None
    target_cpa: Optional[str] = None
    targeting_extend_info: Optional[str] = None
    targeting_list: Optional[List[OuterTargetingItem]] = None
    time_option: Optional[str] = None
    time_schema: Optional[str] = None
