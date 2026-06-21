#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserTaskRightsSimpleDto(AlipayModel):
    award_count: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_receive: Optional[str] = None
    out_biz_no: Optional[str] = None
    receive_deadline: Optional[str] = None
    rights_id: Optional[str] = None
    rights_name: Optional[str] = None
    rights_type: Optional[str] = None
    status: Optional[str] = None
    user_task_rights_id: Optional[str] = None
