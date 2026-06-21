#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrgRoleQuery import OrgRoleQuery
from alipay.aop.api.domain.QueryInfo import QueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseAntauthorizeOrgroleQueryModel(AlipayModel):
    query: Optional[OrgRoleQuery] = None
    query_info: Optional[QueryInfo] = None
