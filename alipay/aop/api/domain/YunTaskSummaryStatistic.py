#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YunTaskSummaryStatistic(AlipayModel):
    active_shop_cnt: Optional[str] = None
    bind_hunter_cnt: Optional[str] = None
    task_incentive_amount: Optional[str] = None
    task_incentive_cnt: Optional[str] = None
    task_receive_cnt: Optional[str] = None
    task_total_cnt: Optional[str] = None
