#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeedbackRecord(AlipayModel):
    code: Optional[str] = None
    name: Optional[str] = None
    record_type: Optional[str] = None
    type_list: Optional[str] = None
