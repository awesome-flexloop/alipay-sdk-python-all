#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskDoc(AlipayModel):
    event_time: Optional[str] = None
    source_doc_id: Optional[str] = None
    source_doc_type: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
