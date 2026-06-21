#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupUserVO import GroupUserVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupInstanceInfoVO(AlipayModel):
    auto_create_group_instance: Optional[str] = None
    forbid_admin_chat: Optional[str] = None
    forbid_join_multiple_group_chat: Optional[str] = None
    forbid_member_chat: Optional[str] = None
    gmt_create: Optional[str] = None
    group_id: Optional[str] = None
    group_instance_admin_user_list: Optional[List[GroupUserVO]] = None
    group_instance_desc: Optional[str] = None
    group_instance_id: Optional[str] = None
    group_instance_master: Optional[GroupUserVO] = None
    group_instance_member_count: Optional[str] = None
    group_instance_name: Optional[str] = None
    head_img: Optional[str] = None
    member_list: Optional[List[GroupUserVO]] = None
    notice: Optional[str] = None
    open_invite: Optional[str] = None
