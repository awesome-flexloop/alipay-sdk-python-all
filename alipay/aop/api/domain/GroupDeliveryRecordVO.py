#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupDeliveryRecordVO(AlipayModel):
    audit_status: Optional[str] = None
    bind_scene: Optional[str] = None
    delivery_id: Optional[str] = None
    delivery_name: Optional[str] = None
    end_time: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    tips: Optional[str] = None
    total_count: Optional[str] = None
