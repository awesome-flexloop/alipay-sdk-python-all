#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerActivitytaskSyncModel(AlipayModel):
    activity_id: Optional[str] = None
    activity_service_no: Optional[str] = None
    event_code: Optional[str] = None
    open_id: Optional[str] = None
    operator_uid: Optional[str] = None
    reward_id: Optional[str] = None
    task_achieve_time: Optional[str] = None
    task_registration_time: Optional[str] = None
    user_id: Optional[str] = None
