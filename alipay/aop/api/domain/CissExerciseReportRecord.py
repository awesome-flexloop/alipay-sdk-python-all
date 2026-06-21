#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CissExerciseReportRecord(AlipayModel):
    evaluate: Optional[str] = None
    grade: Optional[str] = None
    id: Optional[str] = None
    item_code: Optional[str] = None
    item_name: Optional[str] = None
    score: Optional[str] = None
    test_value: Optional[str] = None
    unit: Optional[str] = None
