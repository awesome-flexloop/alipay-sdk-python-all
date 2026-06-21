#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaGradientRuleApiConfig(AlipayModel):
    score_400: Optional[str] = None
    score_450: Optional[str] = None
    score_500: Optional[str] = None
    score_550: Optional[str] = None
    score_600: Optional[str] = None
    score_650: Optional[str] = None
    score_700: Optional[str] = None
    score_750: Optional[str] = None
    score_800: Optional[str] = None
    score_850: Optional[str] = None
    score_900: Optional[str] = None
    score_950: Optional[str] = None
