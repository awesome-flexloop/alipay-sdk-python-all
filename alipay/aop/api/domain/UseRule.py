#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ForbbidenTime import ForbbidenTime
from alipay.aop.api.domain.UseTime import UseTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UseRule(AlipayModel):
    ext_info: Optional[str] = None
    forbidden_time: Optional[ForbbidenTime] = None
    limit_rule: Optional[str] = None
    min_consume: Optional[str] = None
    pay_redirect_url: Optional[str] = None
    suit_shops: Optional[str] = None
    use_time: Optional[List[UseTime]] = None
