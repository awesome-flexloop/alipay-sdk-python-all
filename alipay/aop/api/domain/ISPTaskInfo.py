#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ISPTaskInfo(AlipayModel):
    biz_ids: Optional[str] = None
    create_time: Optional[str] = None
    end_time: Optional[str] = None
    file_id: Optional[str] = None
    modify_time: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    priority: Optional[str] = None
    space_code: Optional[str] = None
    start_time: Optional[str] = None
    status_code: Optional[str] = None
