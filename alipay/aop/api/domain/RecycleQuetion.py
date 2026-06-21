#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleOption import RecycleOption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQuetion(AlipayModel):
    options: Optional[List[RecycleOption]] = None
    question_code: Optional[str] = None
    question_name: Optional[str] = None
