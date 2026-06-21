#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardDataInfoDTO import CardDataInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LlmAnswerCardDTO(AlipayModel):
    card_answer: Optional[str] = None
    card_data: Optional[List[CardDataInfoDTO]] = None
    card_type: Optional[str] = None
