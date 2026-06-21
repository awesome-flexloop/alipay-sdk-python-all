#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupMemberDetail import GroupMemberDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupDetail(AlipayModel):
    admin_open_ids: Optional[str] = None
    admin_user_ids: Optional[str] = None
    create_time: Optional[str] = None
    group_id: Optional[str] = None
    group_img: Optional[str] = None
    group_name: Optional[str] = None
    master_open_id: Optional[str] = None
    master_user_id: Optional[str] = None
    member_count: Optional[str] = None
    members: Optional[List[GroupMemberDetail]] = None
    notice: Optional[str] = None
