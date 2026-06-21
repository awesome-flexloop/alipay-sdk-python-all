#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CourseTagVO(AlipayModel):
    tag_desc: Optional[str] = None
    tag_key: Optional[str] = None
    tag_url: Optional[str] = None
    tag_value: Optional[str] = None
