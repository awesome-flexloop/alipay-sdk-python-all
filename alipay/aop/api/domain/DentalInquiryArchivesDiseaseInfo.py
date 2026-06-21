#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DentalInquiryArchivesDiseaseLevelInfo import DentalInquiryArchivesDiseaseLevelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DentalInquiryArchivesDiseaseInfo(AlipayModel):
    inquiry_status: Optional[str] = None
    main_demands: Optional[str] = None
    out_disease_id: Optional[str] = None
    question: Optional[str] = None
    question_level: Optional[DentalInquiryArchivesDiseaseLevelInfo] = None
    question_position: Optional[str] = None
    question_risk: Optional[str] = None
    question_suggestion: Optional[str] = None
    read_status: Optional[str] = None
