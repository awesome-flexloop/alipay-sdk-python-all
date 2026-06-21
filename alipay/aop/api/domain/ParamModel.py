#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParamModel(AlipayModel):
    cabinet_enabled: Optional[str] = None
    carry_rule: Optional[str] = None
    dining_mode: Optional[str] = None
    kds_display_mode: Optional[str] = None
    kds_enabled: Optional[str] = None
    kds_voice_call_enabled: Optional[str] = None
    multi_cabinet_per_order_allowed: Optional[str] = None
    open_ele: Optional[str] = None
    reason_flag: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    table_flag: Optional[str] = None
    tail_number_rule: Optional[str] = None
    takeout_auto_receipt: Optional[str] = None
