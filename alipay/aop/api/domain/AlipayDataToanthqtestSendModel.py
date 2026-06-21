#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TestHq import TestHq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataToanthqtestSendModel(AlipayModel):
    open_id: Optional[str] = None
    test: Optional[str] = None
    test_complex: Optional[List[TestHq]] = None
    user_id: Optional[str] = None
