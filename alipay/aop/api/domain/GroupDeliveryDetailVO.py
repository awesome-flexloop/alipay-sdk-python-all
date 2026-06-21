#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupAccountVO import GroupAccountVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupDeliveryDetailVO(AlipayModel):
    audit_status: Optional[str] = None
    bind_scene: Optional[str] = None
    delivery_id: Optional[str] = None
    delivery_name: Optional[str] = None
    end_time: Optional[str] = None
    group_accounts: Optional[List[GroupAccountVO]] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
