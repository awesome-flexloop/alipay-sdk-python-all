#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlcollectioncenterUserDTO(AlipayModel):
    affair_id: Optional[str] = None
    dept_name: Optional[str] = None
    dept_no: Optional[str] = None
    email: Optional[str] = None
    nick_name: Optional[str] = None
    real_name: Optional[str] = None
    user_type: Optional[str] = None
    work_no: Optional[str] = None
