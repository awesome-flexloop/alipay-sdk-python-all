#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LogisticsAccountStatusDTO import LogisticsAccountStatusDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestHahaQueryModel(AlipayModel):
    test_one: Optional[str] = None
    test_three: Optional[LogisticsAccountStatusDTO] = None
    test_two: Optional[str] = None
