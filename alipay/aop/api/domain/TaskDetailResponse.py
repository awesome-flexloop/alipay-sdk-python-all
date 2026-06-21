#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrizeResponse import PrizeResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskDetailResponse(AlipayModel):
    creator: Optional[str] = None
    creator_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    prize_response: Optional[PrizeResponse] = None
    second_merchant_appid: Optional[str] = None
    task_condition: Optional[str] = None
    task_contract_period: Optional[str] = None
    task_end: Optional[str] = None
    task_free: Optional[str] = None
    task_id: Optional[str] = None
    task_join_count: Optional[str] = None
    task_name: Optional[str] = None
    task_start: Optional[str] = None
    task_status: Optional[str] = None
    task_title: Optional[str] = None
    task_type: Optional[str] = None
