#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiOrganizationNodeInfo import OpenApiOrganizationNodeInfo
from alipay.aop.api.domain.OpenApiRoleInfo import OpenApiRoleInfo
from alipay.aop.api.domain.OpenApiSkillGroupInfo import OpenApiSkillGroupInfo
from alipay.aop.api.domain.OpenApiUserResourceInfo import OpenApiUserResourceInfo
from alipay.aop.api.domain.OpenApiUserServeInfo import OpenApiUserServeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiUserInfo(AlipayModel):
    clv_user_id: Optional[str] = None
    employee_code: Optional[str] = None
    nick_name: Optional[str] = None
    org_nodes: Optional[List[OpenApiOrganizationNodeInfo]] = None
    risk_level: Optional[str] = None
    roles: Optional[List[OpenApiRoleInfo]] = None
    skill_groups: Optional[List[OpenApiSkillGroupInfo]] = None
    tnt_tnst_id: Optional[str] = None
    user_id: Optional[str] = None
    user_resource_info: Optional[OpenApiUserResourceInfo] = None
    user_serve_info: Optional[OpenApiUserServeInfo] = None
    work_status: Optional[str] = None
