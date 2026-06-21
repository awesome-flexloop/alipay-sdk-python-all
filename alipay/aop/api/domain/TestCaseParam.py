#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TestCaseParam(AlipayModel):
    case_id: Optional[str] = None
    case_type: Optional[str] = None
    test_suite_id: Optional[str] = None
    test_suite_name: Optional[str] = None
