#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TeacherVO(AlipayModel):
    teacher_introduce: Optional[str] = None
    teacher_name: Optional[str] = None
    teacher_picture: Optional[str] = None
