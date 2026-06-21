#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GetDoctorResult(AlipayModel):
    department: Optional[str] = None
    desc: Optional[str] = None
    head: Optional[str] = None
    hospital: Optional[str] = None
    name: Optional[str] = None
    schedule: Optional[str] = None
    title: Optional[str] = None
