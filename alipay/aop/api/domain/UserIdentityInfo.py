#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HSchoolInfo import HSchoolInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserIdentityInfo(AlipayModel):
    h_school_info: Optional[HSchoolInfo] = None
