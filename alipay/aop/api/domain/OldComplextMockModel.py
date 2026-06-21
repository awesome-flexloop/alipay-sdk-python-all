#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SimpleMockModel import SimpleMockModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OldComplextMockModel(AlipayModel):
    biz_num: Optional[str] = None
    biz_type: Optional[str] = None
    simple_mock_model: Optional[SimpleMockModel] = None
