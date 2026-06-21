#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractPeople(AlipayModel):
    login_name: Optional[str] = None
    nick_name: Optional[str] = None
    real_name: Optional[str] = None
    type_is_login_name: Optional[str] = None
    work_no: Optional[str] = None
