#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvailableSeatModel(AlipayModel):
    alipay_uid: Optional[str] = None
    clv_user_id: Optional[str] = None
    concurrency: Optional[str] = None
    contact_id: Optional[str] = None
    snap_shot_time: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    work_skill_group_id: Optional[str] = None
    work_status: Optional[str] = None
