#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SimpleMockModel import SimpleMockModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComplextMockModel(AlipayModel):
    biz_model: Optional[SimpleMockModel] = None
    biz_num: Optional[str] = None
    biz_type: Optional[str] = None
