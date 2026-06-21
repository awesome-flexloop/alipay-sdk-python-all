#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetailBean import DetailBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttachmentExplainBean(AlipayModel):
    description: Optional[str] = None
    details: Optional[List[DetailBean]] = None
    title: Optional[str] = None
