#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BccSubjectDetail(AlipayModel):
    completions: Optional[str] = None
    current_value: Optional[str] = None
    item_no: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
