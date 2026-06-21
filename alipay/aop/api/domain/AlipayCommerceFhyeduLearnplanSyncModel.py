#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFhyeduLearnplanSyncModel(AlipayModel):
    assign_time: Optional[str] = None
    content: Optional[str] = None
    dead_line_time: Optional[str] = None
    homework_id: Optional[str] = None
    inst_id: Optional[str] = None
    student_id: Optional[str] = None
