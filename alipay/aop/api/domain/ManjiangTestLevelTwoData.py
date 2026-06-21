#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ManjiangTestComplexOneData import ManjiangTestComplexOneData
from alipay.aop.api.domain.ManjiangTestabc import ManjiangTestabc
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ManjiangTestLevelTwoData(AlipayModel):
    open_json: Optional[str] = None
    sss: Optional[ManjiangTestabc] = None
    test_comple_2: Optional[ManjiangTestComplexOneData] = None
    test_open_id: Optional[str] = None
    tets_level_2: Optional[str] = None
