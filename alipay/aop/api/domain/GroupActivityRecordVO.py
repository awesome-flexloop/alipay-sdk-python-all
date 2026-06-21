#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupActivityRecordVO(AlipayModel):
    biz_type: Optional[str] = None
    client_position: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    group_activity_id: Optional[str] = None
    group_cnt: Optional[str] = None
    group_ids: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
