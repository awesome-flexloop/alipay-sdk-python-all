#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Matcher import Matcher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ErrorMatcher(AlipayModel):
    error_msg: Optional[str] = None
    matcher: Optional[Matcher] = None
