#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccountModelDTO import AccountModelDTO
from alipay.aop.api.domain.RemindPersonInfoDTO import RemindPersonInfoDTO
from alipay.aop.api.domain.ScheduleInfoDTO import ScheduleInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BalanceRemindPlanDTO(AlipayModel):
    max_remind_balance: Optional[str] = None
    min_remind_balance: Optional[str] = None
    monitor_user_id: Optional[str] = None
    monitor_user_open_id: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    plan_version: Optional[str] = None
    remind_account_info: Optional[AccountModelDTO] = None
    remind_person_list: Optional[List[RemindPersonInfoDTO]] = None
    schedule_info_list: Optional[List[ScheduleInfoDTO]] = None
    status: Optional[str] = None
    third_biz_scene: Optional[str] = None
