#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCstrainingUserdatapageQueryModel(AlipayModel):
    business_id: Optional[str] = None
    end_time: Optional[str] = None
    group_id: Optional[str] = None
    is_passed: Optional[str] = None
    member_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    path_id: Optional[str] = None
    path_name: Optional[str] = None
    path_status: Optional[str] = None
    playscript_id: Optional[str] = None
    playscript_name: Optional[str] = None
    resource_name: Optional[str] = None
    resource_type: Optional[str] = None
    stage_name: Optional[str] = None
    start_time: Optional[str] = None
    tenant_id: Optional[str] = None
    training_type: Optional[str] = None
    user_name: Optional[str] = None
