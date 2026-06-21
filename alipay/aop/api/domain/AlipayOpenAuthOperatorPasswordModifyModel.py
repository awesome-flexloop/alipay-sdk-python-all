#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperatorQuery import OperatorQuery
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthOperatorPasswordModifyModel(AlipayModel):
    new_password: Optional[str] = None
    operator: Optional[OperatorQuery] = None
    tenant_id: Optional[str] = None
