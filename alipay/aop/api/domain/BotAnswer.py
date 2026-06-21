#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AnswerClarifyCardDetail import AnswerClarifyCardDetail
from alipay.aop.api.domain.AnswerItemDetail import AnswerItemDetail
from alipay.aop.api.domain.AnswerKnowledgeDetail import AnswerKnowledgeDetail
from alipay.aop.api.domain.AnswerServiceDetail import AnswerServiceDetail
from alipay.aop.api.domain.AnswerStreamDetail import AnswerStreamDetail
from alipay.aop.api.domain.AnswerTextDetail import AnswerTextDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BotAnswer(AlipayModel):
    clarify_card: Optional[List[AnswerClarifyCardDetail]] = None
    item: Optional[List[AnswerItemDetail]] = None
    knowledge: Optional[List[AnswerKnowledgeDetail]] = None
    service: Optional[List[AnswerServiceDetail]] = None
    stream: Optional[AnswerStreamDetail] = None
    text: Optional[List[AnswerTextDetail]] = None
