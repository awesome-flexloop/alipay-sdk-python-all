#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiCvUaIdentifyModel(AlipayModel):
    attributes: Optional[str] = None
    m_app_id: Optional[str] = None
    params: Optional[str] = None
    service_code: Optional[str] = None
    uri: Optional[str] = None
