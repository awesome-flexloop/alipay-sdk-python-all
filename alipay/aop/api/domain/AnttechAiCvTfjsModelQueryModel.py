#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiCvTfjsModelQueryModel(AlipayModel):
    model_code: Optional[str] = None
    model_version: Optional[str] = None
