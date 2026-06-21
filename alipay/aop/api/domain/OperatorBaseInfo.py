#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorBaseInfo(AlipayModel):
    dept_id: Optional[str] = None
    dept_path: Optional[str] = None
    mobile: Optional[str] = None
    nick_name: Optional[str] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    operator_type: Optional[str] = None
    role_code: Optional[str] = None
    role_id: Optional[str] = None
    role_name: Optional[str] = None
    status: Optional[str] = None
