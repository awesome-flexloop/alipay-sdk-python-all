#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupRestrictionInfo import GroupRestrictionInfo
from alipay.aop.api.domain.MethodInfo import MethodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MethodGroupInfo(AlipayModel):
    id: Optional[str] = None
    name: Optional[str] = None
    optional_methods: Optional[List[MethodInfo]] = None
    restriction_info: Optional[GroupRestrictionInfo] = None
