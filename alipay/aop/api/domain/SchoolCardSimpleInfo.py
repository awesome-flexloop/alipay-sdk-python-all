#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SchoolCardSimpleInfo(AlipayModel):
    school_id: Optional[str] = None
    school_name: Optional[str] = None
    school_stdcode: Optional[str] = None
    short_code: Optional[str] = None
    status: Optional[str] = None
