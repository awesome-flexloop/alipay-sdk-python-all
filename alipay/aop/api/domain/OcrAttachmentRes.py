#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OcrAttachmentRes(AlipayModel):
    aq_id: Optional[str] = None
    aq_type: Optional[str] = None
    aq_url: Optional[str] = None
    id: Optional[str] = None
    ocr_res: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
