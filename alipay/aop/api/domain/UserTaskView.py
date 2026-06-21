#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserTaskView(AlipayModel):
    identification: Optional[str] = None
    phone_number: Optional[str] = None
    service_charge: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
    user_task_id: Optional[str] = None
    weike_user_id: Optional[str] = None
    weike_user_name: Optional[str] = None
