#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayGongyiAddressTest import AlipayGongyiAddressTest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayGongyiUserInfoTest(AlipayModel):
    address: Optional[AlipayGongyiAddressTest] = None
    age: Optional[str] = None
    birthday: Optional[str] = None
    citys: Optional[str] = None
    code: Optional[str] = None
    name: Optional[str] = None
    school_list: Optional[List[AlipayGongyiAddressTest]] = None
