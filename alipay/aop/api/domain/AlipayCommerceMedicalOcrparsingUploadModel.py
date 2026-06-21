#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OcrAttachment import OcrAttachment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOcrparsingUploadModel(AlipayModel):
    attachment_list: Optional[List[OcrAttachment]] = None
    business_id: Optional[str] = None
    business_type: Optional[str] = None
    patient_id: Optional[str] = None
