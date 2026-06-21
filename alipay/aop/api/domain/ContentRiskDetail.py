#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentRiskDetail(AlipayModel):
    code: Optional[str] = None
    ext_properties: Optional[str] = None
    generated_file: Optional[str] = None
    name: Optional[str] = None
    notice: Optional[str] = None
    origin_file: Optional[str] = None
    risk_infos: Optional[str] = None
    risk_level: Optional[str] = None
    type: Optional[str] = None
    viola_words: Optional[str] = None
