#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Detail import Detail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttachmentExplain(AlipayModel):
    allow_more_uploads: Optional[str] = None
    description: Optional[str] = None
    details: Optional[List[Detail]] = None
    title: Optional[str] = None
