#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NCardAdvertiseTask(AlipayModel):
    advertise_type: Optional[str] = None
    card_install_location: Optional[str] = None
    desens_staff_name: Optional[str] = None
    position_id: Optional[str] = None
    position_name: Optional[str] = None
    status: Optional[str] = None
    tag_id: Optional[str] = None
    task_id: Optional[str] = None
    work_end_time: Optional[str] = None
    work_start_time: Optional[str] = None
