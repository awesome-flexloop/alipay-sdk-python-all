#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaintainBizOrder import MaintainBizOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainBizorderCreateModel(AlipayModel):
    appoint_affirm_time: Optional[str] = None
    appoint_end_time: Optional[str] = None
    appoint_start_time: Optional[str] = None
    appoint_status: Optional[str] = None
    arrive_time: Optional[str] = None
    biz_status_txt: Optional[str] = None
    biz_type: Optional[str] = None
    car_id: Optional[str] = None
    order_server_list: Optional[List[MaintainBizOrder]] = None
    order_status: Optional[str] = None
    original_cost: Optional[str] = None
    out_order_no: Optional[str] = None
    out_shop_id: Optional[str] = None
    pay_time: Optional[str] = None
    real_cost: Optional[str] = None
    shop_id: Optional[str] = None
    user_id: Optional[str] = None
