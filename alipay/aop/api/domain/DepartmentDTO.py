#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepartmentDTO(AlipayModel):
    biz_type: Optional[str] = None
    dept_id: Optional[str] = None
    dept_name: Optional[str] = None
    dept_path: Optional[str] = None
    label_code: Optional[str] = None
    label_name: Optional[str] = None
    parent_dept_id: Optional[str] = None
    shop_id: Optional[str] = None
    type: Optional[str] = None
