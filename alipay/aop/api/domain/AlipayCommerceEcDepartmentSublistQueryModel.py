#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcDepartmentSublistQueryModel(AlipayModel):
    department_id: Optional[str] = None
    enterprise_id: Optional[str] = None
