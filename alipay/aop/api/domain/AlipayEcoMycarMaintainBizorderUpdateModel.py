#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaintainBizOrder import MaintainBizOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainBizorderUpdateModel(AlipayModel):
    appoint_affirm_time: Optional[str] = None
    appoint_end_time: Optional[str] = None
    appoint_start_time: Optional[str] = None
    appoint_status: Optional[str] = None
    arrive_time: Optional[str] = None
    order_no: Optional[str] = None
    order_server_list: Optional[List[MaintainBizOrder]] = None
    original_cost: Optional[str] = None
    out_shop_id: Optional[str] = None
    real_cost: Optional[str] = None
    scene_type: Optional[str] = None
