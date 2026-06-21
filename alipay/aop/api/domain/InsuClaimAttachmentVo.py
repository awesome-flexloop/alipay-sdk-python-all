#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuClaimAttachmentVo(AlipayModel):
    anamnesis: Optional[str] = None
    ids: Optional[str] = None
    invoice: Optional[str] = None
