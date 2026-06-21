#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrgRoleInfoQuery import OrgRoleInfoQuery
from alipay.aop.api.domain.QueryInfo import QueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseAntauthorizeRoleuserQueryModel(AlipayModel):
    query: Optional[OrgRoleInfoQuery] = None
    query_info: Optional[QueryInfo] = None
