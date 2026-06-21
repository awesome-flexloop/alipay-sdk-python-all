#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseBcGroupQueryModel(AlipayModel):
    group_id: Optional[str] = None
    need_member: Optional[str] = None
    operate_business_id: Optional[str] = None
    tenant_id: Optional[str] = None
