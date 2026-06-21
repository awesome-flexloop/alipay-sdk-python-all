#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectPromoTask(AlipayModel):
    curent_cnt: Optional[str] = None
    end_time: Optional[str] = None
    expire_date: Optional[str] = None
    finish_time: Optional[str] = None
    group_mid: Optional[str] = None
    reward_apply_time: Optional[str] = None
    reward_code: Optional[str] = None
    reward_desc: Optional[str] = None
    source_pid: Optional[str] = None
    take_time: Optional[str] = None
    target_cnt: Optional[str] = None
    task_code: Optional[str] = None
    task_id: Optional[str] = None
    task_state: Optional[str] = None
