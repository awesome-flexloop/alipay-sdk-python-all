#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepartmentVO(AlipayModel):
    can_reg: Optional[str] = None
    dept_id: Optional[str] = None
    dept_level: Optional[str] = None
    dept_name: Optional[str] = None
    parent_dept_id: Optional[str] = None
