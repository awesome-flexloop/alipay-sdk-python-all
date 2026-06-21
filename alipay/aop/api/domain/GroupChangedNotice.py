#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupMemberDetail import GroupMemberDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupChangedNotice(AlipayModel):
    create_time: Optional[str] = None
    group_id: Optional[str] = None
    group_instance_id: Optional[str] = None
    group_name: Optional[str] = None
    group_oid: Optional[str] = None
    mem_change_cnt: Optional[str] = None
    mem_change_list: Optional[List[GroupMemberDetail]] = None
    pid: Optional[str] = None
    update_info: Optional[str] = None
