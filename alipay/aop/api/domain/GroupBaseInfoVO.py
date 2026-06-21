#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupBaseInfoVO(AlipayModel):
    forbid_send_msg: Optional[str] = None
    group_admin_open_id_list: Optional[str] = None
    group_admin_user_id_list: Optional[str] = None
    group_count: Optional[str] = None
    group_id: Optional[str] = None
    group_member_count: Optional[str] = None
    group_name: Optional[str] = None
    modify_history_group: Optional[str] = None
    related_app_id: Optional[str] = None
    related_app_logo: Optional[str] = None
