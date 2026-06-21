#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChatRecordInfo import ChatRecordInfo
from alipay.aop.api.domain.MedicalRecordInfo import MedicalRecordInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHdfaitransferConclusionGenerateModel(AlipayModel):
    chat_record_info: Optional[List[ChatRecordInfo]] = None
    medical_record_info: Optional[MedicalRecordInfo] = None
