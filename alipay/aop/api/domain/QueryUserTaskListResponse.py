#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryUserTaskListResponse(AlipayModel):
    out_biz_no: Optional[str] = None
    prize_name: Optional[str] = None
    prize_price: Optional[str] = None
    task_id: Optional[str] = None
    task_name: Optional[str] = None
    task_pay_status: Optional[str] = None
    task_status: Optional[str] = None
    user_task_id: Optional[str] = None
