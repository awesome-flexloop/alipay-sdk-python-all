#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DishonestyDetailInfo(AlipayModel):
    behavior: Optional[str] = None
    case_code: Optional[str] = None
    enforce_court: Optional[str] = None
    id_number: Optional[str] = None
    name: Optional[str] = None
    performance: Optional[str] = None
    publish_date: Optional[str] = None
    region: Optional[str] = None
