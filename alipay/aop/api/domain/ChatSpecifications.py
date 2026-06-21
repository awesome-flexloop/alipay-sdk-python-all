#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChoiceTools import ChoiceTools
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatSpecifications(AlipayModel):
    choice_tools: Optional[List[ChoiceTools]] = None
    reasoning: Optional[str] = None
