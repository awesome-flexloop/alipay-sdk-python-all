#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ManjiangTestComplexOneData import ManjiangTestComplexOneData
from alipay.aop.api.domain.ParamValidateTest import ParamValidateTest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossSWsstestAddModel(AlipayModel):
    address: Optional[ManjiangTestComplexOneData] = None
    open_id: Optional[str] = None
    sss: Optional[str] = None
    sssdsds: Optional[str] = None
    test_2: Optional[ParamValidateTest] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
