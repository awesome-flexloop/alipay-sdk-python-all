#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCognitiveInvoicesInferenceQueryModel(AlipayModel):
    file_type: Optional[str] = None
    img_content: Optional[str] = None
