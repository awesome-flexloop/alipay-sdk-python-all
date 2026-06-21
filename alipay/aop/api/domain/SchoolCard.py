#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SchoolCard(AlipayModel):
    name: Optional[str] = None
    protocol_status: Optional[str] = None
    schema_url: Optional[str] = None
    school_id: Optional[str] = None
    student_id: Optional[str] = None
