#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskBizDomain(AlipayModel):
    code: Optional[str] = None
    description: Optional[str] = None
    english_name: Optional[str] = None
    full_name: Optional[str] = None
    name: Optional[str] = None
    name_pinyin: Optional[str] = None
    tnt_inst_id: Optional[str] = None
