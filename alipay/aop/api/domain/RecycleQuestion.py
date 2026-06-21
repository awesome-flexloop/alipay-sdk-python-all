#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleQuestionOptionInfo import RecycleQuestionOptionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQuestion(AlipayModel):
    option_list: Optional[List[RecycleQuestionOptionInfo]] = None
    question_code: Optional[str] = None
    question_name: Optional[str] = None
