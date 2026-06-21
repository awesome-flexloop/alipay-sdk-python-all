#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteligentDataCondition import InteligentDataCondition
from alipay.aop.api.domain.InteligentForbiddenTime import InteligentForbiddenTime
from alipay.aop.api.domain.InteligentUseTime import InteligentUseTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentUseRule(AlipayModel):
    inteligent_forbidden_time: Optional[InteligentForbiddenTime] = None
    inteligent_use_times: Optional[List[InteligentUseTime]] = None
    limit_rule: Optional[str] = None
    min_consume: Optional[str] = None
    min_consume_condition: Optional[InteligentDataCondition] = None
    pay_redirect_url: Optional[str] = None
    suit_shops: Optional[str] = None
