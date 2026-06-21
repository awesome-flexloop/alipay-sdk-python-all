#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseOpenRuleRelationInfo(AlipayModel):
    enterprise_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    owner_id: Optional[str] = None
    standard_id: Optional[str] = None
