#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiSceneInstanceInfo import OpenApiSceneInstanceInfo
from alipay.aop.api.domain.OpenApiSkillGroupChannelInfo import OpenApiSkillGroupChannelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiTransferSkillGroupInfo(AlipayModel):
    clv_meta_organization_id: Optional[str] = None
    clv_skill_group_id: Optional[str] = None
    clv_skill_group_type: Optional[str] = None
    scene_instance_info: Optional[OpenApiSceneInstanceInfo] = None
    skill_group_channel: Optional[OpenApiSkillGroupChannelInfo] = None
    skill_group_id: Optional[str] = None
    skill_group_name: Optional[str] = None
    tnt_inst_id: Optional[str] = None
