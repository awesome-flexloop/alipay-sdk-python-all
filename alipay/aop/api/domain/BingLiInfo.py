#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BingLiInfo(AlipayModel):
    age: Optional[str] = None
    birthday: Optional[str] = None
    disease_detail: Optional[str] = None
    disease_name: Optional[str] = None
    gender: Optional[str] = None
    name: Optional[str] = None
    report_type: Optional[str] = None
