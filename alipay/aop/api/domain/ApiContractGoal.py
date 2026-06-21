#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApiContractGoal(AlipayModel):
    complete_date: Optional[str] = None
    create_date: Optional[str] = None
    goal_current_value: Optional[str] = None
    goal_key: Optional[str] = None
    goal_status: Optional[str] = None
    goal_type: Optional[str] = None
    goal_value: Optional[str] = None
    item_no: Optional[str] = None
    last_complete_date: Optional[str] = None
