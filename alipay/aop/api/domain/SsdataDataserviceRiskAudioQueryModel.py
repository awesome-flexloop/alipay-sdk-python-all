#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceRiskAudioQueryModel(AlipayModel):
    checker: Optional[str] = None
    request_id: Optional[str] = None
    risk_type: Optional[str] = None
