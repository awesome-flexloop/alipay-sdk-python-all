#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiSkillGroupChannelInfo(AlipayModel):
    admin_id: Optional[str] = None
    channel_account_ref_organization: Optional[str] = None
    channel_account_role: Optional[str] = None
    channel_scene_id: Optional[str] = None
    channel_scene_name: Optional[str] = None
    channel_skill_group_id: Optional[str] = None
    channel_skill_group_name: Optional[str] = None
    sub_channel: Optional[str] = None
    sub_channel_name: Optional[str] = None
