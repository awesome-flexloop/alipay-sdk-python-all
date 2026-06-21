#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NTaskSceneDetail(AlipayModel):
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    modify_time: Optional[str] = None
    operator_contact_number: Optional[str] = None
    operator_name: Optional[str] = None
    position_id: Optional[str] = None
    related_device_id: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
