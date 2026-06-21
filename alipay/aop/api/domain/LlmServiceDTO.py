#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChatContentDTO import ChatContentDTO
from alipay.aop.api.domain.ExternalServiceDTO import ExternalServiceDTO
from alipay.aop.api.domain.LlmAnswerCardDTO import LlmAnswerCardDTO
from alipay.aop.api.domain.MedicalLlmAnswerDTO import MedicalLlmAnswerDTO
from alipay.aop.api.domain.SuggestQuestionsDTO import SuggestQuestionsDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LlmServiceDTO(AlipayModel):
    answer: Optional[List[MedicalLlmAnswerDTO]] = None
    answer_card: Optional[List[LlmAnswerCardDTO]] = None
    answer_type: Optional[str] = None
    ant_session_id: Optional[str] = None
    chat_id: Optional[str] = None
    content_list: Optional[List[ChatContentDTO]] = None
    intention: Optional[str] = None
    is_finished: Optional[str] = None
    is_with_draw: Optional[str] = None
    query_type: Optional[str] = None
    scene_code: Optional[str] = None
    service_result: Optional[List[ExternalServiceDTO]] = None
    suggest_questions: Optional[SuggestQuestionsDTO] = None
    template_id: Optional[str] = None
