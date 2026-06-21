#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GateDeviceInfo import GateDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardApplyTaskInfo(AlipayModel):
    action_type: Optional[str] = None
    auth_devices: Optional[List[GateDeviceInfo]] = None
    card_no: Optional[str] = None
    card_template_code: Optional[str] = None
    complete_time: Optional[str] = None
    create_time: Optional[str] = None
    forbid_devices: Optional[List[GateDeviceInfo]] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
    transparent_data: Optional[str] = None
    user_id: Optional[str] = None
