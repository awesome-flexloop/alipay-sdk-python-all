#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPePayafteruseTaskSyncModel(AlipayModel):
    biz_time: Optional[str] = None
    goal_type: Optional[str] = None
    goal_value: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    update_type: Optional[str] = None
    user_id: Optional[str] = None
