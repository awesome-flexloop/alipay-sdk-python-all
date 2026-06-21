#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ManjiangTestLevelTwoData import ManjiangTestLevelTwoData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ManjiangTestThreeData(AlipayModel):
    new_field: Optional[str] = None
    test_complex: Optional[ManjiangTestLevelTwoData] = None
    test_complex_1: Optional[ManjiangTestLevelTwoData] = None
    test_level_three: Optional[str] = None
