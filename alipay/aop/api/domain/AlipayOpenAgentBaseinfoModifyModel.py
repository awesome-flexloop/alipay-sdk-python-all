#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomCard import CustomCard
from alipay.aop.api.domain.RecommendQuestion import RecommendQuestion
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAgentBaseinfoModifyModel(AlipayModel):
    app_desc: Optional[str] = None
    app_label: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    app_tone: Optional[str] = None
    background: Optional[str] = None
    card_bottom: Optional[str] = None
    card_guide: Optional[str] = None
    card_recommend: Optional[RecommendQuestion] = None
    card_type: Optional[str] = None
    continue_ask: Optional[str] = None
    custom_card: Optional[CustomCard] = None
    custom_card_body: Optional[str] = None
    custom_card_id: Optional[str] = None
    default_qa_mode: Optional[str] = None
    leading_questions: Optional[str] = None
    support_qa_mode: Optional[str] = None
