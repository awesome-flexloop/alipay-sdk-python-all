#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsSceneTaskFlowDTO(AlipayModel):
    expired_time: Optional[str] = None
    extra_map: Optional[str] = None
    finish_time: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    join_id: Optional[str] = None
    marketing_scene: Optional[str] = None
    out_biz_no: Optional[str] = None
    participant_user_id: Optional[str] = None
    participator_user_id: Optional[str] = None
    receive_time: Optional[str] = None
    status: Optional[str] = None
    task_flowid: Optional[str] = None
    type: Optional[str] = None
